// Compile against the patched 1.7.3 tree. No mutable game state in this bridge.
#include "StdInc.h"
#include "mapObjects/CGHeroInstance.h"
#include "CCreatureHandler.h"
#include "CSkillHandler.h"
#include "../rules/progression.h"
#include "../rules/academy.h"

VCMI_LIB_NAMESPACE_BEGIN
namespace kingdomEvolution {
std::vector<std::string_view> eligible(const CGHeroInstance & hero, const ke07::HeroPath & existing)
{
 std::vector<std::string_view> result;
 if(!existing.acquired.empty() || !ke07::rank(hero.level))return result;
 std::set<std::string_view> experts;
 for(const auto & path:ke07::cfg::paths)
  for(auto skill:path.skills){
   auto index=SecondarySkill::decode("core:"+std::string(skill));
   if(index>=0 && hero.getSecSkillLevel(SecondarySkill(index))==3)
    experts.insert(skill);
  }
 for(const auto & path:ke07::cfg::paths){
  auto preview=existing;
  if(preview.select(path.id,hero.level,experts))result.push_back(path.id);
 }
 return result;
}
ke07::Unit readUnit(const CCreature & creature)
{
 return {creature.getId().getNum(),creature.getFactionID().getNum(),creature.getLevel(),
         creature.getAIValue(),creature.getFullRecruitCost()[EGameResID::GOLD]};
}
}
VCMI_LIB_NAMESPACE_END
