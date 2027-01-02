"""Run the actual patch helper with a minimal inventory double, no engine build."""
from pathlib import Path
import tempfile,subprocess,os
root=Path(__file__).resolve().parents[2]
patch=(root/'enhanced/v07-fusion.patch').read_text()
code='\n'.join(line[1:] for line in patch.splitlines() if line.startswith('+'))
i=code.index('std::optional<ArtifactPosition> ArtifactUtils::kingdomFusionSlot')
fn=code[i:code.index('\n}',i)+2].replace('ArtifactUtils::','')
stub=r'''
#include <algorithm>
#include <cassert>
#include <vector>
#include <map>
#include <string>
#include <optional>
enum class ArtifactPosition { PRE_FIRST=-1, HEAD=0, MISC1=9, BAG=19 };
using P=ArtifactPosition;
bool isSlotEquipment(P p){return p!=P::BAG;}
namespace vstd {bool contains(const std::vector<P>&v,P p){return std::find(v.begin(),v.end(),p)!=v.end();}}
struct CArtifactSet {
 std::map<P,int> contents;
 int bearerType()const{return 0;}
 bool isPositionFree(P p)const{return !contents.count(p);}
};
struct CArtifactFittingSet:CArtifactSet{
 CArtifactFittingSet(const CArtifactSet &s):CArtifactSet(s){}
 P getArtPos(int id,bool,bool){for(auto [pos,a]:contents)if(a==id)return pos;return P::PRE_FIRST;}
 void lockSlot(P p){contents.erase(p);}
};
struct Part {int id; int getId() const{return id;}};
struct CArtifact {
 bool fused=true;
 std::string scope="kingdom-evolution";
 Part a{1},b{2},c{3};
 std::map<int,std::vector<P>> slots{{0,{P(9),P(10),P(11),P(12),P(18)}}};
 bool isFused()const{return fused;}
 std::string getModScope()const{return scope;}
 auto getConstituents()const{return std::vector<const Part*>{&a,&b,&c};}
 const auto& getPossibleSlots()const{return slots;}
};
'''
ui=code[code.index('assemblyPossibilities.erase'):].replace('ArtifactUtils::','')
tests=r'''
int main(){
 CArtifact result;
 for(int mask=0;mask<32;mask++){
  CArtifactSet s;
  s.contents={{P::HEAD,1},{P(2),2},{P(3),3}};
  auto expected=P::PRE_FIRST;
  int i=0;
  for(P slot:result.slots.at(0)){
   if(mask&(1<<i))s.contents[slot]=42;
   else if(expected==P::PRE_FIRST)expected=slot;
   ++i;
  }
  auto before=s.contents;
  assert(kingdomFusionSlot(s,P::HEAD,result)==expected);
  CArtifact native;
  native.scope="other";
  const auto hero=&s;
  const auto slot=P::HEAD;
  std::vector<const CArtifact*> assemblyPossibilities{&result,&native};
  '''+ui+r'''
  assert(assemblyPossibilities.back()==&native);
  assert(assemblyPossibilities.size()==(expected==P::PRE_FIRST ? 1u : 2u));
  assert(before==s.contents);
  assert(!kingdomFusionSlot(s,P::BAG,result));
  s.contents.erase(P(2));s.contents[P(18)]=2;
  assert(kingdomFusionSlot(s,P::HEAD,result)==P(18));
  assert(kingdomFusionSlot(s,P(18),result)==P(18));
  result.scope="other";
  assert(!kingdomFusionSlot(s,P::HEAD,result));
  result.scope="kingdom-evolution";result.fused=false;
  assert(!kingdomFusionSlot(s,P::HEAD,result));
  result.fused=true;
 }
}
'''
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'fusion'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-x','c++','-','-o',exe],input=stub+fn+tests,text=True,check=True)
    subprocess.run([exe],check=True)
print('PASS: fusion helper and client, 32 occupancy patterns')
