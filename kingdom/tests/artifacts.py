from pathlib import Path
import json,sys
d=Path('generated/kingdom-evolution')
arts=json.loads((d/'Content/config/artifacts.json').read_text())
recipes=json.loads(Path('generated/fusion-recipes.json').read_text())
pl=json.loads((d/'Content/config/polish.json').read_text())
assert len(arts)==65 and len(pl)==195
parts=[]
for key,a in arts.items():
    if 'components' not in a:continue
    assert a['slot']=='MISC' and a['fusedComponents'] and a['class']=='RELIC'
    ids=a['components']
    assert recipes[key]['components']==ids
    parts.extend(ids)
    assert a['value']==sum(arts[i]['value'] for i in ids)==(40000 if len(ids)==4 else 15000)
    for i in ids:
        assert arts[i]['class']==('RELIC' if len(ids)==4 else 'MAJOR')
        assert arts[i]['value']==(10000 if len(ids)==4 else 5000)
assert len(parts)==len(set(parts))==49 and set(parts)==set(arts)-set(recipes)
if len(sys.argv)>1:
    for a in arts.values():
        for k,f in a['graphics'].items():
            file=Path(sys.argv[1])/'kingdom-evolution/Content'/('Sprites' if k=='map' else 'Data')/f
            assert file.is_file(),file
    print('PASS: 195 graphics references')
print('PASS: 49 parts and 16 irreversible sets')
