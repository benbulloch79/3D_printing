"""Garden Spin. All dimensions in mm, Z up. Run from the project root."""
from math import cos, sin, pi, tau, sqrt
from pathlib import Path

import manifold3d as m
import numpy as np
import trimesh as tr

M = m.Manifold
C = m.CrossSection
here = Path(__file__).resolve().parent
output = here / 'print'
output.mkdir(exist_ok=True)


def combine(items):
    return M.batch_boolean(items, m.OpType.Add)


def turned(points, count=192):
    return M.revolve(C(points), count)


def brick(x, y, z, w, d, h):
    return M.cube([w, d, h], True).translate((x, y, z))


def rounded(w, d, radius, height):
    return M.extrude(C.square((w-2*radius, d-2*radius), True).offset(
        radius, m.JoinType.Round, quality=80), height)


def pedestal():
    foot = rounded(108, 92, 21, 3).translate((0,-3,0))
    deck = rounded(104, 88, 19, 7.4).translate((0,-3,2.6))
    slot = brick(0, -41, 8, 66.8, 3.84, 7)
    pieces = [(foot + deck) - slot]
    # Canted diamond net. Both sets of cords meet at their crossings.
    pieces.append(turned([(20,9),(26,9),(26,11),(24,13),(20,13)]))
    count = 14
    for direction in (-1,1):
        for n in range(count):
            def bend(p):
                x,y,z = p.T
                t = z/42
                r = 22.7 + 15.6 * t**1.65 + x
                angle = n*tau/count + direction * (1.28*tau/count)*t
                return np.c_[r*np.cos(angle)-y*np.sin(angle),
                             r*np.sin(angle)+y*np.cos(angle), z+12]
            strand = M.extrude(C.circle(1.65,16),42,41).warp_batch(bend)
            pieces.append(strand)
    # Evenly spaced cords keep the bridges under the rim about 5 mm long.
    pieces.append(turned([(36.3,53),(39.6,53),(41.8,55.4),(41.8,59),
                          (40.8,60),(36.2,60),(35.6,59.4),(35.6,54)]))
    # Stepped skyscraper with a small tapered tip supporting the rotor.
    for w,z,h in [(21,9,7),(17,15,12),(13,26,9),(10,34,6)]:
        pieces.append(brick(0,0,z+h/2,w,w,h))
    for a in (0,90,180,270):
        for x in (-5,0,5):
            pieces.append(brick(x,-8.6,20.5,2,1.8,12).rotate((0,0,a)))
    pieces.append(turned([(0,38),(5.7,38),(5.7,40),(4,42),(4,71),
                          (1.2,74.7),(0,74.7)],96))
    return combine(pieces)


def tube(centers, radius):
    # Radial frame follows a closed curve on the sphere.
    radial = centers/np.linalg.norm(centers,axis=1)[:,None]
    tangent = np.roll(centers, -1, axis=0)-np.roll(centers, 1, axis=0)
    lateral = np.cross(tangent,radial)
    lateral /= np.linalg.norm(lateral,axis=1)[:,None]
    angle = np.arange(16)*tau/16
    points = centers[:,None,:] + radius*(
        radial[:,None,:]*np.cos(angle)[None,:,None] +
        lateral[:,None,:]*np.sin(angle)[None,:,None])
    index = np.arange(len(centers)*16).reshape(-1,16)
    a = index.ravel()
    b = np.roll(index,-1,axis=1).ravel()
    c = np.roll(index,-1,axis=0).ravel()
    d = np.roll(index,(-1,-1),axis=(0,1)).ravel()
    faces = np.vstack((np.c_[a,b,d],np.c_[a,d,c])).astype(np.uint32)
    shape = M(m.Mesh(points.reshape(-1,3).astype(np.float32),faces))
    assert shape.volume() > 0
    return shape


def basketball():
    # A tangent cone under the sphere keeps its hidden underside printable.
    outline = [(0,0),(34*(sqrt(2)-1),0)]
    outline += [(34*cos(t),34+34*sin(t)) for t in np.linspace(-pi/4,pi/2,116)]
    outline[-1] = (0,68)
    sphere = turned(outline,240)
    t = np.arange(240)*tau/240
    a,b = 34.25*np.cos(t),34.25*np.sin(t)
    zero = np.zeros_like(a)
    paths = [np.c_[zero,a,b], np.c_[a,b,zero]]
    for sign in (-1,1):
        # Side panels curve outward as they recede around the ball.
        x = sign*(.405+.34*np.sin(t)**2)
        k = np.sqrt(1-x*x)
        paths.append(np.c_[34.25*x,k*a,k*b])
    for path in paths:
        cutter = tube(path,1.29).rotate((11,-24,0)).translate((0,0,34))
        sphere -= cutter
    # The spindle bears on the cone inside the socket. Chamfer the entrance.
    socket = turned([(0,-1),(5.6,-1),(5.6,0),(4.45,1.15),(4.45,26),
                     (0,30.45)],96)
    return sphere - socket


# Each letter is drawn on an 8 by 12 grid.
alphabet = {
    'K': [(0,0),(2.6,0),(2.6,4.4),(3.4,5.3),(5.7,0),(8.6,0),(5.1,7.2),
          (8.3,12),(5.3,12),(2.6,7.9),(2.6,12),(0,12)],
    'N': [(0,0),(2.5,0),(2.5,6.7),(5.6,0),(8,0),(8,12),(5.5,12),
          (5.5,5.4),(2.5,12),(0,12)],
    'I': [(0,0),(5,0),(5,2.1),(3.8,2.1),(3.8,9.9),(5,9.9),(5,12),
          (0,12),(0,9.9),(1.2,9.9),(1.2,2.1),(0,2.1)],
    'C': [(1.8,0),(6.2,0),(8,1.8),(8,4.3),(5.4,4.3),(5.4,2.4),(2.6,2.4),
          (2.6,9.6),(5.4,9.6),(5.4,7.7),(8,7.7),(8,10.2),(6.2,12),(1.8,12),(0,10.2),(0,1.8)],
    'S': [(1.7,0),(6.3,0),(8,1.7),(8,5.4),(6.3,7.1),(2.6,7.1),(2.6,9.7),
          (5.4,9.7),(5.4,8.4),(8,8.4),(8,10.3),(6.3,12),(1.7,12),(0,10.3),
          (0,6.5),(1.7,4.8),(5.4,4.8),(5.4,2.3),(2.6,2.3),(2.6,3.6),(0,3.6),(0,1.7)],
    'Y': [(2.7,0),(5.3,0),(5.3,5),(8.4,12),(5.6,12),(4,7.5),(2.4,12),(-.4,12),(2.7,5)]
}


def word(text, x, y, scale, slant=0):
    shapes = []
    for letter in text:
        points = [(x+scale*(u+slant*(v-6)),y+scale*(v-6)) for u,v in alphabet[letter]]
        shapes.append(C(points))
        x += scale*(max(u for u,v in alphabet[letter])+1.45)
    return M.extrude(C.batch_boolean(shapes,m.OpType.Add),1.4).translate((0,0,3))


def sign():
    plate = rounded(98,24,4,3.2)
    tongue = brick(0,-14,1.6,66,6.8,3.2)
    badge = M.cylinder(1.4,8.1,quality=96).translate((-37,0,3))
    badge -= word('NY',-42.25,0,.608)
    letters = word('KNICKS',-25.3,0,1.31,.108)
    bars = [brick(9,y,3.7,69,1.05,1.4) for y in (-10,10)]
    return combine([plate,tongue,badge,letters]+bars)


def save(solid,name):
    assert solid.status()==m.Error.NoError, solid.status()
    mesh = solid.to_mesh()
    path = output/(name+'.stl')
    tr.Trimesh(mesh.vert_properties[:,:3],mesh.tri_verts).export(path)
    check = tr.load_mesh(path)
    print(name,check.extents,check.body_count,check.is_volume,len(check.faces),flush=True)
    assert check.is_volume and check.body_count==1
    return solid


if __name__=='__main__':
    stand = save(pedestal(),'01-net')
    label = save(sign(),'02-sign')
    ball = save(basketball(),'03-ball')
    attached = label.rotate((90,0,0)).translate((0,-39.4,22))
    assert (stand ^ attached).volume() < 1e-5
    # Check with a full, uncut ball profile so every angle of rotation clears.
    envelope = turned([(0,0),(14.084,0),(24.05,9.96),(34.1,28),(34.1,68),(0,68)])
    envelope -= turned([(0,-1),(4.45,-1),(4.45,26),(0,30.45)],96)
    assert (stand ^ envelope.translate((0,0,45.46))).volume() < 1e-5

