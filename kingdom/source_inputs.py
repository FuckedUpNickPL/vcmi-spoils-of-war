"""Reproduce the audited inputs in a local cache, never inside the mod."""
from pathlib import Path
import hashlib,sys,urllib.request,json
root=Path(__file__).parent
cache=Path(sys.argv[1])
cache.mkdir(parents=True,exist_ok=True)
rev='88498d50993a518b56e538b632101749708850d0'
checks=json.loads((root/'inputs.sha256.json').read_text())
for name,digest in checks.items():
    folder=('creatures/content/config/creatures' if name in ('dracolich.json','gorynych.json')
            else 'level8Units/content/config/'+('artifacts' if name=='magicWand.json' else 'creatures'))
    path=cache/name
    if path.exists():data=path.read_bytes()
    else:
        with urllib.request.urlopen(f'https://raw.githubusercontent.com/vcmi-mods/wake-of-gods/{rev}/Mods/{folder}/{name}',timeout=30) as resp:
            data=resp.read()
    if hashlib.sha256(data).hexdigest()!=digest:sys.exit('Wrong WoG revision: '+name)
    if not path.exists():path.write_bytes(data)
print('Verified',len(checks),'public configuration inputs')
