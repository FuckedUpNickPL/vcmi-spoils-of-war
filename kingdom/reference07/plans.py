# ARCHIWUM: wycofany wariant osobnej panoramy. Nie używać do produkcji.
# Technical diagrams only. No original art is embedded.
def start(w,h):
 global parts
 parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><g font-family="DejaVu Sans" font-size="12">']
def rect(x,y,w,h,fill='#eef4f7',stroke='#a3b8c5'):
 parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}"/>')
def label(x,y,t,size=12,c='#122d44',bold=0):
 parts.append(f'<text x="{x}" y="{y}" font-weight="{700 if bold else 400}" font-size="{size}" fill="{c}">{escape(t)}</text>')
def line(x,y,u,v,col='#9aafbe'):
 parts.append(f'<path d="M{x} {y}L{u} {v}" stroke="{col}" fill="none"/>')
def emit(path):
 path.write_text(''.join(parts)+'</g></svg>')
 subprocess.run(['inkscape',str(path),'--export-filename='+str(path.with_suffix('.png'))],check=True)
start(800,600)
rect(0,0,800,600,'#f8fafc')
for i in range(0,800,50):
 line(i,0,i,380,'#dfe8ec')
 if i%100==0:label(i+2,373,str(i),10)
for j in range(0,370,50):
 line(0,j,800,j,'#dfe8ec')
 if j:label(775,j-3,str(j),10)
for v in layers.values():
 x,y=v['x'],v['y']
 parts.append(f'<circle cx="{x}" cy="{y}" r="3" fill="#8099ab"/>')
rect(208,8,80,68,'#ffecb6','#af6b10')
label(217,32,'D   I–III',14,'#754100',1);label(217,51,'80 × 68',12)
pins=[(0,154,16,154,'A   Pałac'),(413,264,432,303,'B   Handel'),(176,85,115,122,'C   Koszary'),(303,0,327,27,'E   Siedlisko'),(478,37,506,64,'F   Cytadela')]
for x,y,l,t,title in pins:
 line(x,y,l+5,t,'#00685d');rect(l,t-15,110,21,'#00685d','#00685d');label(l+6,t,title,12,'white',1)
 parts.append(f'<circle cx="{x}" cy="{y}" r="7" stroke="#00685d" stroke-width="2" fill="none"/>')
overlay=''.join(parts[parts.index(next(p for p in parts if '<circle' in p)):])
(castle/'overlay.svg').write_text(parts[0]+overlay+'</g></svg>')
rect(0,388,800,212,'#102b40','#102b40')
label(24,422,'CASTLE   /   Plan punktów zaczepienia',21,'white',1)
label(24,448,'Siatka co 50 px. Kółka wskazują początek DEF, nie granice budynków. Szare punkty to inne warstwy.',12,'#cee5ed')
for i,(k,name) in enumerate(zip(['royalPalace','tradeCenter','royalBarracks','academy1','legendaryDwelling','greatCitadel'],['Pałac','Centrum Handlowe','Koszary','Akademia • propozycja','Siedlisko i rozbudowy','Wielka Cytadela'])):
 d=next(a for a in pilotRows if a['id']==k)
 label(24+(i//3)*390,481+i%3*28,f"{chr(65+i)}   {name}     ({d['x']}, {d['y']})    z {d['z']}",13,'#ffda82' if i==3 else 'white')
label(24,577,'Schemat 800 × 600. Tło, sylwetki i kolizje wymagają plików gry. Dolne pole to legenda.',12,'#cee5ed')
emit(castle/'anchors.svg')
start(800,600);rect(0,0,800,600,'#f7fafc')
label(18,21,'CASTLE   /   Menu budowy • wariant pilotażowy',14,'#102b40',1)
rows=[['A  Pałac','F  Cytadela','Tawerna + specjalny','Kuźnia'],['B  Targ → Centrum','Gildia','Stocznia + specjalny'],['Specjalny 2','Przyrost III','D  Akademia I–III','Silos'],['I','II','III','C  IV → Koszary'],['V','VI','E  VII → VIII + I/II']]
for i,row in enumerate(rows):
 assert len(layout['hallSlots'][i])==len(row)
 for j,word in enumerate(row):
  x=400-77*len(row)-(len(row)-1)*20+194*j;y=35+104*i
  assert layout["iconRect"][layout["hallSlots"][i][j][0]]==[x+2,y+2,150,70]
  flag=word[1:3]=='  ' or word=='Silos'
  rect(x,y,154,92)
  rect(x+2,y+2,150,70,'#c7efe8' if flag else '#e7edf1')
  label(x+9,y+29,word,12,'#144158',1)
  label(x+9,y+54,f'x {x+2}   y {y+2}',11)
  label(x+9,y+86,'pole nazwy',10)
label(18,583,'Propozycja układu 4 / 3 / 4 / 4 / 3. Jedna płytka pokazuje następne dostępne ulepszenie.',13)
emit(castle/'hall.svg')
start(850,395);rect(0,0,850,395,'#f6fafb')
label(24,34,'PORTRETY   /   Geometria 4×',20,'#153952',1)
for x,w,h,sw,sh,title in [(30,48,32,30,6,'Lista 48 × 32'),(310,58,64,50,10,'Profil 58 × 64')]:
 label(x,63,title,14,'#153952',1)
 rect(x,77,w*4,h*4)
 label(x+12,109,'Pole chronione',13)
 rect(x+2*(w-sw),77+h*4+8,sw*4,sh*4,'#ffefb9','#b98629')
 label(x+2*(w-sw)+8,77+h*4+8+17,f'{sw} × {sh}',12)
label(30,264,'Pasek wymaga nowego',13);label(30,285,'miejsca w wierszu listy.',13)
for i,t in enumerate(['Pasek pod portretem','Osobna warstwa UI.','Stare złoto, 1–5 gwiazdek.','Nie zmieniać HPS ani HPL.','','Lista przygody','Wiersz 32 px → brak luzu.','Propozycja skoku 40 px.','','Profil bohatera','Obraz od (19, 19).','Pasek od (23, 85).']):label(575,65+i*24,t,14,'#153952',i in (0,5,9))
emit(ui/'portrait_layout.svg')
start(810,344);rect(0,0,810,344,'#f6fafb')
label(24,34,'ARTEFAKT   /   Pola eksportu 4×',20,'#153952',1)
for x,w,h,title in [(24,44,44,'Ekwipunek'),(236,58,64,'Scenariusz'),(508,64,32,'Mapa')]:
 label(x,62,f'{title}   {w} × {h}',14,'#153952',1)
 rect(x,74,4*w,4*h)
 if x==508:
  line(x+128,74,x+128,202)
  label(x+28,145,'cień');label(x+155,145,'obiekt')
  label(x,230,'DEF • paleta 256 indeksów',13)
  label(x,252,'Podział roboczy po 32 px.',13)
emit(art/'canvas.svg')
(castle/'preview.html').write_text('''<!doctype html><html lang="pl"><meta charset="utf-8"><title>Castle • punkty zaczepienia</title><style>body{background:#152c3e;color:white;font:16px system-ui;margin:24px}main{position:relative;width:800px;height:600px;background:#d8e2eb}img{position:absolute;inset:0}#base{max-width:800px}p{max-width:800px}</style>
<h2>Castle • punkty zaczepienia</h2><p>Wybierz lokalny PNG dokładnie 800 × 600 albo samo tło o szerokości 800 px. Plik pozostaje na komputerze. Znaczniki pokazują kotwice i propozycję Akademii. Nie mierzą masek kliknięć.</p>
<input id="pick" type="file" accept="image/png"><label><input id="toggle" type="checkbox" checked> Pokaż oznaczenia</label><p id="info">Współrzędne kursora</p><main id="box"><img id="base" alt=""><img id="toplayer" src="overlay.svg" alt="Znaczniki"></main>
<script>const el=id=>document.getElementById(id);el('toggle').onchange=e=>el('toplayer').hidden=!e.target.checked;el('pick').onchange=e=>{const f=e.target.files[0];if(!f)return;const u=URL.createObjectURL(f);const im=new Image;im.onload=()=>{if(im.width!==800||im.height>600){alert('Wymagany obraz 800 px szerokości, maks. 600 px wysokości.');URL.revokeObjectURL(u);return}el('base').src=u};im.src=u};el('box').onmousemove=e=>{const r=e.currentTarget.getBoundingClientRect();el('info').textContent='X '+Math.floor(e.clientX-r.left)+'   Y '+Math.floor(e.clientY-r.top)}</script></html>''')
