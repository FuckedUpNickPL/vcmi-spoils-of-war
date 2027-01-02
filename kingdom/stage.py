"""Combine generated metadata with locally held graphics for offline validation."""
import shutil,sys,subprocess
from pathlib import Path
src,target=map(lambda x:Path(x).resolve(),sys.argv[1:])
root=Path(__file__).parent.resolve()
if target.exists():raise SystemExit('Choose a new directory')
subprocess.run([sys.executable,'tests/artifacts.py',str(src)],cwd=root,check=True)
mod='kingdom-evolution'
shutil.copytree(root/'generated'/mod,target/mod)
for name in ['Data','Sprites']:
    folder=Path(mod)/'Content'/name
    shutil.copytree(src/folder,target/folder)
subprocess.run([sys.executable,'assets.py',str(target)],cwd=root,check=True)
