import os,subprocess,tempfile,zipfile,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from check_profile import compare,profile
assert len(set(profile['towns']))==15
with tempfile.TemporaryDirectory() as d:
    home=Path(d)
    (home/'Downloads').mkdir()
    root=home/'Library/Application Support/vcmi'
    (root/'config').mkdir(parents=True)
    (root/'config/modSettings.json').write_text(json.dumps(dict(activePreset='test',presets=dict(test=dict(mods=['bastille','highlands-town','hota'],settings=dict(hota=dict(bulwark=False)))))))
    for mod in ['highlands-town','hota/Mods/Bulwark','bastille']:
        folder=root/'Mods'/mod
        folder.mkdir(parents=True)
        (folder/'mod.json').write_text('{"version":"3.04"}')
        (folder/'private.txt').write_text('skip')
    subprocess.run(['bash','VCMI07_Mac.command'],env=dict(os.environ,HOME=d),check=True,stdout=subprocess.DEVNULL)
    archive=next((home/'Downloads').glob('*.zip'))
    with zipfile.ZipFile(archive) as z: assert not any('private' in f for f in z.namelist())
    report=compare(archive)
    assert ('conflict','bastille') in report and ('disabled','hota.bulwark') in report
    assert not any(row[1]=='highlands-town' for row in report)
    assert ('not found in scan','grove') in report
print('PASS: Mac collector fixture, 15 towns, preset and conflict checks')
assert 'wake-of-gods.level8units' in profile['required']
assert 'wake-of-gods.commanders' in profile['exclude']
assert not set(profile['required']).intersection(profile['exclude'])
from preset import export
source={'activePreset':'default','presets':{'default':{'mods':['hota'],'settings':{'hota':dict.fromkeys(['gamebalance','gamebalance.skills','gamebalance.skills.artillery','gamebalance.skills.ballistics','bulwark'],True)}}}}
before=json.dumps(source)
h=export(source)['settings']['hota']
assert json.dumps(source)==before
assert {k for k,v in h.items() if v}=={'gamebalance','bulwark'}
print('PASS: independent preset with HotA skills off')
