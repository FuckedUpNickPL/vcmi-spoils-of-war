#include "utopia_rules.h"
#include <cassert>
int main(){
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
