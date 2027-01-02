#pragma once
#include "../generated/balance.h"
#include <algorithm>
namespace ke07 {
struct HighlandsProfile {
 bool bulwark,town,compatibleVersion,highlandsFaction,fafnirVII,nidhoggVII;
 constexpr bool available() const {
  return bulwark && town && compatibleVersion && highlandsFaction && fafnirVII && nidhoggVII;
 }
};
enum class ForgeHit { ActivePrimaryMelee, Retaliation, BreathSecondary, Fire, Shield, Ranged };
struct ForgeTarget {
 int runeRound=-1;
 int penalty(int round,int currentDoomPenalty) const {
  return std::max(currentDoomPenalty,round>=0 && runeRound==round ? cfg::runic_defensePenalty : 0);
 }
 template<class H> void serialize(H&h){h & runeRound;}
};
struct ForgeAttacker {
 int lastRound=-1;
 // One instance per attacking stack per battle. Called only after damage resolution.
 bool afterDamage(ForgeTarget &target,int round,bool isRunicNidhogg,ForgeHit hit,int damage){
  if(!isRunicNidhogg || round<=lastRound || hit!=ForgeHit::ActivePrimaryMelee || damage<=0)return false;
  lastRound=round;
  target.runeRound=round;
  return true;
 }
 template<class H> void serialize(H&h){h & lastRound;}
};
}
