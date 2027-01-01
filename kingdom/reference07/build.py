from pathlib import Path
import json,csv,re,sys,shutil,zipfile,subprocess
from xml.sax.saxutils import escape
root=Path(__file__).resolve().parent
engine=Path(sys.argv[1]).resolve()
out=Path(sys.argv[2]).resolve()
castle=out/'castle_reference'
ui=out/'interface_reference'
art=out/'artifact_reference'
for d in (castle,ui,art):d.mkdir(parents=True,exist_ok=True)
def write(path,d):path.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def table(path,rows):
 with path.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter=';')
  w.writeheader();w.writerows(rows)
s=(engine/'config/factions/castle.json').read_text()
layers=json.loads('{'+s.split('"structures"',1)[1].split('{',1)[1].split('\n\t\t\t},',1)[0]+'}')
assert len(layers)==38
for name,v in layers.items():
 v.setdefault('z',0)
 v.update(width=None,height=None,frameCount=None)
hall=json.loads(s.split('"hallSlots"',1)[1].split(':',1)[1].split('"creatures"',1)[0].strip().rstrip(','))
pilot={'royalPalace':'capitol','tradeCenter':'marketplace','royalBarracks':'dwellingUpLvl4',
       'academy1':None,'academy2':None,'academy3':None,'legendaryDwelling':'dwellingUpLvl7',
       'dwellingExpansion1':'dwellingUpLvl7','dwellingExpansion2':'dwellingUpLvl7','greatCitadel':'castle'}
ids={'capitol':13,'marketplace':14,'dwellingUpLvl4':40,'dwellingUpLvl7':43,'castle':9}
archives='H3ab_bmp.lod h3abp_bm.lod H3bitmap.lod H3pbitma.lod H3ab_spr.lod h3abp_sp.lod H3sprite.lod'.split()
requested=set('TBCSBACK.bmp TOWNSCRN.bmp TPTHBKCS.bmp HALLCSTL.DEF TPTHBAR.DEF TPTHCHK.DEF UN32.DEF UN44.DEF SECSK32.DEF SECSKILL.DEF SECSK82.DEF ARTIFACT.DEF HPSXXX.PCX HPS000KN.PCX HPL000KN.PCX HPL129MK.PCX HPS129MK.PCX'.split())
for l in layers.values():
 requested.update(l[k] for k in ('animation','border','area','campaignBonus') if k in l)
write(castle/'castle_layers.json',dict(source='vcmi/vcmi 1.7.3 config/factions/castle.json',archives=archives,requested=sorted(requested),structures=layers,hallSlots=hall))
shutil.copyfile(root/'measure_castle.py',castle/'measure_castle.py')
table(castle/'order.csv',[dict(id=k,x=v['x'],y=v['y'],z=v['z'],animation=v['animation'],area=v.get('area',''),border=v.get('border',''),campaign=v.get('campaignBonus',''),width='LOD',height='LOD',frames='LOD') for k,v in sorted(layers.items(),key=lambda x:x[1]['z'])])
data=[]
for r in csv.DictReader((root.parent/'ASSETS_V07.csv').open(encoding='utf-8-sig'),delimiter=';'):
 g=r['ID'].split('.')[1]
 if g=='hall' and r['wariant']!='castle':continue
 path=Path(r['ścieżka'])
 w,h=int(r['szerokość']),int(r['wysokość'])
 variant=r['wariant']
 name=r['PL'].replace('Akademia ','Akademia Transformacji ')
 row=dict(id=r['ID']+'.'+variant,design=r['ID'],variant=variant,pl=name,en=r['EN'].replace('Academy ','Transformation Academy '),file=path.name,path=path.as_posix(),width=w,height=h,format=r['format'],color=r['alfa'],use=r['zastosowanie'],loader=r['ładowanie'],status='awaiting_art',license='pending')
 if g=='rank':
  row.update(status='proposed_layout',use='pasek poza twarzą, lista wymaga zmiany układu' if w==30 else 'osobna warstwa pod portretem profilu')
 if g=='hall':row.update(status='pilot_canvas',loader='źródło klatki clientInfo.buildingsIcons, nowy ID budynku')
 if g=='artifact' and variant=='map':
  row.update(color='DEF 8 bit, 256 indeksów, 0 przezroczysty, 1–7 zarezerwowane',sourcePNG=path.with_suffix('.png').name,frames=1)
 data.append(row)
assert len(data)==175
for group,folder in [('artifact',art),('interface',ui),('hall',castle)]:
 items=[v for v in data if v['design'].split('.')[1] in (['specialty','skill','rank'] if group=='interface' else [group])]
 table(folder/'files.csv',[{k:v[k] for k in data[0] if k not in ('sourcePNG','frames')} for v in items])
from layout import extend
layout=extend(hall)
write(castle/"hall_proposal.json",layout)
pilotRows=[]
for k,base in pilot.items():
 assert k in layout["iconRect"]
 v=layers[base] if base else dict(x=208,y=8,z=-3,width=80,height=68)
 folder='kingdom-evolution/Content/'
 orig=next(d for d in data if d['id']=='ke07.hall.'+k+'.castle')
 pilotRows.append(dict(id=k,name=orig['pl'],base=base,referenceFrame=ids.get(base),x=v['x'],y=v['y'],z=v['z'],w=v['width'],h=v['height'],source=v.get('animation'),area=v.get('area'),border=v.get('border'),hall=orig['file']))
 for t in ['animation','area','border']:
  fn=k+('_'+t+'.png' if t!='animation' else '.def')
  file=folder+('Sprites/' if t=='animation' else 'Data/')+'ke07/castle/'+fn
  data.append(dict(id='ke07.castle.'+k+'.'+t,design='ke07.castle.'+k,variant=t,pl=orig['pl'],en=orig['en'],file=fn,path=file,width=v['width'],height=v['height'],format='DEF' if t=='animation' else 'PNG',color={'animation':'DEF indeksowany 256 kolorów, 0 przezroczysty, 1–7 specjalne','border':'PNG-8, indeks 0 przezroczysty, paleta obrysu','area':'PNG RGBA8, alfa 0 poza i 255 wewnątrz'}[t],use='panorama Castle',loader='structures.'+k+'.'+t,status='requires_LOD' if base else 'candidate_needs_mask_test',reference=v.get(t),license='pending'))
table(castle/'pilot.csv',pilotRows)
assert len(set(d['path'].lower() for d in data))==len(set(d['id'] for d in data))==205
write(out/'ASSET_MANIFEST.json',dict(version='0.7',engine='VCMI 1.7.3',scope='Castle pilot only',units='px at 1x',origin='top left, x right y down',nullMeaning='unmeasured, do not draw until LOD supplied',totals=dict(baseDesigns=59,baseOutputs=165,hallCastle=10,sceneCastle=30),assets=data,castle=pilotRows))
for fn,target in [('requirements.md',out/'ASSET_REQUIREMENTS.md'),('castle.md',castle/'README.md'),('interface.md',ui/'README.md'),('art.md',art/'README.md')]:
 shutil.copyfile(root/fn,target)
exec((root/'plans.py').read_text())
with zipfile.ZipFile(out.with_suffix('.zip'),'w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(out.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(out))
print(len(layers),'layers,',len(data),'entries')
