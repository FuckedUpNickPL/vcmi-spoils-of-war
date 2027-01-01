#pragma once
#include "progression.h"
#include <cstdint>
namespace ke07 {
constexpr int expert(int level,const std::array<int,3>&values){
 int i=reached(level,cfg::skills_expertThresholds);
 return i?values[i-1]:0;
}
struct RoundBudget {
 int round=0,used=0;
 bool consume(int current,int cap) {
  if(current<1 || current<round)return false;
  if(current>round){round=current;used=0;}
  if(used>=cap)return false;
  ++used;
  return true;
 }
 template<class H> void serialize(H &h){h & round;h & used;}
};
struct StackTurn {
 RoundBudget actions,cleanses;
 bool act(int round,bool bonus,bool triggeredByBonus) {
  if(triggeredByBonus || (bonus && (actions.round!=round || actions.used!=1)))return false;
  return actions.consume(round,cfg::caps_actionsPerStackRound);
 }
 bool cleanse(int round){return cleanses.consume(round,cfg::caps_cleansePerStackRound);}
 template<class H> void serialize(H&h){h & actions;h & cleanses;}
};
struct HeroTurn {
 RoundBudget spells;
 bool cast(int round,bool extraGranted,bool recursive) {
  if(recursive || (spells.round==round && spells.used && !extraGranted))return false;
  return spells.consume(round,cfg::caps_heroSpellsPerRound);
 }
 template<class H> void serialize(H&h){h & spells;}
};
constexpr int manaDiscount(int pct,bool freeCast){
 return freeCast?100:std::clamp(pct,0,cfg::caps_manaDiscountPct);
}
constexpr int engineeringTier(int artillery,int ballistics){return std::max(artillery,ballistics);}
constexpr int64_t ballista(int level,int attack,int tier) {
 if(tier<1 || tier>3 || attack<0 || level<1)return 0;
 return (50+20LL*level+10LL*attack)*(100+cfg::skills_engineering_damageBonus[tier-1])/100;
}
constexpr int64_t fraction(int64_t hp,int pct){
 return hp<=0?0:hp/100*pct+hp%100*pct/100;
}
constexpr int64_t water(int level,int64_t livingHP,int lastMissing) {
 return std::clamp<int64_t>(fraction(livingHP,expert(level,cfg::skills_water_heal)),0,std::max(0,lastMissing));
}
constexpr int64_t hydra(int64_t initial,int64_t current,bool set){
 return initial<=current || current<=0?0:std::min(initial-current,fraction(initial,set?15:10));
}
struct AidPool {
 int64_t remaining;
 int64_t heal(int64_t missing,bool eligible) {
  auto n=eligible?std::clamp<int64_t>(missing,0,remaining):0;
  remaining-=n;
  return n;
 }
};
constexpr AidPool tent(int level,int power,int64_t initialHP,int action) {
 if(level<25 || action<1 || power<0)return {0};
 return {500+50LL*level+30LL*power+(action<=cfg::caps_tentPercentActions?fraction(initialHP,level>=40?5:3):0)};
}
struct Burn {
 int turns=0;
 int64_t damage=0;
 void apply(int level,int64_t original,bool immune) {
  if(immune || original<=0 || level<15)return;
  turns=expert(level,cfg::skills_fire_rounds);
  damage=fraction(original,expert(level,cfg::skills_fire_burnPct));
 }
 int64_t tick(bool immune) {
  if(!turns)return 0;
  --turns;
  return immune?0:damage;
 }
 template<class H> void serialize(H&h){h & turns;h & damage;}
};
}
