#pragma once
#include "../generated/balance.h"
#include <algorithm>
#include <optional>
#include <string>
#include <set>
namespace ke07 {
template<size_t N>
constexpr int reached(int level, const std::array<int,N> & thresholds) {
 int n=0;
 for(auto limit:thresholds) n+=level>=limit;
 return n;
}
constexpr int rank(int level) { return reached(level,cfg::specialization_levels); }
struct HeroPath {
 std::string acquired;
 bool select(std::string_view key,int level,const std::set<std::string_view> & expert) {
  if(!acquired.empty() || !rank(level)) return false;
  for(const auto & path:cfg::paths) if(key==path.id) {
   int matches=0;
   for(auto skill:path.skills) matches+=expert.count(skill);
   if(matches<cfg::specialization_requiredExpertSkills) return false;
   acquired=key;
   return true;
  }
  return false;
 }
 int visibleStars(int level) const {
  for(const auto &path:cfg::paths)if(path.id==acquired)return rank(level);
  return 0;
 }
 template<class H> void serialize(H & h){h & acquired;}
};
struct Perks { int discount,hp,speed,damage; };
constexpr Perks perks(int level,bool applies) {
 int r=applies?rank(level):0;
 return {r?cfg::specialization_discountPct[r-1]:0,r>=3?5:0,r>=4?1:0,r>=5?10:0};
}
// Multiple unresolved discount sources must be presented to the rules owner.
struct Access {bool wand,dwelling,specialist,regalia;};
inline std::optional<int> discount(Access a,int level) {
 int spec=perks(level,a.specialist).discount;
 if((a.dwelling && (spec || a.regalia)) || (spec && a.regalia)) return {};
 if(a.regalia)return cfg::discounts_set;
 if(spec)return spec;
 if(a.dwelling)return cfg::discounts_dwelling;
 if(a.wand)return cfg::discounts_wand;
 return {};
}
constexpr bool dragonOption(int level,bool dragonMaster,bool heart,int step) {
 if(step<0 || step>=int(cfg::dragon_levels.size())) return false;
 return (dragonMaster && level>=cfg::dragon_levels[step]) ||
        (step>0 && heart && level>=20);
}
constexpr int setDropChance(int tier,bool legendaryBank=false) {
 constexpr int table[]={0,5,15,30};
 return legendaryBank?20:(tier>=0 && tier<4?table[tier]:0);
}
struct RewardRoll {
 int replacement=-1;
 bool rolled=false;
 bool resolve(int tier,bool bank,int roll,int slot,int slots,bool legal) {
  if(rolled || roll<0 || roll>=100 || slot<0 || slot>=slots || (!bank && (tier<0 || tier>3)))return false;
  rolled=true;
  if(legal && roll<setDropChance(tier,bank))replacement=slot;
  return replacement>=0;
 }
 template<class H> void serialize(H&h){h & rolled;h & replacement;}
};
}
