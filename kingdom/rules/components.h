#pragma once
#include <string_view>
namespace ke07 {
struct ComponentRule {
 std::string_view id, faction, line, effect;
 int amount;
};
#include "../generated/components.inc"
// Caller supplies worn, unconsumed components and the unit's base family.
// A unit can match multiple categories (e.g. undead and dragon).
template<class Worn, class Matches>
int componentBonus(std::string_view faction, std::string_view effect, Worn worn, Matches matches){
 for(const auto & r: componentRules)
  if(r.faction==faction && r.effect==effect && worn(r.id) &&
     (r.line=="all" || matches(r.line))) return r.amount;
 return 0;
}
}
