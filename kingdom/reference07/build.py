from pathlib import Path
import json,csv,re,sys,shutil,zipfile,subprocess
from xml.sax.saxutils import escape
root=Path(__file__).resolve().parent
engine=Path(sys.argv[1]).resolve()
out=Path(sys.argv[2]).resolve()
ui=out/'interface_reference'
art=out/'artifact_reference'
for d in (ui,art):d.mkdir(parents=True,exist_ok=True)
def write(path,d):path.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def table(path,rows):
 with path.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter=';')
  w.writeheader();w.writerows(rows)
data=[]
for r in csv.DictReader((root.parent/'ASSETS_V07.csv').open(encoding='utf-8-sig'),delimiter=';'):
 g=r['ID'].split('.')[1]
 path=Path(r['ścieżka'])
 w,h=int(r['szerokość']),int(r['wysokość'])
 variant=r['wariant']
 name=r['PL'].replace('Akademia ','Akademia Transformacji ')
 row=dict(id=r['ID']+'.'+variant,design=r['ID'],variant=variant,pl=name,en=r['EN'].replace('Academy ','Transformation Academy '),file=path.name,path=path.as_posix(),width=w,height=h,format=r['format'],color=r['alfa'],use=r['zastosowanie'],loader=r['ładowanie'],status='awaiting_art',license='pending')
 if g=='rank':
  row.update(status='approved',use='pojedyncza gwiazdka powielana w UI')
 if g=='artifact' and variant=='map':
  row.update(color='DEF 8 bit, 256 indeksów, 0 przezroczysty, 1–7 zarezerwowane',sourcePNG=path.with_suffix('.png').name,frames=1)
 data.append(row)
assert len(data)==228
for group,folder in [('artifact',art),('interface',ui)]:
 items=[v for v in data if v['design'].split('.')[1] in (['specialty','skill','rank'] if group=='interface' else [group])]
 table(folder/'files.csv',[{k:v[k] for k in data[0] if k not in ('sourcePNG','frames')} for v in items])
assert len({d['id'] for d in data})==228
assert len({d['design'] for d in data})==79
write(out/'ASSET_MANIFEST.json',dict(version='0.7',engine='VCMI 1.7.3',units='px at 1x',totals=dict(baseDesigns=79,baseOutputs=228,newBuildingAssets=0),assets=data))
for fn,target in [('requirements.md',out/'ASSET_REQUIREMENTS.md'),('interface.md',ui/'README.md'),('art.md',art/'README.md')]:
 shutil.copyfile(root/fn,target)
with zipfile.ZipFile(out.with_suffix('.zip'),'w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(out.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(out))
print(len(data),'entries')
