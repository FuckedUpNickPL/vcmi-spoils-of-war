"""Private staging only. Arguments: manifest, base delivery, Highlands delivery, UI preview, empty output."""
import csv,hashlib,json,sys,struct,shutil
from pathlib import Path
from PIL import Image

def map_def(im):
    assert im.size==(64,32) and im.mode=='RGBA'
    alpha=im.getchannel('A').point(lambda n:255 if n>=128 else 0)
    assert alpha.getbbox() and alpha.getbbox()[0]>=32
    rgb=Image.new('RGB',im.size)
    rgb.paste(im.convert('RGB'),mask=alpha)
    q=rgb.quantize(248,dither=Image.Dither.NONE)
    pixels=bytes(v+8 if mask else 0 for v,mask in zip(q.tobytes(),alpha.tobytes()))
    palette=bytes.fromhex('00ffff ff96ff ff64ff ff32ff ff00ff ffff00 b400ff 00ff00')+bytes(q.getpalette()[:744]).ljust(744,b'\0')
    header=struct.pack('<4I',0x43,64,32,1)+palette+struct.pack('<4I13sI',0,1,0,0,b'KE07.pcx',817)
    data=header+struct.pack('<8I',len(pixels),0,64,32,64,32,0,0)+pixels
    # Round-trip canvas geometry, row order and transparency against the source.
    offset=struct.unpack_from('<I',data,813)[0]
    assert struct.unpack_from('<8I',data,offset)==(2048,0,64,32,64,32,0,0)
    assert bytes(255 if i>=8 else 0 for i in data[offset+32:])==alpha.tobytes()
    return data

def main(manifest,base,high,ui,out):
    items={v['id']:v for v in json.loads(manifest.read_text())['artifacts']}
    out.mkdir(parents=True,exist_ok=False)
    root=Path(__file__).parent
    with (root/'ASSETS_V07.csv').open(encoding='utf-8-sig') as f:
        rows=list(csv.reader(f,delimiter=';'))[1:]
    seen=set()
    for row in rows:
        key,variant=row[:2]
        dest=out/row[4]
        dest.parent.mkdir(exist_ok=True,parents=True)
        if key in items:
            item=items[key]
            assert item['pl']==row[2] and item['en']==row[3]
            info=item['grafiki'][row[6]+'x'+row[7]]
            origin=high if int(item['nr'])>=62 else base
            source=(origin/info['path']).resolve()
            assert origin.resolve() in source.parents
            assert hashlib.sha256(source.read_bytes()).hexdigest()==info['sha256']
            seen.add(key)
        else:
            sub={'specialty':'specializations','skill':'engineering','rank':'ranks'}[key.split('.')[1]]
            source=ui/sub/('star.png' if sub=='ranks' else dest.name)
        with Image.open(source) as im:
            im.load()
            assert im.mode=='RGBA' and im.size==tuple(map(int,row[6:8]))
            if variant=='map':dest.write_bytes(map_def(im))
            else:shutil.copyfile(source,dest)
    assert seen==set(items) and len(list(out.rglob('*.def')))==65
    print('PASS: 65 map DEFs, 163 PNGs')
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
