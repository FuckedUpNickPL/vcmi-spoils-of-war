"""Generate typed constants and a non-installed compatibility overlay."""
from pathlib import Path
import json,re,sys,math
root=Path(__file__).parent
b=json.loads((root/'BALANCE_V07.json').read_text())
cat=json.loads((root/'catalog.json').read_text())
out=root/'generated'
out.mkdir(exist_ok=True)
def write(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def flatten(data,prefix=''):
    for k,v in data.items():
        name=prefix+k
        if isinstance(v,dict):yield from flatten(v,name+'_')
        elif isinstance(v,list):yield f'inline constexpr std::array<int,{len(v)}> {name}{{{",".join(map(str,v))}}};'
        elif type(v)==int:yield f'inline constexpr int {name}={v};'
lines=['#pragma once','#include <array>','#include <string_view>','namespace ke07::cfg {']
lines.extend(flatten({k:v for k,v in b.items() if k not in ('units','buildings')}))
nidhogg=json.loads((root/'Nidhogg_VIII.json').read_text())
assert nidhogg['source']=='demonicfafnir' and nidhogg['target']=='runicNidhogg'
assert nidhogg['gold']-3500==nidhogg['upgradeGold'] and nidhogg['rareAmount']-2==nidhogg['upgradeOre']
assert nidhogg['maxTriggersPerStackRound']==1 and nidhogg['rareResource']=='ore'
lines.extend(flatten({k:v for k,v in nidhogg.items() if type(v)==int},'runic_'))
lines+=['struct Stage { std::string_view id,pl,en; int gold,wood,ore,rare; };','inline constexpr std::array<Stage,10> stages{{']
for key,cost in b['buildings'].items():
    fields=[key,*cat['buildings'][key],cost['gold'],cost['wood'],cost['ore'],cost['rareTotal']]
    lines.append(' {'+','.join(json.dumps(x,ensure_ascii=False) for x in fields)+'},')
lines.append('}};')
lines+=['struct Path { std::string_view id; std::array<std::string_view,4> skills; };','inline constexpr std::array<Path,10> paths{{']
for k,v in cat['specializations'].items():
    assert len(set(v['skills']))==4
    lines.append(' {"'+k+'",{'+','.join(json.dumps(a) for a in v['skills'])+'}},')
lines+=['}};','}']
(out/'balance.h').write_text('\n'.join(lines)+'\n')
assert [sum(d[k] for d in b['buildings'].values()) for k in ('gold','wood','ore','rareTotal')]==[342500,165,165,100]
assert len(cat['sets'])==16 and sum(len(s['parts']) for s in cat['sets'].values())==49
# Merge these fields into the final artifact definitions before registration.
recipes={}
used=set()
for key,item in cat['sets'].items():
    parts=[part['id'] for part in item['parts']]
    assert len(parts)==len(set(parts))==(4 if key=='dragon' else 3)
    assert not used.intersection(parts) and item['id'] not in recipes
    assert item['slot']=='MISC' and item['fusedComponents'] is True
    used.update(parts)
    recipes[item['id']]=dict(slot=item['slot'],fusedComponents=item['fusedComponents'],components=parts)
assert used.isdisjoint(recipes)
write(out/'fusion-recipes.json',recipes)
assert set(cat['upgrades'].values())==set(b['units'])
components=[]
rates={}
for faction in 'castle rampart tower inferno necropolis dungeon stronghold fortress conflux'.split():
    for part in cat['sets'][faction]['parts']:
        bonus=part['bonus']
        effect=bonus['effect']
        amount=bonus['amount']
        # Non-stacking overlapping selectors must agree on their value.
        assert rates.setdefault((faction,effect),amount)==amount
        components.append('  {'+', '.join(map(json.dumps,[part['id'],faction,bonus['line'],effect,amount]))+'},')
assert len(components)==27
(out/'components.inc').write_text('inline constexpr ComponentRule componentRules[] = {\n'+'\n'.join(components)+'\n};\n')

if len(sys.argv)<3:sys.exit(0)
vcmi,wog=map(Path,sys.argv[1:3])
def read(k):
    # Only the audited WoG configuration subset, never arbitrary mod archives.
    text=(wog/(k+'.json')).read_text()
    return json.loads(re.sub(r',\s*([}\]])',r'\1',re.sub(r'//[^\n]*','',text)))[k]
wand=read('magicWand')['bonuses']
assert {x['subtype']:x['addInfo'] for x in wand.values() if x['type']=='SPECIAL_UPGRADE'}==cat['upgrades']
for k in ('gorynych','dracolich'):assert read(k)['aiValue']>0
core=''.join(f.read_text() for f in (vcmi/'config/creatures').glob('*.json'))
skills=(vcmi/'config/skills.json').read_text()
for p in cat['specializations'].values():
    for skill in p['skills']:assert re.search(r'^\t"'+skill+r'"\s*:',skills,re.M)
for k in cat['upgrades']:assert re.search(r'^\t"'+k+r'"\s*:',core,re.M)
def score(v):
    # Relative stat model for simulation only. Ability changes require battle calibration.
    return (v['hitPoints']*(v['damage']['min']+v['damage']['max'])*(20+v['attack'])*(20+v['defense'])*(10+v['speed']))
overlay={}
report={}
for key,u in b['units'].items():
    old=read(key)
    assert old['level']==8 and old['aiValue']>0
    assert set(old['cost'])=={'gold',u['rareResource']}
    patch=dict(attack=u['attack'],defense=u['defense'],hitPoints=u['hp'],speed=u['speed'],
               damage=dict(min=u['damageMin'],max=u['damageMax']),cost={'gold':u['gold'],u['rareResource']:u['rareAmount']})
    ai=round(old['aiValue']*math.sqrt(score(patch)/score(old)))
    report[key]=dict(original=old['aiValue'],statEstimate=ai,needsAbilityCalibration=True)
    patch['aiValue']=ai
    overrides={'supremeArchangel':('resurrection100hp','SPECIFIC_SPELL_POWER',125),
               'bloodDragon':('drainsLife','LIFE_DRAIN',50),
               'diamondDragon':('generateGems','GENERATE_RESOURCE',0),
               'hellHydra':('regenerates','HP_REGENERATION',0)}
    if key in overrides:
        name,kind,value=overrides[key]
        assert old['abilities'][name]['type']==kind
        patch['abilities']={name:{'val':value}}
    if key=='sacredPhoenix':
        assert old['abilities']['rebirthOnce']['val']==1
        patch['abilities']={'rebirth':{'val':b['dragon']['phoenixRebirthPct'],'subtype':'rebirthSpecial'}}
    if key=='bloodDragon':patch['abilities']['ke07NoReply']={'type':'BLOCKS_RETALIATION'}
    if key=='lordOfThunder':patch['abilities']={'ke07Range':{'type':'NO_DISTANCE_PENALTY'}}
    overlay['wake-of-gods.level8units:'+key]=patch
write(out/'ai-candidates.json',report)
mod=out/'prototype'/'ke07-wog'
write(mod/'mod.json',{'name':'Kingdom Evolution – WoG development overlay','description':'Incomplete stat simulation. Do not install in live games.','version':'0.7.0','author':'Kingdom Evolution','modType':'Creatures','depends':['wake-of-gods.level8units'],'creatures':['config/ke07/units']})
write(mod/'Content/config/ke07/units.json',overlay)
print('PASS: 9 WoG upgrade pairs, 10 paths, building totals, all unit costs')
