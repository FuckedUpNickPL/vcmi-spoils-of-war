#include "../rules/academy.h"
#include "../rules/realm.h"
#include <cassert>
#include <iostream>
using namespace ke07;
int main(){
 for(auto &path:cfg::paths){
  for(int n:{2,3,4})for(int level:{14,15,16,40}){
   HeroPath h;
   std::set<std::string_view> skills(path.skills.begin(),path.skills.begin()+n);
   bool can=level>=15 && n>=3;
   assert(h.select(path.id,level,skills)==can);
   if(can)assert(!h.select(path.id,level,skills));
  }
 }
 for(int i=0;i<5;i++){
  int level=cfg::specialization_levels[i];
  assert(rank(level-1)==i && rank(level)==i+1 && rank(level+1)==i+1);
  assert(perks(level,true).discount==5*(i+1) && !perks(level,false).discount);
 }
 for(int i=0;i<6;i++) {
  int l=cfg::dragon_levels[i];
  assert(!dragonOption(l-1,true,false,i) && dragonOption(l,true,false,i));
  assert(dragonOption(20,false,true,i)==(i>0));
 }
 assert(discount({true,false,false,false},1)==0);
 assert(discount({false,true,false,false},1)==10);
 assert(discount({false,false,false,true},1)==30);
 assert(!discount({false,false,false,false},40));
 assert(!discount({true,true,true,true},40));
 RewardRoll reward;
 assert(reward.resolve(3,false,29,4,6,true));
 assert(!reward.resolve(3,false,1,1,6,true) && reward.replacement==4);
 for(int tier=1;tier<=8;tier++){
  Request r{{1,0,tier,100,10},{2,1,tier,100,11},100,1,false,true,true};
  for(int building=1;building<=3;building++){
   r.academy=building;
   assert(bool(quote(r))==(tier<=building*3));
  }
  assert(quote(r)->output==85 && quote(r)->gold==234);
  r.specialist=true;
  assert(quote(r)->output==95 && quote(r)->gold==307);
  r.authorizedVIII=false;
  assert(bool(quote(r))==(tier<8));
 }
 Request q{{1,0,7,100,10},{2,1,7,100,11},100,3,false,true,true};
 Ledger l{1,2,100,0,100,234,{3,0,0,0},1};
 Rare fee{3,0,0,0};
 assert(!commit(l,q,1,false,fee));
 assert(!commit(l,q,1,true,std::nullopt));
 assert(!commit(l,q,1,true,Rare{3,1,0,0}));
 l.space=84;
 assert(!commit(l,q,1,true,fee));
 l.space=100;
 assert(l.rare[0]==3 && l.gold==234 && l.available==100);
 assert(commit(l,q,1,true,fee));
 assert(!commit(l,q,1,true,fee) && l.rare[0]==0 && !l.gold && l.existing==85);
 q.target.tier=8;
 assert(!quote(q));
 q.target.tier=7;
 q.count=1;
 assert(!quote(q));
 q.count=INT32_MAX;q.source.ai=INT32_MAX;q.target.ai=1;
 assert(!quote(q));
 int cycles=0;
 for(int a:{1,7,193,26000,INT32_MAX})for(int b:{1,5,322,23000,INT32_MAX})
 for(int n:{1,5,1000,3000000,INT32_MAX})for(bool special:{true,false}){
  Request r{{1,0,8,a,10000},{2,1,8,b,6500},n,3,special,true,true};
  if(auto x=quote(r)){
   assert(int64_t(x->output)*b<int64_t(n)*a);
   std::swap(r.source,r.target);r.count=x->output;
   if(auto y=quote(r)){assert(y->output<n);++cycles;}
  }
 }
 assert(cycles>50);
 Realm realm;
 assert(realm.weeklyCrystals(1,4)==0 && realm.weeklyCrystals(1,100)==0);
 assert(realm.weeklyCrystals(2,109)==20 && realm.weeklyCrystals(2,100)==0);
 assert(realm.weeklyCrystals(3,5)==1 && realm.weeklyCrystals(4,99)==19);
 assert(realm.palaceBonus(1,2)==2000 && realm.palaceBonus(1,1)==0);
 assert(sharedGrowth(3,2)==5 && estate(3,40)==3750);
 Travel t;
 assert(!t.restore(1,40,1) && t.restore(1,40,0)==150 && !t.restore(1,40,0));
 assert(t.retain(1,25,100)==50 && !t.retain(1,25,100));
 StackTurn stack;
 HeroTurn hero;
 for(int round=1;round<=100;round++){
  assert(stack.act(round,false,false) && stack.act(round,true,false));
  assert(!stack.act(round,true,true) && !stack.act(round,true,false));
  assert(stack.cleanse(round) && !stack.cleanse(round));
  assert(hero.cast(round,false,false) && !hero.cast(round,false,false));
  assert(hero.cast(round,true,false) && !hero.cast(round,true,true) && !hero.cast(round,true,false));
 }
 assert(!stack.act(99,false,false));
 assert(engineeringTier(2,3)==3 && ballista(15,5,3)==800);
 assert(manaDiscount(75,false)==50 && manaDiscount(0,true)==100);
 assert(water(40,10000,7)==7 && hydra(10000,9900,false)==100);
 assert(hydra(10000,900,true)==1500 && !hydra(10000,0,true));
 Burn burn;
 burn.apply(15,1000,false);assert(burn.tick(false)==100);
 burn.apply(40,2000,false);assert(burn.turns==3 && burn.tick(false)==400 && !burn.tick(true));
 auto pool=tent(40,20,10000,5);
 assert(pool.remaining==3600 && tent(40,20,10000,6).remaining==3100);
 int sum=0;
 for(int n=0;n<7;n++)sum+=int(pool.heal(1000,true));
 assert(sum==3600);
 std::cout<<"PASS: progression, rewards, "<<cycles<<" cycles, transaction, realm, travel, combat\n";
}
