"""Generate VCMI definitions and a shared, stable order for reward rolls."""
from pathlib import Path
import json
root=Path(__file__).parent
sets=json.loads((root/'catalog.json').read_text())['sets']
out=root/'generated'
mod=out/'kingdom-evolution'
def write(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
arts={}
pl={}
groups=[]
for key in [k for k in sets if k!='dragon']+['dragon']:
    s=sets[key]
    parts=s['parts']
    price=10000 if key=='dragon' else 5000
    groups.append([a['id'] for a in parts])
    for a in parts+[s]:
        i=a['id']
        assert i not in arts
        path='ke07/artifact/'+i
        combo=a is s
        data=dict(type=['HERO'],slot=a['slot'],value=price*(len(parts) if combo else 1),
          graphics=dict(image=path+'_icon.png',scenarioBonus=path+'_scenario.png',map=path+'_map.def'))
        data['class']='RELIC' if combo or price==10000 else 'MAJOR'
        if combo:
            data.update(components=groups[-1],fusedComponents=True)
        for lang in ['en','pl']:
            name=a[lang]
            desc=('Permanent fusion. Uses one accessory slot.' if lang=='en' else 'Trwałe połączenie. Zajmuje jeden slot boczny.') if combo else (('Component of ' if lang=='en' else 'Składnik zestawu ') +s[lang]+'.')
            text=dict(name=name,description='{'+name+'}\n\n'+desc,event=name)
            if lang=='en': data['text']=text
            else:
                for field,value in text.items():pl['artifact.kingdom-evolution.'+i+'.'+field]=value
        arts[i]=data
assert len(arts)==65 and list(map(len,groups))==[3]*15+[4]
write(mod/'mod.json',dict(name='Kingdom Evolution',version='0.7.0',modType='Artifacts',author='VCMI Enhanced',description='Kingdom Evolution artifact module',compatibility=dict(min='1.7.3'),artifacts=['config/artifacts.json'],polish=dict(name='Kingdom Evolution',translations=['config/polish.json'])))
write(mod/'Content/config/artifacts.json',arts)
write(mod/'Content/config/polish.json',pl)
(out/'reward_ids.inc').write_text(''.join('    {'+', '.join(json.dumps('kingdom-evolution:'+i) for i in g)+'},\n' for g in groups))
