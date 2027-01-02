"""Read-only scan of unpacked town configuration fragments (see TEST_PLAN.md)."""
import json,re,sys
from pathlib import Path
root=Path(__file__).parent
rows={}
def read(path):
    raw=path.read_text(encoding='utf-8-sig')
    raw=re.sub(r'"(?:\\.|[^"\\])*"|//[^\n]*|/\*.*?\*/',lambda m:m[0] if m[0][0]=='"' else '',raw,flags=re.S)
    return json.loads(re.sub(r',\s*([}\]])',r'\1',raw))
def scan(tag,paths):
    town={}
    for path in paths:
        obj=read(path)
        key=next(iter(obj))
        assert not town or key==old
        old=key
        for k,v in obj[key].get('town',{}).items():
            if isinstance(v,dict):town.setdefault(k,{}).update(v)
            else:town[k]=v
    s=town.get('structures',{})
    b=town.get('buildings',{})
    ids=set(s)&set(b)
    guild=[f'mageGuild{i}' for i in range(1,town.get('mageGuild',0)+1)]
    tier=dict(castle=4,conflux=4,dungeon=5,fortress=1,inferno=4,necropolis=1,rampart=2,stronghold=4,tower=3,bulwark=3,cove=2,factory=6,grove=3,highlands=1,bastille=1,refugee=3,**{'bastille-old':1})[key]
    candidate=f'dwellingUpLvl{tier}'
    assert candidate in ids
    requested=['capitol','marketplace','castle','dwellingUpLvl4','dwellingUpLvl7',*guild]
    print(tag,key,len(s),len(b),set(requested)-ids,len(guild),town.get('buildingsIcons'),len(town.get('guildSpellPositions',[])))
    rows[tag]=dict(faction=key,barracksProposal=dict(id=candidate,units=town['creatures'][tier-1]),icons=town.get('buildingsIcons'),guildLevels=guild,
        sources={i:s[i] for i in requested+[candidate,'dwellingUpLvl8'] if i in ids},
        missing=sorted(set(requested)-ids))
for p in sorted((Path(sys.argv[1])/'config/factions').glob('*.json')):
    if p.stem not in ('random','neutral'):scan(p.stem,[p])
mods=Path(sys.argv[2])
for key in sorted({re.sub('-(town|structures|buildings|faction)$','',p.stem) for p in mods.glob('*.json')}):
    scan(key,sorted(mods.glob(key+'*.json')))

assert len(rows)==22
for r in rows.values():
    assert not r['missing'] and r['icons']
    assert all(v.get('animation') for v in r['sources'].values())
    r['reuse']={'royalPalace':'capitol','tradeCenter':'marketplace','greatCitadel':'castle',
                'royalBarracks':'dwellingUpLvl4' if r['faction']=='castle' else None,
                **{f'academy{i}':{'fromCurrentGuild':r['guildLevels']} for i in range(1,4)},
                **{k:None if 'dwellingUpLvl8' in r['sources'] else 'dwellingUpLvl7'
                   for k in ('legendaryDwelling','dwellingExpansion1','dwellingExpansion2')}}
(root/'generated/towns.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
