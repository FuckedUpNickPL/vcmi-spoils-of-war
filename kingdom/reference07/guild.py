"""Generate private offline placement study from the extracted user UI and VCMI."""
import json,sys,base64,re
from pathlib import Path
src,assets,out=map(Path,sys.argv[1:])
raw=(src/'config/factions/tower.json').read_text()
grid=json.loads(raw.split('"guildSpellPositions"',1)[1].split(':',1)[1].split('"guildWindowPosition"')[0].strip().rstrip(','))
bar=base64.b64encode((assets/'castle_reference/layers/TPTHBAR/TPTHBAR_000.png').read_bytes()).decode()
spots=''
for level,row in enumerate(grid,1):
 for p in row:
  x,y=p['x'],p['y']
  assert y+96<=556
  spots+=f'<span style="left:{x}px;top:{y}px">{level}</span>'
assert len(grid)==5 and len(grid[0])==6
out.write_text('''<!doctype html><meta charset="utf-8"><title>Gildia • próba układu</title>
<style>
body{background:#101622;color:#edd49b;font:16px Georgia;margin:24px auto;width:800px}
main{width:800px;height:600px;background:radial-gradient(#393751,#151728);position:relative;outline:1px solid #96805a}
span,button,aside,footer{position:absolute;text-align:center;box-sizing:border-box}
span{width:76px;height:70px;border:1px dashed #9c895c;color:#ceb781;line-height:70px}
aside{left:332px;top:76px;width:144px;border-top:2px solid #d5ba74;padding-top:12px}
button,select{cursor:pointer;color:#ffe29b;background:#282132;border:1px solid #886d42;font:bold 14px Georgia}
button:focus,button:hover{outline:2px solid #ffd56b}
#entry{left:504px;top:556px;width:240px;height:18px;padding:0;background:#271c14 url(data:image/png;base64,'''+bar+''') center/100% 100%}
#leave{left:748px;top:556px;width:50px;height:40px}
footer{left:7px;top:556px;width:493px;height:18px;background:#120f1a;font-size:14px}
dialog{background:#241c31;border:2px solid #bca262;color:wheat;width:380px;padding:28px;line-height:1.55}
p{color:#c8c6ce;line-height:1.4}select{padding:5px}
</style>
<h2>Gildia Magów · Tower V &nbsp; <select id="state" aria-label="Poziom Akademii"><option>Brak Akademii</option><option>I</option><option selected>II</option><option>III</option></select></h2>
<main>'''+spots+'''<aside>Okno Gildii<br>332 × 76</aside><footer id="hint"></footer><button id="entry"></button><button id="leave" title="Poza zakresem próby" disabled>×</button></main>
<p>Makieta 800 × 600. Liczby wskazują poziomy zaklęć w punktach z konfiguracji Tower. Ramki są orientacyjne. Zmień stan i kliknij nazwę Akademii lub użyj Tab i Enter. Esc zamyka podgląd.</p>
<dialog id="panel"><div id="detail"></div><form method="dialog"><input type="submit" value="Zamknij"></form></dialog>
<script>
const [state,entry,hint,panel,detail]=['state','entry','hint','panel','detail'].map(id=>document.getElementById(id))
function render(){
 let i=state.selectedIndex
 entry.textContent='Akademia Transformacji'+['',' I',' II',' III'][i]
 entry.style.color=i?'#ffde87':'#bbb'
 hint.textContent=i?'Poziomy I–'+['','III','VI','VIII'][i]+' · 85% / 95% · ten sam poziom':'Kliknij, aby sprawdzić koszt budowy'
 entry.title=hint.textContent
 entry.onclick=()=>{detail.textContent=i?'Wejście do transformacji • '+hint.textContent+'. VIII wymaga uprawnienia. Symulacja nawigacji bez operacji na armii.':'Akademia I • 7500 złota, 5 drewna, 5 rudy. Pozostałe warunki do ustalenia.';panel.showModal()}
}
state.onchange=render;render()
</script>''')
