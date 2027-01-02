"""Export an independent VCMI 1.7.3 launcher preset from modSettings.json."""
import json,sys,copy
from check_profile import profile

def export(cfg):
    name=profile['name']
    if name in cfg['presets']:
        raise ValueError('Preset already exists')
    p=copy.deepcopy(cfg['presets'][cfg['activePreset']])
    p['name']=name
    if 'hota' not in p['mods']:
        raise ValueError('Expected an active HotA preset')
    p['settings']={k:v for k,v in p['settings'].items() if k in p['mods']}
    h=p['settings'].setdefault('hota',{})
    root='gamebalance.skills'
    for k in [root,*h]:
        if k==root or k.startswith(root+'.'):
            h[k]=False
    return p

if __name__=='__main__':
    print(json.dumps(export(json.load(sys.stdin)),indent=2,ensure_ascii=False))
