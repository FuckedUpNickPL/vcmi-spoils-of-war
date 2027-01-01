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
src=(root/bank).read_text()
guards='namespace {\n'+src[src.index('using Army ='):src.index('void CRewardableObject::launchUtopia')]
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'test.cpp'
    path.write_text(Path(__file__).with_name('callbacks.cpp.in').read_text()+guards+transfer+visit+answer+launch+finish)
    subprocess.run(['c++','-std=c++17','-I'+str(root/'server/battles'),'-I'+str(root/'lib/mapObjects'),str(path),'-o',tmp+'/test'],check=True)
    subprocess.run([tmp+'/test'],check=True)

# Compile the production chat branch with a synthetic map, including a legacy bank.
chat=(root/'server/processors/PlayerMessageProcessor.cpp').read_text()
chat=chat[chat.index('if(message == "!utopia"'):chat.index('if(!message.empty()')]
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'stats.cpp'
    path.write_text(r'''
#include <array>
#include <vector>
#include <map>
#include <string>
#include <cassert>
#include <iostream>
using namespace std;
struct PlayerColor{
 int id;
 int getNum()const{return id;}
 bool isValidPlayer()const{return id>=0 && id<8;}
 string toString()const{return id?"blue":"red";}
};
enum class Obj{DRAGON_UTOPIA,OTHER};
struct CRewardableObject{
 int owner,kind,tier;
 Obj ID=Obj::DRAGON_UTOPIA;
 bool cleared()const{return owner!=-2;}
 int capturedBy()const{return owner;}
 int guardKind()const{return kind;}
 int guardTier()const{return tier;}
};
struct InfoWindow{
 PlayerColor player;
 struct {
  string result;
  void appendTextID(string key){result+="|"+key+"=";}
  void appendRawString(string s){result+=s;}
 } text;
};
struct Handler{
 vector<pair<PlayerColor,int>> players{{{0},0},{{1},0}};
 vector<CRewardableObject> banks{{-1,-1,-1},{0,0,3},{1,3,2},{1,3,0},{-2,1,1},{0,2,1,Obj::OTHER}};
 Handler& gameState(){return *this;}
 Handler& getMap(){return *this;}
 template<typename T>vector<const T*>getObjects(){
  vector<const T*> result;
  for(auto &b:banks)result.push_back(&b);
  return result;
 }
 string output;
 void sendAndApply(InfoWindow w){assert(w.player.id==1);output=w.text.result;}
};
void run(Handler *gameHandler, PlayerColor player,string message){
'''+chat+r'''
}
int main(){
 Handler server;
 run(&server,{1},"!utopia");
 auto text=server.output;
 for(auto token:{"total=5","remaining=1","blue=2","red=1","legacy=1","kind0=1","kind1=0","kind2=0","kind3=2","×1  1","×2  0","×4  1","×8  1"})
  assert(text.find(token)!=string::npos);
 cout<<"PASS: synthetic map statistics, legacy and hidden banks\n";
}''')
    subprocess.run(['c++','-std=c++17',str(path),'-o',tmp+'/stats'],check=True)
    subprocess.run([tmp+'/stats'],check=True)

import json,re
for language in ('polish','english'):
    data=(root/f'Mods/vcmi/Content/config/{language}.json').read_text()
    entries=[json.loads('{'+line.strip().rstrip(',')+'}') for line in data.splitlines() if line.strip().startswith('"vcmi.enhanced.')]
    values={k:v for row in entries for k,v in row.items()}
    assert len(entries)==len(values)
    keys=set(re.findall(r'"(vcmi.enhanced.[a-zA-Z0-9]+)"',transfer+guards+visit+answer+finish+chat))
    keys-= {'vcmi.enhanced.kind','vcmi.enhanced.level'}
    keys.update(f'vcmi.enhanced.{key}{i}' for key in ('kind','level') for i in range(4))
    keys.update('vcmi.enhanced.'+color for color in 'red blue tan green orange purple teal pink'.split())
    assert all(values[key] for key in keys)
    assert '10%' in values['vcmi.enhanced.intro'] and '25%' in values['vcmi.enhanced.intro']
    print('PASS:',language,len(values),'localized messages')
game=(root/'server/CGameHandler.cpp').read_text()
assert game.index('spoilsLastConqueror.erase(it)')<game.index('transferWarSpoils(player, recipient')
battle=(root/'server/battles/BattleResultProcessor.cpp').read_text()
assert battle.index('spoilsRates.erase(it)')<battle.index('gameHandler->transferWarSpoils')
assert 'hero->getNameTextID(), hero->getPortraitSource().getNum()' in battle
print('PASS: static checks for snapshot and payout consumption')
