#include "SpoilsOfWar.h"
#include "utopia_rules.h"
#include <cassert>
#include <iostream>
using namespace spoilsOfWar;
int main(){
 assert(battleBasisPoints(1,0,1,0)==0);
 assert(battleBasisPoints(5,0,5,0)==400);
 assert(battleBasisPoints(1,5000,1,5000)==600);
 assert(battleBasisPoints(5,5000,5,5000)==1000);
 for(int i=1;i<100;++i)
  for(int n=0;n<100000;n+=501){
   int rate=battleBasisPoints(i,n,50,50000);
   assert(rate>=0 && rate<=1000);
   assert(rate<=battleBasisPoints(i+1,n+1,50,50000));
  }
 assert(quote(2000000,0,INT64_MAX,1500,false,true).amount==50000);
 assert(quote(10000,0,INT64_MAX,840,false,true).amount==840);
 assert(quote(10000,0,INT64_MAX,840,false,false).amount==0);
 assert(quote(1125476,0,INT64_MAX,0,true,true).amount==250000);
 assert(quote(442612,0,INT64_MAX,0,true,true).amount==110653);
 assert(quote(INT64_MAX,0,INT64_MAX,0,true,false).amount==100);
 assert(quote(399,0,1000,0,true,false).amount==99);
 assert(quote(0,0,1000,0,true,true).amount==0);
 assert(quote(700,999,1000,0,true,false).amount==1);
 assert(quote(700,999,1000,0,true,false).limited);
 assert(!quote(1000,0,1000,1000,false,true).limited);
 assert(percent(840)=="8.40%");
 using namespace enhanced;
 assert(admitted("wake-of-gods.level8units:diamondDragon"));
 assert(!admitted("unknown:bloodDragon"));
 assert(allocate(500,{0,20}).empty() && allocate(10,{500}).empty());
 for(int tier=0;tier<4;++tier){
  Power target=119082LL<<tier;
  for(auto pool:std::vector<std::vector<int>>{{19580,26433,39338,78845},{15000,26000,25500},{4872,78845,26000,8613},{26000}}){
   auto counts=allocate(target,pool);
   auto value=strength(pool,counts);
   assert(counts.size()==pool.size() && value>=target*8/10 && value<=target*11/10);
   assert(allocate(target,pool)==counts);
  }
 }
 std::cout<<"PASS Epic Balance and AI budgets\n";
}
