from measure_castle import *
import tempfile
def test():
    palette=b'\0\xff\xff'+bytes(765)
    pic=struct.pack('<III',4,2,2)+bytes([1,0,0,1])+palette
    assert mask_rows(pic)==[1,2]
    shapes={'castle':dict(x=208,y=8,area='TZCSCAS3.bmp')}
    assert not check_site(shapes,{},800,374)['clear']
    masks={'TZCSCAS3':mask_rows(pic)}
    res=check_site(shapes,masks,800,374)
    assert res['overlaps']=={'castle':2} and res['alternativeXY']
    shapes['castle']['x']=288
    assert check_site(shapes,masks,800,374)['clear']
    frame=struct.pack('<IIIIIIIi',0,1,80,68,60,55,2,7)
    d=struct.pack('<4I',0,80,68,1)+bytes(768)+struct.pack('<4I',0,1,0,0)+bytes(13)+struct.pack('<I',817)+frame
    assert describe('TEST.DEF',d)['groups'][0]['frames'][0]['crop']==[2,7,60,55]
    with tempfile.TemporaryDirectory() as t:
        path=Path(t)/'H3bitmap.lod'
        z=zlib.compress(pic)
        path.write_bytes(b'LOD\0'+struct.pack('<II',200,1)+bytes(80)+struct.pack('<16sIIII',b'TZCSCAS3.PCX',124,len(pic),0,len(z))+z)
        assert list(entries(path,{'TZCSCAS3'}))[0][2]==pic
    print('PASS: LOD, DEF, indexed masks, missing, overlap, fallback and edge contact')
if __name__=='__main__':test()
