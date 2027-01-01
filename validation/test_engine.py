"""Compile the production function bodies against a small recording callback.
Run python3 validation/test_engine.py vcmi after enhanced/check.sh.
"""
from pathlib import Path
import tempfile, subprocess, sys
root = Path(sys.argv[1]).resolve()

def method(path, signature):
    src = (root/path).read_text()
    start = src.index(signature)
    return src[start:src.index('\n}', start)+2]+'\n'

transfer = method('server/CGameHandler.cpp','void CGameHandler::transferWarSpoils')
bank='lib/mapObjects/CRewardableObject.cpp'
visit = method(bank,'void CRewardableObject::onHeroVisit')
answer = method(bank,'void CRewardableObject::blockingDialogAnswered')
launch = method(bank,'void CRewardableObject::launchUtopia')
finish = method(bank,'void CRewardableObject::finishUtopia')
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'test.cpp'
    path.write_text(Path(__file__).with_name('callbacks.cpp.in').read_text()+transfer+visit+answer+launch+finish)
    subprocess.run(['c++','-std=c++17','-I'+str(root/'server/battles'),'-I'+str(root/'lib/mapObjects'),str(path),'-o',tmp+'/test'],check=True)
    subprocess.run([tmp+'/test'],check=True)
