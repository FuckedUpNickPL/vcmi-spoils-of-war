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
add('rank','star','Gwiazdka rangi','Rank star','texture',10,10,'powtórzenie 1–5 razy','pasek pod portretem',stage='zatwierdzona')
assert len(set(r[0] for r in rows))==79
assert len({r[4].lower() for r in rows})==len(rows)==228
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
print('PASS: 79 base designs, 228 base exports')
