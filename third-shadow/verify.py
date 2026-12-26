"""Checks against the released files and the parametric paths. Run after build.py."""
from itertools import combinations
import json
import sys
from zipfile import ZipFile
import xml.etree.ElementTree as ET

import numpy as np
import trimesh as tr
import manifold3d as m

from build import (FULL, MINI, HERE, OUT, SEAT, SEVEN_ONE, PIXEL, rails, weight)


def analytic_tests():
    # Sieve, followed by repeated powers. Independent of build.weight's division.
    expected = np.zeros(200)
    remaining = set(range(2,200))
    while remaining:
        p = min(remaining)
        remaining.difference_update(range(p,200,p))
        k = 1
        while p**k < 200:
            expected[p**k] = 1/k
            k += 1
    assert np.array_equal(expected[2:],[weight(i) for i in range(2,200)])
    assert sum(expected==1) == 46 and expected[49] == .5
    print('Dial:', sum(expected==1),'primes,',sum((expected>0)&(expected<1)),'other prime powers')


def link_test(d):
    # Project onto the (x,z) plane after a generic horizontal rotation. Both
    # strands of every loop are strictly monotone in z. Check four strand pairs
    # over the same z intervals and sum signed crossings using depth order.
    z,r,a = rails(d)
    assert np.all(r[0,:,1:-1].min(axis=0) > r[1,:,1:-1].max(axis=0))
    xy = r * np.exp(1j*a)
    assert np.allclose(xy[0,:,[0,-1]],xy[1,:,[0,-1]])
    slope = np.max(abs(np.diff(xy))/np.diff(z))
    assert slope < 1
    pairs = list(combinations(range(len(d.primes)),2))
    for rotation in (.13579,1.78504):
        projected = xy*np.exp(1j*rotation)
        for i,j in pairs:
            delta = projected[:,i,None,:]-projected[None,:,j,:]
            left,right = delta[:,:,:-1],delta[:,:,1:]
            assert np.min(np.abs(delta.real)) > 1e-10
            u,v,k = np.where(left.real*right.real < 0)
            start = left[u,v,k]
            step = right[u,v,k]-start
            depth = (start-step*(start.real/step.real)).imag
            assert (np.abs(depth)>1e-6).all()
            signs = np.sign(step.real*depth)*np.where(u==v,1,-1)
            assert abs(signs.sum()) == 2, (i,j,signs)
    print(f'{d.name}: {len(pairs)} pairs each link once, max rib center travel {slope:.3f} mm/mm')


def section(mesh,h):
    return m.Manifold(m.Mesh(mesh.vertices.astype(np.float32),
                              mesh.faces.astype(np.uint32))).slice(h)


def read_image(bottom,top,deck):
    # Actual STL sections at the white pixel layer and the black window layer.
    white = section(bottom,deck+.35)
    mask = section(top,.55)
    lit = white-mask
    result = []
    for row in range(7):
        line = ''
        for col in range(11):
            x,y = (col-5)*PIXEL,(3-row)*PIXEL
            area = (lit ^ m.CrossSection.square((PIXEL,PIXEL),True).translate((x,y))).area()
            assert area < .01 or area > 3.6, (col,row,area)
            line += '1' if area > 1 else '0'
        result.append(line)
    assert result == SEVEN_ONE, result
    print('Read from the STLs:')
    print('\n'.join(line.replace('0',' ').replace('1','#') for line in result))


def layers(mesh):
    """Flag free-floating islands. An anchored span can still sag in plastic."""
    model = m.Manifold(m.Mesh(mesh.vertices.astype(np.float32),
                              mesh.faces.astype(np.uint32)))
    last = None
    for i in range(round(float(mesh.extents[2])*5)):
        height = .1+.2*i
        current = model.slice(height)
        if last is not None:
            for island in current.decompose():
                assert (island ^ last).area() > 1e-5, (height,island.bounds())
        last = current


def model(prefix):
    file = next(OUT.glob(prefix+'*.stl'))
    mesh = tr.load_mesh(file)
    assert mesh.is_volume and mesh.body_count == 1 and mesh.volume>0
    assert np.all(mesh.extents<256) and abs(mesh.bounds[0,2])<1e-5
    assert mesh.area_faces.min()>0
    with ZipFile(HERE/'A1'/(file.stem+'.3mf')) as archive:
        assert not any(k.lower().endswith('.gcode') for k in archive.namelist())
        cfg = json.loads(archive.read('Metadata/project_settings.config'))
        assert cfg['printer_model']=='Bambu Lab A1' and float(cfg['layer_height'])==.2
        assert cfg['enable_support']=='0'
        meta = ET.fromstring(archive.read('Metadata/model_settings.config'))
        assert int(meta.find('object/part/mesh_stat').get('face_count'))==len(mesh.faces)
    print(file.name,'closed, single body, mm',mesh.extents.round(2))
    if "--layers" in sys.argv:
        layers(mesh)
    return mesh


def fit(bottom,top,seat):
    low,high = (m.Manifold(m.Mesh(vert_properties=mesh.vertices.astype(np.float32),
                tri_verts=mesh.faces.astype(np.uint32))) for mesh in (bottom,top))
    assert low.status()==high.status()==m.Error.NoError
    for degrees in (0,17,71,180,277):
        aligned = high.rotate((0,0,degrees)).translate((0,0,seat))
        assert (aligned ^ low).volume() < 1e-4
        assert (aligned.translate((0,0,-.05)) ^ low).volume()>1


if __name__=='__main__':
    analytic_tests()
    for design in (MINI,FULL):
        link_test(design)
    key,window,mini,orbit,dial = map(model,['00a','00b','01','02','03'])
    read_image(key,window,1.6)
    read_image(dial,orbit,4)
    fit(key,window,3.)
    fit(dial,orbit,SEAT)
    print('Both assemblies seat and turn at all five test angles.')
