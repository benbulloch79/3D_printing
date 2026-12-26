"""The Oracle, four-prime proof of concept. Dimensions in millimeters.
Use top-view screen coordinates here (+Y toward the reader), then reflect for CAD.
"""
from pathlib import Path
from math import cos, sin, tau, isqrt
import json
import manifold3d as m
import numpy as np
import trimesh

HERE = Path(__file__).resolve().parent
M = m.Manifold
TARGETS = (17, 71, 127, 181)
PITCH, ROW_CENTER = 2.7, 34.7
APERTURE, DOT = .84, .72
LID, GUIDE, BASE = 48., 48.35, 56.2
DECK, SEAT = 1.6, 2.8
DIGITS = {
    '1': ('010','110','010','010','111'),
    '2': ('111','001','111','100','111'),
    '7': ('111','001','010','010','010'),
    '8': ('111','101','111','101','111'),
}


def bitmap(n):
    return ['0'.join(row).center(11,'0') for row in zip(*(DIGITS[c] for c in str(n)))]


def rotate(x, y, angle):
    return x*cos(angle)-y*sin(angle), x*sin(angle)+y*cos(angle)


def angle(n):
    return tau*(n-71)/198


def cells():
    for row in range(5):
        for col in range(11):
            yield row,col,(col-5)*PITCH,ROW_CENTER+(row-2)*PITCH


def geometry():
    holes = [[x,y] for _,_,x,y in cells()]
    dots = []
    for n in TARGETS:
        pattern = bitmap(n)
        for row,col,x,y in cells():
            # Park the dark pixels on the solid land between four adjacent holes.
            if pattern[row][col]=='0':
                x += (-1 if row%2 else 1)*PITCH/2
                y += PITCH/2
            dots.append(rotate(x,y,angle(n)))
    ticks = []
    for n in range(2,200):
        prime = all(n%k for k in range(2,isqrt(n)+1))
        length = 4.35 if prime else 1.8
        ticks.append([angle(n), length, n in TARGETS])
    # Seventeen ellipses tie the grip to the first number on the dial.
    petals = []
    for j in range(17):
        petals.append([rotate(15.3+9.4*cos(t),3.8*sin(t),j*tau/17)
                       for t in np.linspace(0,tau,84,endpoint=False)])
    return dict(targets=TARGETS, dots=dots, holes=holes, ticks=ticks, petals=petals,
                dot=DOT, aperture=APERTURE, base=BASE, lid=LID, guide=GUIDE)


def union(parts):
    return M.batch_boolean(parts,m.OpType.Add)


def disk(r,z,top,x=0,y=0):
    return M.cylinder(top-z,r,quality=32 if r<2 else 360).translate((x,-y,z))


def ring(inner,outer,z,top):
    return disk(outer,z,top)-disk(inner,z-1,top+1)


def flat(points,z,top):
    xy=np.array(points)*[1,-1]
    if np.sum(xy[:,0]*np.roll(xy[:,1],-1)-xy[:,1]*np.roll(xy[:,0],-1))<0:
        xy=xy[::-1].copy()
    return M.extrude(m.CrossSection([xy]),top-z).translate((0,0,z))


def key(g):
    parts=[disk(BASE,0,DECK),ring(45,LID+1.6,DECK-.2,SEAT),
           ring(GUIDE,LID+1.6,SEAT-.2,4.2)]
    parts.extend(disk(DOT,1.4,2.4,x,y) for x,y in g['dots'])
    for a,length,special in g['ticks']:
        if special:
            shape=[(0,50.05),(1.12,52.65),(0,55.55),(-1.12,52.65)]
        else:
            shape=[(x,y) for x,y in [(-.43,55.35),(.43,55.35),
                                    (.43,55.35-length),(-.43,55.35-length)]]
        parts.append(flat([rotate(x,y,a) for x,y in shape],1.4,2.4))
    return union(parts)


def face(g):
    plate=disk(LID,0,1.8)-union([disk(APERTURE,-.1,2,x,y) for x,y in g['holes']])
    parts=[plate,ring(45.9,46.85,1.6,2.4),
           ring(7.6,10.8,1.6,6.2),ring(25.85,26.75,1.6,2.4),
           flat([(-2.1,43),(2.1,43),(0,47.8)],1.6,3.2)]
    for petal in g['petals']:
        path=m.CrossSection([np.array(petal[::-1])*[1,-1]])
        line=path.offset(.45)-path.offset(-.45)
        parts.append(M.extrude(line,.8).translate((0,0,1.6)))
    return union(parts)


def build():
    g=geometry()
    for name,part in [('01-key',key(g)),('02-face',face(g))]:
        assert part.status()==m.Error.NoError
        obj=part.to_mesh()
        mesh=trimesh.Trimesh(obj.vert_properties[:,:3],obj.tri_verts)
        assert mesh.is_volume and mesh.body_count==1
        mesh.export(HERE/'print'/(name+'.stl'))
        print(name,mesh.extents,mesh.volume,len(mesh.faces))
    # Inline the very same layout so the preview opens offline.
    preview=HERE/'preview.html'
    if preview.exists():
        html=preview.read_text()
        start,stop='/* layout */','/* end layout */'
        before,tail=html.split(start)
        _,after=tail.split(stop)
        def compact(v):
            if isinstance(v,(list,tuple)):
                return [compact(i) for i in v]
            return round(v,6) if isinstance(v,float) else v
        encoded=json.dumps({k:compact(v) for k,v in g.items()},separators=(',',':'))
        preview.write_text(before+start+encoded+stop+after)


if __name__=='__main__':
    build()
