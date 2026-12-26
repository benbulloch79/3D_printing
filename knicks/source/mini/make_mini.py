"""Two-thirds Garden Spin, in millimeters. Reuses the original net and ball."""
import sys
from pathlib import Path
from math import pi, sin, cos

import numpy as np
import trimesh as tr

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from build import C, M, brick, turned, pedestal, basketball, combine, m

SCALE = 2 / 3
DECK = 10 * SCALE
BALL_Z = 45.45 * SCALE
SIGN_Y = -41 * SCALE + 1
OUT = HERE / 'print'


def arc(x):
    return 5.25 - 3.55 * (x / 25.4) ** 2


# Chiseled corners and tapered uprights, drawn for a 0.4 mm nozzle.
letters = {
    'K': [(0,0),(3.5,0),(3.5,4.4),(4.6,5.45),(6.4,4.3),(6.4,0),(10,0),
          (10,5.35),(7.5,6.9),(10,8.6),(10,12),(6.4,12),(6.4,9.45),
          (3.5,7.65),(3.5,12),(0,12)],
    'N': [(0,0),(3.45,0),(3.45,6.45),(6.55,2.9),(6.55,0),(10,0),(10,12),
          (6.55,12),(6.55,7.45),(3.0,12),(0,12)],
    'I': [(0,0),(10,0),(10,12),(0,12)],
    'C': [(2,0),(10,0),(10,2.5),(3.55,2.5),(3.55,9.5),(10,9.5),(10,12),
          (2,12),(0,10.3),(0,1.7)],
    'S': [(1.8,0),(8.3,0),(10,1.3),(10,5.45),(3.5,8.25),(3.5,9.75),
          (6.55,9.75),(6.55,8.55),(10,8.55),(10,10.6),(8.2,12),(1.7,12),
          (0,10.6),(0,6.65),(6.55,3.85),(6.55,2.25),(3.5,2.25),
          (3.5,3.55),(0,3.55),(0,1.3)]
}


def knicks():
    widths = (8.6, 8.8, 3.35, 7.45, 8.6, 8.45)
    gap = 1.06
    x0 = -(sum(widths) + 5*gap) / 2
    shapes = []
    for char, width in zip('KNICKS', widths):
        points = []
        for u, v in letters[char]:
            x = x0 + u*width/10
            fraction = v/12
            top = 15.65 - 1.45*(x/25.4)**2
            if char in 'KS' and abs(x)>15:
                top += .85
            points.append((x*(1-.115*fraction), arc(x)*(1-fraction) + top*fraction))
        shapes.append(C(points))
        x0 += width + gap
    return C.batch_boolean(shapes, m.OpType.Add)


# Compact squared counters in the upper line keep the smaller text open.
upper = {
    'N': [(0,0),(3,0),(3,6),(7,0),(10,0),(10,12),(7,12),(7,6),(3,12),(0,12)],
    'E': [(0,0),(10,0),(10,2.6),(3.5,2.6),(3.5,4.8),(9,4.8),(9,7.2),
          (3.5,7.2),(3.5,9.4),(10,9.4),(10,12),(0,12)],
    'W': [(1,0),(4,0),(5,5),(6,0),(9,0),(10,12),(7.5,12),(7,5),
          (6,10),(4,10),(3,5),(2.5,12),(0,12)],
    'Y': [(3.4,0),(6.6,0),(6.6,4.6),(10,12),(6.6,12),(5,7.7),(3.4,12),(0,12),(3.4,4.6)],
    'O': [(1.8,0),(8.2,0),(10,1.6),(10,10.4),(8.2,12),(1.8,12),(0,10.4),(0,1.6)],
    'R': [(0,0),(3.25,0),(3.25,4.35),(4.7,4.35),(7,0),(10.4,0),(7.9,4.8),
          (10,6.1),(10,10.5),(8,12),(0,12)],
    'K': [(0,0),(3.25,0),(3.25,4.4),(4.6,5.65),(6.9,0),(10.4,0),
          (6.85,7.65),(10.3,12),(6.6,12),(3.25,7.65),(3.25,12),(0,12)]
}


def new_york():
    widths = [3.1, 2.7, 4.15, 2.95, 3.05, 3.1, 3.1]
    x0 = -(sum(widths)+5*.68+1.65)/2
    shapes = []
    for ch,w in zip('NEWYORK',widths):
        def map_points(coords):
            return C([(x0 + u*w/10, 17.54 + v*.385 - .004*(x0+u*w/10)**2) for u,v in coords])
        shape = map_points(upper[ch])
        if ch=='O':
            shape -= map_points([(3.2,2.5),(6.8,2.5),(6.8,9.5),(3.2,9.5)])
        if ch=='R':
            shape -= map_points([(3.25,6.7),(6.85,6.7),(6.85,9.6),(3.25,9.6)])
        shapes.append(shape)
        x0 += w + (1.65 if ch=='W' else .68)
    return C.batch_boolean(shapes,m.OpType.Add)


def star(x,y,r):
    return C([(x + sin(i*pi/5)*r*(.51 if i%2 else 1),
               y + cos(i*pi/5)*r*(.51 if i%2 else 1)) for i in range(9,-1,-1)])


def mirror_polygon(right):
    return C(right + [(-x,y) for x,y in reversed(right)])


def relief(shape, start, end):
    return M.extrude(shape,end-start).translate((0,0,start))


def sign():
    crest = mirror_polygon([(22.6,0),(26.9,1.1),(25.75,8.2),(33,16.1),(24.25,16.1),
                            (23.9,17),(16.4,18.3),(15.1,17.65),(14.55,22.35),
                            (8.0,22.9),(.3,23.15)])
    plate = relief(crest,0,2)
    tab = brick(0,-1.45,1,43.8,3.9,2)
    panel = mirror_polygon([(22.45,.92),(25.85,1.73),(23.25,16.1),(16.6,17.28),
                            (15.35,16.48),(9,16.55),(.2,16.58)])
    for direction in (1,-1):
        wing = C([(24,9.0),(25.2,9.0),(30.95,15.25),(22,15.25)])
        wing -= C([(24.15,9.75),(28.9,14.3),(23,14.3)])
        panel += wing if direction==1 else wing.mirror((1,0))
    orange = relief(panel + new_york(),1.8,2.8)
    details = knicks() + star(0,2.95,1.92)
    for side in (-1,1):
        details += star(5.25*side,2.9,1.5)
        trail = C([(7.7,2.48),(10.8,2.48),(15.4,2.95),(7.7,3.36)])
        details += trail if side==1 else trail.mirror((1,0))
    assert (details-panel).area() < 1e-5
    return combine([plate,tab,orange,relief(details,2.6,3.6)])


def save(shape,name):
    assert shape.status() == m.Error.NoError
    mesh = shape.to_mesh()
    path = OUT/(name+'.stl')
    tr.Trimesh(mesh.vert_properties[:,:3],mesh.tri_verts).export(path)
    check = tr.load_mesh(path)
    print(name,check.extents,check.is_volume,check.body_count)
    assert check.is_volume and check.body_count == 1


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    stand = pedestal().scale(SCALE)
    # Retain 0.40 mm radial play even at the smaller scale.
    socket = turned([(0,-1),(4,-1),(4,0),(3.07,.93),(3.07,17.23),(0,20.3)],96)
    ball = basketball().scale(SCALE) - socket
    label = sign()
    mounted = label.rotate((90,0,0)).translate((0,SIGN_Y,DECK))
    assert (stand ^ mounted).volume() < 1e-5
    envelope = turned([(0,0),(9.4,0),(16.1,6.7),(22.75,13.4),
                       (22.75,45.34),(0,45.34)]) - socket
    assert (stand ^ envelope.translate((0,0,BALL_Z+.01))).volume() < 1e-5
    assert (stand ^ ball.translate((0,0,BALL_Z-.2))).volume() > 0
    for part,name in [(stand,'01-net'),(label,'02-sign'),(ball,'03-ball')]:
        save(part,name)

