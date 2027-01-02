#include "../rules/runic.h"
#include "../rules/town.h"
#include "StdInc.h"
#include "serializer/CMemorySerializer.h"
#include "../rules/realm.h"
decltype(logGlobal) logGlobal{};
using namespace ke07;
int main(){
 CMemorySerializer s;
 ForgeAttacker attacker,loaded; ForgeTarget victim,after;
 assert(attacker.afterDamage(victim,3,true,ForgeHit::ActivePrimaryMelee,20));
 s.oser & attacker & victim; s.iser & loaded & after;
 assert(after.penalty(3,0)==2 && after.penalty(4,0)==0 && !loaded.afterDamage(after,3,true,ForgeHit::ActivePrimaryMelee,20));
 TownStages town,restored;
 assert(town.built(Branch::Academy,"academy1"));
 s.oser & town; s.iser & restored;
 assert(restored.levels==town.levels);
 HeroPath path{"dragons"},out;
 Realm realm,copy;
 Travel travel,trip;
 StackTurn stack,turn;
 HeroTurn spells,round;
 RewardRoll drop,reward;
 Burn burn,fire;
 realm.weeklyCrystals(2,100);
 realm.palaceBonus(12,1);
 travel.restore(12,40,0);
 travel.retain(12,40,100);
 stack.act(7,false,false);stack.act(7,true,false);stack.cleanse(7);
 spells.cast(7,false,false);spells.cast(7,true,false);
 drop.resolve(3,false,1,3,6,true);
 burn.apply(40,100,false);
 s.oser & path & realm & travel & stack & spells & drop & burn;
 s.iser & out & copy & trip & turn & round & reward & fire;
 assert(out.acquired=="dragons" && !copy.weeklyCrystals(2,100) && !copy.palaceBonus(12,2));
 assert(!trip.restore(12,40,0) && !trip.retain(12,40,100));
 assert(!turn.act(7,true,false) && !turn.cleanse(7) && !round.cast(7,true,false));
 assert(!reward.resolve(3,false,0,0,6,true) && reward.replacement==3);
 assert(fire.turns==3 && fire.tick(false)==20);
 std::cout<<"PASS: VCMI memory roundtrip of isolated Kingdom state\n";
}
