"""Exercise the saved parts, including their actual shadows at four orientations."""
import json
from math import degrees
from zipfile import ZipFile
from xml.etree import ElementTree as ET

import numpy as np
import trimesh
from build import (M, HERE, m, GUIDE, LID, SEAT, DECK, angle, cells, geometry)

# Reference images written separately from the generator.
expected = {
    17:  ['00010011100','00110000100','00010001000','00010001000','00111001000'],
    71:  ['00111001000','00001011000','00010001000','00010001000','00010011100'],
    127: ['01001110111','11000010001','01001110010','01001000010','11101110010'],
    181: ['01001110010','11001010110','01001110010','01001010010','11101110111'],
}


def load(name, switches):
    mesh = trimesh.load_mesh(HERE/'print'/(name+'.stl'))
    assert mesh.is_volume and mesh.body_count==1 and mesh.area_faces.min()>0
    assert np.max(mesh.extents) < 256 and abs(mesh.bounds[0,2]) < 1e-5
    part = M(m.Mesh(mesh.vertices.astype('float32'),mesh.faces.astype('uint32')))
    assert part.status()==m.Error.NoError
    last=None
    for i in range(round(mesh.extents[2]*5)):
        section=part.slice(.1+i*.2)
        if last is not None:
            assert all((piece ^ last).area()>1e-5 for piece in section.decompose())
        last=section
    with ZipFile(HERE/'A1'/(name+'.3mf')) as f:
        assert f.testzip() is None
        assert not any(k.endswith('.gcode') for k in f.namelist())
        meta=ET.fromstring(f.read('Metadata/model_settings.config'))
        assert int(meta.find('object/part/mesh_stat').get('face_count'))==len(mesh.faces)
        cfg=json.loads(f.read('Metadata/project_settings.config'))
        assert cfg['printer_model']=='Bambu Lab A1' and cfg['nozzle_diameter']==['0.4']
        assert float(cfg['layer_height'])==.2 and cfg['enable_support']=='0'
        change=ET.fromstring(f.read('Metadata/custom_gcode_per_layer.xml'))
        assert [(round(5*float(c.get('top_z'))),int(c.get('extruder'))) for c in
                change.findall('plate/layer')]==switches
    print(name,'closed mesh, anchored layers, A1 profile and switches OK')
    return part


def main():
    saved=json.loads((HERE/'preview.html').read_text().split("/* layout */")[1].split("/* end layout */")[0])
    for k,v in geometry().items():
        assert np.allclose(saved[k],v,atol=1e-6,rtol=0),k
    key=load('01-key',[(9,2)])
    face=load('02-face',[(10,2),(13,3)])
    white=key.slice(DECK+.4)
    mask=face.slice(.7)
    # Keep the optical area, excluding the rim and the alignment marks.
    field=m.CrossSection.circle(44.7,quality=360)
    light=white ^ field
    windows=field-mask
    assert len(light.decompose())==220 and len(windows.decompose())==55
    assert len(white.decompose())==220+198+1
    assert 0 < GUIDE-LID < .4
    for n,ref in expected.items():
        a=degrees(angle(n))
        # The tray turns while the face stays fixed, positive CAD rotation is CCW.
        visible=light.rotate(a) ^ windows
        bits=[]
        for _,_,x,y in cells():
            sample=m.CrossSection.square((2.5,2.5),True).translate((x,-y))
            area=(visible ^ sample).area()
            assert area < .001 or area > 1.60, (n,x,y,area)
            bits.append('1' if area>1 else '0')
        assert ''.join(bits)==''.join(ref),n
        print(n, 'aligned,',bits.count('1'),'bright pixels')
    # Check the 198 dial positions for stray copies and sample collisions
    # every 15 degrees. The upper plate rests on a flat, circular ledge.
    hits=[]
    for n in range(2,200):
        view=light.rotate(degrees(angle(n))) ^ windows
        if view.area()<.01:
            continue
        pixels=np.array([(view ^ m.CrossSection.square((2.5,2.5),True).translate((x,-y))).area()
                         for _,_,x,y in cells()])
        if any(''.join('1' if v>1 else '0' for v in pixels)==''.join(r) for r in expected.values()):
            hits.append(n)
    print('Recognizable ticks at the 1 mm² threshold:',hits)
    assert hits==list(expected)
    assert (face.translate((0,0,SEAT-.05)) ^ key).volume()>0
    # All face material below the rim is confined inside its circular guide.
    assert face.slice(.5).bounds()[2] <= LID+.0001
    for a in range(0,360,15):
        assert (face.rotate((0,0,a)).translate((0,0,SEAT)) ^ key).volume()<.001
    print('Assembly checks passed')


if __name__=='__main__':
    main()
