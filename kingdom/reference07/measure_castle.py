"""Read-only local H3 LOD metadata inspection. No network, no resource export."""
from pathlib import Path
import struct,json,sys,zlib
HERE=Path(__file__).resolve().parent
def u(b,i):return struct.unpack_from('<I',b,i)[0]
def entries(p,wanted):
    with p.open('rb') as f:
        header=f.read(92)
        if header[:3]!=b'LOD' or u(header,8)>200000:raise ValueError(p.name)
        for i in range(u(header,8)):
            f.seek(92+32*i)
            name,offset,size,kind,packed=struct.unpack('<16sIIII',f.read(32))
            name=name.split(b'\0')[0].decode('ascii','replace').upper()
            stem=name.split('.')[0]
            if stem not in wanted:continue
            if max(size,packed)>64000000:raise ValueError(name)
            f.seek(offset)
            data=f.read(packed or size)
            if packed:data=zlib.decompressobj().decompress(data,size+1)
            if len(data)!=size:raise ValueError(name)
            yield stem,name,data
def describe(name,d):
    if name.endswith('.DEF'):
        pos=784
        groups=[]
        for _ in range(u(d,12)):
            group,count=struct.unpack_from('<II',d,pos)
            pos+=16+13*count
            if count>10000 or pos+4*count>len(d):raise ValueError(name)
            frames=[]
            for j in range(count):
                off=u(d,pos+4*j)
                codec,w,h,cw,ch,x,y=struct.unpack_from('<IIIIIii',d,off+4)
                frames.append(dict(codec=codec,canvas=[w,h],crop=[x,y,cw,ch]))
            pos+=4*count
            groups.append(dict(group=group,count=count,frames=frames))
        return dict(width=u(d,4),height=u(d,8),groups=groups)
    if d[:2]==b'BM':return dict(width=u(d,18),height=abs(struct.unpack_from('<i',d,22)[0]))
    if d[:4]==b'\x89PNG':
        w,h=struct.unpack_from('>II',d,16)
        return dict(width=w,height=h)
    if u(d,0) not in (u(d,4)*u(d,8),3*u(d,4)*u(d,8)):raise ValueError('unknown bitmap')
    return dict(width=u(d,4),height=u(d,8))
def mask_rows(d):
    # Raw H3 indexed PCX; no guess for BMP, PNG or RGB files.
    w,h=u(d,4),u(d,8)
    if not (0<w<=2048 and 0<h<=2048 and u(d,0)==w*h and len(d)==12+w*h+768):
        raise ValueError('unsupported mask')
    palette=d[-768:]
    solid=[palette[i:i+3]!=bytes([0,255,255]) for i in range(0,768,3)]
    if not any(not x for x in solid):raise ValueError('no cyan key')
    return [sum(1<<x for x,c in enumerate(d[12+y*w:12+(y+1)*w]) if solid[c]) for y in range(h)]
def check_site(structures,masks,width,height):
    x,y,w,h=208,8,80,68
    missing=[];overlaps={};allrows=[0]*height
    for name,v in structures.items():
        if not v.get('area'):continue
        key=v['area'].upper().split('.')[0]
        if key not in masks:
            missing.append(key);continue
        hits=0
        for line,row in enumerate(masks[key]):
            yy=v['y']+line
            if yy<0 or yy>=height:continue
            bits=(row<<v['x']) if v['x']>=0 else (row>>-v['x'])
            allrows[yy]|=bits
            if y<=yy<y+h:hits+=bin((bits>>x)&((1<<w)-1)).count('1')
        if hits:overlaps[name]=hits
    report=dict(site=[x,y,w,h],unknown=missing,overlaps=overlaps,
                clear=not missing and not overlaps and width>=x+w and height>=y+h)
    if not missing and not report['clear']:
        # Search all horizontal starts at once via bitset dilation.
        best=None
        for yy in range(2,height-h-1):
            taken=0
            for row in allrows[yy-2:yy+h+2]:taken|=row
            starts=0
            for i in range(w+4):starts|=taken>>i
            for xx in range(2,width-w-1):
                if (starts>>(xx-2))&1:continue
                candidate=((xx-x)**2+(yy-y)**2,xx,yy)
                if best is None or candidate<best:best=candidate
        report['alternativeXY']=best[1:] if best else None
    return report
def main():
    loc=Path(sys.argv[1]).expanduser() if len(sys.argv)>1 else Path.home()/'Library/Application Support/vcmi/Data'
    files={f.name.lower():f for f in loc.iterdir() if f.is_file()}
    config=json.loads((HERE/'castle_layers.json').read_text())
    wanted={x.upper().split('.')[0] for x in config['requested']}
    result={};masks={}
    for file in config['archives']:
        if file.lower() not in files:continue
        for key,name,data in entries(files[file.lower()],wanted):
            if key.startswith("TZCS"):
                masks.pop(key,None)
                try:masks[key]=mask_rows(data)
                except (ValueError,struct.error):pass
            try:result[key]=dict(archive=file,entry=name,**describe(name,data))
            except (ValueError,struct.error):result[key]=dict(archive=file,entry=name,error='format')
    if not result:sys.exit('Brak pasujących zasobów LOD. Podaj katalog Data jako argument.')
    report=dict(found=result,missing=sorted(wanted-set(result)))
    bg=result.get('TBCSBACK',{})
    if 0<bg.get('width',0)<=2048 and 0<bg.get('height',0)<=2048:
        report['academyBaseMasks']=check_site(config['structures'],masks,bg['width'],bg['height'])
    path=Path.cwd()/'CASTLE_MEASUREMENTS.json'
    with path.open('x') as out:json.dump(report,out,indent=2)
    print(path,len(result),'zasobów. Bez eksportu obrazów.')
if __name__=='__main__':main()
