"""Third Shadow. Parametric print geometry, all lengths in millimeters."""
from dataclasses import dataclass
from pathlib import Path
from math import pi, tau, isqrt
import sys

import numpy as np
import manifold3d as m
import trimesh as tr

HERE = Path(__file__).resolve().parent
OUT = HERE / 'print'
M = m.Manifold
# Imaginary parts of the first six nontrivial zeta zeros with positive height.
GAMMA = np.array([14.134725142, 21.022039639, 25.010857580,
                  30.424876126, 32.935061588, 37.586178159])


def weight(n):
    """1/k for a prime power p**k, otherwise 0 (n >= 2)."""
    p = next((d for d in range(2, isqrt(n)+1) if n % d == 0), n)
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return 1/k if n == 1 else 0


@dataclass(frozen=True)
class Design:
    name: str
    limit: int
    radius: float
    rise: float
    foot: float
    step: float
    inner: float
    outer: float

    @property
    def primes(self):
        return [n for n in range(2, self.limit+1) if weight(n) == 1]

    @property
    def small(self):
        return self.limit == 31

    @property
    def bands(self):
        offsets = GAMMA[[1]] if self.small else GAMMA
        return self.foot + self.rise/2 + np.r_[-offsets[::-1], offsets] * self.rise/92


FULL = Design('02-orbit', 199, 43., 200., 6., 1., 24.0, 63.0)
MINI = Design('01-first-light', 31, 13., 64., 3.2, .5, 7.8, 19.)
ROTOR = 49.
PLAY = .45
DECK = 4.
SEAT = 5.4
PIXEL = 3.8
SEVEN_ONE = [
    "11111000100",
    "00001001100",
    "00010010100",
    "00100000100",
    "01000000100",
    "01000000100",
    "01000011111",
]


def ring(ri, ro, z, h, seg=288):
    return (M.cylinder(h, ro, quality=seg)
            - M.cylinder(h+2, ri, quality=seg).translate((0,0,-1))).translate((0,0,z))


def union(parts):
    return M.batch_boolean(parts, m.OpType.Add)


def profile(d):
    """Two rails on a surface of revolution. Reserve slope for twist after radial motion."""
    z = np.linspace(0, d.rise, round(d.rise/d.step)+1)
    t = z/d.rise
    s = np.sin(pi*t)
    outer = d.radius + (d.outer-d.radius)*(.90*np.sin(2*pi*t)**2 + .28*s - .18*s**6)
    if not d.small:
        outer = d.radius + 10*np.sin(tau*t)**2 + 3*s - 9*s**6
    inner = d.radius - (d.radius-d.inner)*np.tanh(2.55*s)
    radii = np.stack([outer,inner])
    dr = np.gradient(radii, z, axis=1)
    # Ease into each fork at constant azimuth so the two skins separate cleanly.
    factor = np.clip((s-.045)*6, 0, 1)
    if not d.small:
        # Budget for the ribs at the outermost tips of the seven lobes.
        dr[0] = np.abs(dr[0]) + np.abs(np.gradient(flute(t),z))
    speed = np.sqrt(np.maximum(.01, .87**2-dr**2))*factor
    rates = speed/radii
    angles = np.cumsum((rates[:,1:]+rates[:,:-1])*.5*d.step, axis=1)
    angles = np.c_[np.zeros(2), angles]
    angles *= tau/angles[:,-1].sum()
    angles[1] *= -1
    return z+d.foot, radii, angles


def sweep(z, radius, theta, depth, width, bevel):
    """Loft a chamfered section along a helical rail in horizontal slices."""
    a,b = depth/2,width/2
    x = np.array([a,a,a-bevel,-a+bevel,-a,-a,-a+bevel,a-bevel]).T
    y = np.array([-b+bevel,b-bevel,b,b,b-bevel,-b+bevel,-b,-b])
    c,s = np.cos(theta[:,None]), np.sin(theta[:,None])
    r = radius[:,None] + x
    verts = np.stack([r*c-y*s,r*s+y*c,np.broadcast_to(z[:,None],r.shape)],axis=-1)
    n = len(z)*8
    i = np.arange(n-8)
    j = i-i%8+(i+1)%8
    sides = np.vstack([np.c_[i,j,j+8], np.c_[i,j+8,i+8]])
    cap = np.array([[0,k,k+1] for k in range(1,7)])
    faces = np.vstack([sides,cap[:,::-1],cap+n-8])
    return M(m.Mesh64(verts.reshape(-1,3),faces.astype(np.uint64)))


def flute(t):
    return 8.0*np.sin(tau*t)**2 + 2.8*np.sin(pi*t)


def rails(d):
    z, radii, angles = profile(d)
    phase = -pi/2-tau*np.arange(len(d.primes))/len(d.primes)
    r = np.broadcast_to(radii[:, None, :], (2,len(phase),len(z))).copy()
    if not d.small:
        r[0] += np.cos(7*phase[:,None])*flute((z-d.foot)/d.rise)
    return z, r, angles[:,None,:] + phase[None,:,None]


def web(radii,theta,width,h,z):
    # Straight chord between each pair of ribs, so each span has two anchors.
    v = np.stack([np.cos(theta), np.sin(theta)],axis=1)
    out = v*(radii[:,None]+width/2)
    inside = v*(radii[:,None]-width/2)
    section = m.CrossSection([out[::-1].copy(),inside])
    return M.extrude(section,h).translate((0,0,z-h/2))


def orbit(d):
    z, radii, angles = rails(d)
    small = d.small
    primes = d.primes
    parts = [ring(10,16,0,d.foot+.6) if small else mask(False)]
    # Start the crown on the rib ends, then flare gradually to the lip.
    seg = 132 if small else 276
    edge = 1.0 if small else 1.28
    flare = 1.1 if small else 2.25
    lip = 1.6 if small else 3.
    sec = m.CrossSection([np.array([(d.radius-edge,0),(d.radius+edge,0),
        (d.radius+edge+flare,lip),(d.radius+edge+flare,lip+.6),
        (d.radius-edge-flare,lip+.6),(d.radius-edge-flare,lip)])])
    parts.append(M.revolve(sec,quality=seg).translate((0,0,z[-1]-.6)))
    bead = sum(np.maximum(0,1-abs(z-h)/(2 if small else 5.5)) for h in d.bands)
    gaps = np.diff([1]+primes)
    for branch in range(2):
        # A short latitude across the waist stiffens the long open interval.
        for h in [*d.bands, d.foot + d.rise/2]:
            r = np.array([np.interp(h,z,rail) for rail in radii[branch]])
            phi = np.array([np.interp(h,z,a) for a in angles[branch]])
            central = h == d.foot+d.rise/2
            belt = (1.35 if small else 1.65) if not central else (1.75 if small else 2.3)
            height = (1.0 if small else 1.2) if not central else (1.6 if small else 2.4)
            parts.append(web(r,phi,belt,height,h))
        for index,gap in enumerate(gaps):
            if branch == 0:
                depth = (2.15+.09*gap+.65*bead if small else 2.95+.17*gap+1.25*bead)
                width = (2.15+.07*gap if small else 2.36+.085*gap)
            else:
                depth = (2.0 if small else 2.55) + .4*bead
                width = 1.95 if small else 1.96
            parts.append(sweep(z,radii[branch,index],angles[branch,index],
                               depth,width,.35 if small else .4))
    return union(parts)


def box(x,y,w,h,z,top):
    return M.cube((w,h,top-z)).translate((x-w/2,y-h/2,z))


def numeral(value,radius,z,top):
    """Small radial instrument numerals. Local +Y is away from the center."""
    patterns = ['abcdef','bc','abdeg','abcdg','bcfg','acdfg','acdefg','abc','abcdefg','abcdfg']
    coords = [(0,2,2.65,.78),(1,1,.78,2.2),(1,-1,.78,2.2),
              (0,-2,2.65,.78),(-1,-1,.78,2.2),(-1,1,.78,2.2),(0,0,2.65,.78)]
    txt = str(value)
    return union([box(x+3.8*(i-(len(txt)-1)/2),y-radius,w,h,z,top)
                  for i,c in enumerate(txt) for j,(x,y,w,h) in enumerate(coords)
                  if chr(97+j) in patterns[int(c)]])


def pixels():
    # Both halves contain exactly one feature per cell. Offsets carry the image.
    for row,line in enumerate(SEVEN_ONE):
        for col,bit in enumerate(line):
            x,y = (col-5)*PIXEL,(3-row)*PIXEL
            # Shift background marks in alternating directions. The aligned
            # image keeps straight strokes across both digits.
            sign = 1 if row % 2 == 0 else -1
            yield (x,y), (x if bit=="1" else x+sign*PIXEL/2, y)


def disk(radius,z,h):
    return M.cylinder(h,radius,quality=288).translate((0,0,z))


def mask(trial):
    r = 26.5 if trial else ROTOR
    thick = 1.2
    plate = disk(r,0,thick) - union([box(*hole,1.51,2.78,-.2,thick+.2)
                                    for hole,_ in pixels()])
    if trial:
        return union([plate,ring(r-1.9,r,.9,2.3),
                      box(0,-24,1.3,4,1.,3.6)])
    return union([plate,ring(38.6,r,1.,FULL.foot-.4),
                  M.cube((4,4,3.6),True).rotate((0,0,45)).translate((0,-48.7,4.6))])


def receiver(trial):
    r = 26.5 if trial else ROTOR
    z = 1.6 if trial else DECK
    floor = z+1.4
    parts = [disk(31 if trial else 84,0,z),
             ring(23.95 if trial else 35,r+1.95,z-.2,1.6),
             ring(r+PLAY,r+1.95,floor-.2,2.0)]
    parts.extend(box(*dot,1.42,2.68,z-.2,z+.8) for _,dot in pixels())
    if trial:
        parts.append(box(0,-29.55,1.4,2.5,z-.2,floor+1.8))
    return union(parts)


def dial():
    parts = [receiver(False),ring(82.3,83.4,DECK-.2,1.0,594),
             ring(52.6,53.6,DECK-.2,1.0,396)]
    for n in range(2,200):
        rotation = (0,0,-360*(n-71)/198)
        w = weight(n)
        length = 2 + 16*w
        peak = 5.6 if w == 1 else 4.8
        tick = box(0,-73+length/2,1.24 if w else .91,length,3.8,peak)
        parts.append(tick.rotate(rotation))
        if n in (2,7,13,19,25,31,41,49,59,64,71,80,89,97,107,113,125,131,139,149,157,167,173,181,191):
            parts.append(numeral(n,77.75,3.8,5.6 if n==71 else 4.8).rotate(rotation))
    return union(parts)


def save(part, name):
    assert part.status() == m.Error.NoError, part.status()
    obj = part.to_mesh()
    mesh = tr.Trimesh(obj.vert_properties[:,:3],obj.tri_verts)
    print(name,mesh,mesh.extents,round(mesh.volume/1000,2),'cm³',
          'watertight',mesh.is_watertight,'bodies',mesh.body_count,flush=True)
    assert mesh.is_volume and mesh.body_count == 1
    mesh.export(OUT/(name+'.stl'))


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    targets = sys.argv[1:] or ['trial','mini','dial','full']
    if 'trial' in targets:
        save(receiver(True),'00a-key')
        save(mask(True),'00b-window')
    if 'mini' in targets:
        save(orbit(MINI),MINI.name)
    if 'dial' in targets:
        save(dial(),'03-dial')
    if 'full' in targets:
        save(orbit(FULL),FULL.name)
