#include "utopia_rules.h"
#include <cassert>
void checkCapture();
int main(){
 checkCapture();
 using namespace enhanced;
 for(std::size_t i=0;i<tiers.size();++i){
  assert(total(tiers[i])==20*(1<<i));
  assert(tiers[i].relics<=tiers[i].artifacts);
  if(i){assert(tiers[i].gold>tiers[i-1].gold);assert(tiers[i].rare>tiers[i-1].rare);}
 }
 assert(transferable(100,0,1000)==100);
 assert(transferable(100,950,1000)==50);
 assert(transferable(100,1000,1000)==0);
 assert(transferable(0,0,1000)==0);
}

struct Archive {
 enum class Version { ENHANCED_04, ENHANCED_06 };
 bool saving, current;
 int data[4], pos;
 bool hasFeature(Version) const { return current; }
 void operator&(int &value) {
  assert(pos<4);
  if(saving) data[pos++]=value;
  else value=data[pos++];
 }
};
void checkCapture(){
 using namespace enhanced;
 const int gold[]={40000,65000,110000,180000}, rare[]={10,20,35,60}, arts[]={4,4,5,6};
 for(int i=0;i<4;i++){
  const auto &t=tiers[i];
  assert((t.dragons==std::array<int,4>{8<<i,6<<i,4<<i,2<<i}));
  assert(t.gold==gold[i] && t.rare==rare[i] && t.artifacts==arts[i] && t.relics==i);
  assert(chooseTier(2000u<<i,1000)==i);
  Capture c;
  assert(!c.claim(2) && c.lock(i) && !c.lock((i+1)%4));
  for(int owner : {-1,2}){
   if(owner>=0) assert(c.claim(owner));
   Archive a{true,true,{},0};
   c.saveFields(a);
   a.saving=false;
   a.pos=0;
   Capture copy;
   copy.saveFields(a);
   assert(copy.tier==i && copy.owner==owner && !copy.lock(0));
   if(owner>=0) assert(!copy.claim(1));
   a.current=false;
   a.pos=0;
   copy.saveFields(a);
   assert(copy.tier==-1 && copy.owner==-1 && a.pos==0);
  }
 }
}
