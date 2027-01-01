#pragma once
#include <array>
#include <string_view>
namespace ke07::cfg {
inline constexpr std::array<int,5> specialization_levels{15,20,25,30,40};
inline constexpr std::array<int,5> specialization_discountPct{5,10,15,20,25};
inline constexpr int specialization_requiredExpertSkills=3;
inline constexpr int discounts_wand=0;
inline constexpr int discounts_dwelling=10;
inline constexpr int discounts_set=30;
inline constexpr int discounts_cap=40;
inline constexpr int discounts_dragonHeart=20;
inline constexpr int academy_efficiencyPct=85;
inline constexpr int academy_specialistPct=95;
inline constexpr int academy_feePct=25;
inline constexpr int palaceDailyExtra=2000;
inline constexpr std::array<int,6> dragon_levels{15,20,25,30,35,40};
inline constexpr int dragon_crystalPerFiveWeekly=1;
inline constexpr int dragon_crystalPlayerCap=20;
inline constexpr int dragon_phoenixRebirthPct=60;
inline constexpr int dragon_phoenixSetRebirthPct=75;
inline constexpr std::array<int,3> skills_expertThresholds{15,25,40};
inline constexpr std::array<int,4> skills_luck_levels{1,15,25,40};
inline constexpr std::array<int,4> skills_luck_chance{15,20,25,30};
inline constexpr std::array<int,4> skills_sorcery_levels{1,15,25,40};
inline constexpr std::array<int,4> skills_sorcery_extraCastChance{5,10,15,20};
inline constexpr std::array<int,3> skills_sorcery_damagePct{10,20,30};
inline constexpr std::array<int,6> skills_leadership_levels{15,25,40,50,60,70};
inline constexpr std::array<int,6> skills_leadership_foreignFactions{1,2,3,4,5,6};
inline constexpr std::array<int,3> skills_leadership_fearIgnore{25,50,75};
inline constexpr std::array<int,3> skills_leadership_negativeMoraleIgnore{0,0,75};
inline constexpr std::array<int,3> skills_water_heal{2,3,5};
inline constexpr std::array<int,3> skills_water_cleanse{0,15,25};
inline constexpr std::array<int,3> skills_water_firstHitReduction{5,10,15};
inline constexpr std::array<int,3> skills_fire_burnPct{10,15,20};
inline constexpr std::array<int,3> skills_fire_rounds{2,2,3};
inline constexpr std::array<int,3> skills_earthResurrection{5,10,15};
inline constexpr std::array<int,3> skills_mysticismDaily{10,20,30};
inline constexpr std::array<int,3> skills_mysticismBattle{2,3,5};
inline constexpr std::array<int,3> skills_intelligenceFreeCast{5,10,15};
inline constexpr std::array<int,3> skills_wisdomDiscount{5,10,15};
inline constexpr std::array<int,3> skills_offenseIgnoreDefense{5,10,15};
inline constexpr std::array<int,3> skills_armorerLuckBonusReduction{10,20,30};
inline constexpr std::array<int,3> skills_archeryRangePenaltyReduction{25,50,75};
inline constexpr std::array<int,3> skills_resistanceCleanse{15,25,35};
inline constexpr std::array<int,3> skills_engineering_shots{2,3,4};
inline constexpr std::array<int,3> skills_engineering_damageBonus{25,50,100};
inline constexpr std::array<int,3> skills_engineering_ballistaHP{250,500,1000};
inline constexpr std::array<int,3> skills_engineering_ignoreDefense{25,50,75};
inline constexpr std::array<int,3> skills_learningXP{20,40,60};
inline constexpr std::array<int,3> skills_learningStatInterval{10,7,5};
inline constexpr std::array<int,3> skills_scholarWeeklyXP{5000,15000,30000};
inline constexpr std::array<int,3> skills_scoutingMovement{5,10,15};
inline constexpr std::array<int,3> skills_pathfindingReduction{5,10,15};
inline constexpr std::array<int,3> skills_logisticsReserve{50,100,150};
inline constexpr std::array<int,3> skills_navigationRetain{25,50,75};
inline constexpr std::array<int,3> skills_diplomacyDiscount{5,10,15};
inline constexpr int caps_actionsPerStackRound=2;
inline constexpr int caps_heroSpellsPerRound=2;
inline constexpr int caps_manaDiscountPct=50;
inline constexpr int caps_cleansePerStackRound=1;
inline constexpr int caps_battleManaRegenRounds=10;
inline constexpr int caps_tentPercentActions=5;
inline constexpr int caps_fullEconomists=3;
struct Path { std::string_view id; std::array<std::string_view,4> skills; };
inline constexpr std::array<Path,10> paths{{
 {"marksman",{"archery","offence","logistics","leadership"}},
 {"archmage",{"wisdom","intelligence","sorcery","airMagic"}},
 {"dragons",{"offence","armorer","resistance","fireMagic"}},
 {"sky",{"leadership","offence","armorer","wisdom"}},
 {"storms",{"archery","intelligence","airMagic","wisdom"}},
 {"hell",{"offence","fireMagic","sorcery","armorer"}},
 {"dead",{"necromancy","earthMagic","intelligence","wisdom"}},
 {"beasts",{"offence","armorer","logistics","resistance"}},
 {"marsh",{"armorer","offence","resistance","earthMagic"}},
 {"elements",{"fireMagic","airMagic","earthMagic","wisdom"}},
}};
}
