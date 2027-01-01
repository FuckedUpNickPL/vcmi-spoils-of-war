#pragma once
#include "combat.h"
namespace ke07 {
struct Period {
 int last=0;
 bool claim(int period){
  if(period<=last)return false;
  last=period;
  return true;
 }
 template<class H>void serialize(H&h){h & last;}
};
// Run once per player at the weekly boundary, after collecting each army once.
struct Realm {
 Period crystals,palace;
 int weeklyCrystals(int week,int64_t ownedAtBoundary){
  if(ownedAtBoundary<0 || !crystals.claim(week))return 0;
  return int(std::min<int64_t>(cfg::dragon_crystalPlayerCap,ownedAtBoundary/5*cfg::dragon_crystalPerFiveWeekly));
 }
 int palaceBonus(int day,int activeCount){
  return activeCount>0 && palace.claim(day)?cfg::palaceDailyExtra:0;
 }
 template<class H> void serialize(H&h){h & crystals;h & palace;}
};
constexpr int64_t sharedGrowth(int base,int expansion){
 return int64_t(base)+std::clamp(expansion,0,2);
}
struct Travel {
 Period reserve,boarding;
 int restore(int day,int level,int movement){
  const int amount=expert(level,cfg::skills_logisticsReserve);
  return movement==0 && amount && reserve.claim(day)?amount:0;
 }
 int retain(int day,int level,int movement){
  const int pct=expert(level,cfg::skills_navigationRetain);
  return movement>0 && pct && boarding.claim(day)?int(fraction(movement,pct)):0;
 }
 template<class H> void serialize(H&h){h & reserve;h & boarding;}
};
constexpr int64_t estate(int tier,int level){
 return tier<1 || tier>3 || level<1?0:tier*(250+25LL*level);
}
}
