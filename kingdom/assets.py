"""Generate the delivery contract; validate files only when explicitly supplied."""
import csv, json, struct, sys
from pathlib import Path
root=Path(__file__).parent
catalog=json.loads((root/'catalog.json').read_text())
rows=[]
def add(group,key,pl,en,variant,w,h,loader,usage,fmt='png',stage='do uzgodnienia'):
    path=f'kingdom-evolution/Content/{"Sprites" if fmt=="def" else "Data"}/ke07/{group}/{key}_{variant}.{fmt}'
    rows.append([f'ke07.{group}.{key}',variant,pl,en,path,fmt.upper(),w,h,
                 '256 kolorów, indeks 0 przezroczysty, cienie DEF' if fmt=='def' else 'sRGB RGBA 8 bit/kanał, prosta alfa',
                 usage,loader,'autor i prawo dystrybucji do potwierdzenia',stage])
for item in catalog['sets'].values():
    for obj in [item,*item['parts']]:
        key,pl,en=[obj[k] for k in ('id','pl','en')]
        add('artifact',key,pl,en,'icon',44,44,'graphics.image','ekwipunek i nagroda')
        add('artifact',key,pl,en,'scenario',58,64,'graphics.scenarioBonus','premia scenariusza')
        add('artifact',key,pl,en,'map',64,32,'graphics.map','obiekt mapy, jedna klatka','def')
for key,obj in catalog['specializations'].items():
    for n in (32,44):
        add('specialty',key,obj['pl'],obj['en'],str(n),n,n,'nakładka CAnimImage / UN'+str(n),'wymiana' if n==32 else 'profil bohatera')
for i,name in enumerate(['Basic','Advanced','Expert']):
    for v,w,h in [('small',32,32),('medium',44,44),('large',82,93),('scenarioBonus',58,64)]:
        add('skill','engineering'+name,'Inżynieria Wojenna '+str(i+1),name+' War Engineering',v,w,h,'images.'+v,'ikona umiejętności')
for i in range(1,6):
    for v,w,h in [('list',30,6),('profile',50,10)]:
        add('rank',str(i),'Ranga '+str(i),'Rank '+str(i),v,w,h,'osobna warstwa ImagePath','pasek pod portretem, '+str(i)+' gwiazdek',stage='proponowany rozmiar, test UI')
assert len(set(r[0] for r in rows))==59
for faction in catalog['sets']:
    if faction=='dragon':continue
    for key,(pl,en) in catalog['buildings'].items():
        add('hall',key,pl+' ('+faction+')',en+' ('+faction+')',faction,150,70,'clientInfo.buildingsIcons, klatka wg ID','panel budowy','png','propozycja, potwierdzić układ miasta')
assert len({r[4].lower() for r in rows})==len(rows)==255
with (root/'ASSETS_V07.csv').open('w',encoding='utf-8-sig',newline='') as f:
    out=csv.writer(f,delimiter=';',lineterminator='\n')
    out.writerow('ID wariant PL EN ścieżka format szerokość wysokość alfa zastosowanie ładowanie licencja status'.split())
    out.writerows(rows)
if len(sys.argv)>1:
    errors=[]
    for row in rows:
        path=Path(sys.argv[1])/row[4]
        if not path.is_file():
            errors.append(str(path));continue
        with path.open('rb') as f: data=f.read(32)
        if row[5]=='PNG':
            valid=data[:8]==b'\x89PNG\r\n\x1a\n' and data[16:26]==struct.pack('>IIBB',*row[6:8],8,6)
        else:
            valid=data[4:16]==struct.pack('<III',*row[6:8],1)
        if not valid: errors.append(str(path))
    if errors:sys.exit(f'{len(errors)} missing/invalid headers: {errors[:3]}')
print('PASS: 59 base designs, 165 base exports, 90 proposed hall frames')
