#pragma once
#include <string_view>
namespace ke07 {
inline constexpr std::string_view groups[16][4]={
#include "../generated/reward_ids.inc"
};
constexpr int setDropChance(int tier,bool legendaryBank=false) {
 constexpr int table[]={0,5,15,30};
 return legendaryBank?20:(tier>=0 && tier<4?table[tier]:0);
}
struct Selection { int slot=-1; std::string_view key{}; };
template<class Random> Selection selectReward(int tier,bool bank,int slots,Random draw){
 const int chance=setDropChance(tier,bank);
 if(slots<=0 || !chance || draw(100)>=chance)return {};
 const int group=draw(bank?15:16);
 const auto key=groups[group][draw(group==15?4:3)];
 return {draw(slots),key};
}
}
