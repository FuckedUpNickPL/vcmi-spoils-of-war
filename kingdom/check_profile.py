"""Offline comparison of requested preset, not runtime activation."""
import json,sys,zipfile
from pathlib import Path
profile=json.loads(Path(__file__).with_name('profile.json').read_text())
def compare(path):
    report=[]
    installed={}
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            parts=name.lower().split('/')
            if len(parts)<3 or len(parts)%2==0 or parts[-1]!='mod.json' or any(x!='mods' for x in parts[2:-1:2]): continue
            key='.'.join(parts[1:-1:2])
            if key in installed: report.append(('duplicate',key))
            try: installed[key]=json.loads(z.read(name).decode('utf-8-sig')).get('version')
            except ValueError: installed[key]=None
        cfg=json.loads(z.read('modSettings.json').decode('utf-8-sig')) if 'modSettings.json' in z.namelist() else {}
    preset=cfg.get('presets',{}).get(cfg.get('activePreset'))
    def state(key):
        if not preset: return None
        root,_,sub=key.partition('.')
        if root not in preset.get('mods',[]): return False
        return preset.get('settings',{}).get(root,{}).get(sub) if sub else True
    for key in [*profile['versions'],*profile['required']]:
        if key not in installed:
            report.append(('not found in scan',key))
            continue
        if key in profile['versions'] and installed[key]!=profile['versions'][key]:
            report.append(('verify version',key,installed[key],profile['versions'][key]))
        if state(key)!=True: report.append(('disabled' if state(key)==False else 'unknown',key))
    for key in profile['exclude']:
        if state(key): report.append(('conflict',key))
        elif key in installed and state(key) is None: report.append(('check conflict',key))
    return report
if __name__=='__main__':
    print(json.dumps(compare(sys.argv[1]),ensure_ascii=False,indent=2))
