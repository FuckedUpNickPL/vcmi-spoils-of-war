#pragma once
#include "academy.h"
namespace ke07 {
enum class Branch { Palace,Trade,Barracks,Academy,Legend,Citadel };
struct TownStages {
 std::array<int,6> levels{};
 static constexpr std::array<int,7> offsets{0,1,2,3,6,9,10};
 int level(Branch b) const {return levels.at(size_t(b));}
 const cfg::Stage *stage(Branch b,int delta=0) const {
  auto i=size_t(b);
  auto n=level(b);
  int limit=offsets[i+1]-offsets[i];
  if(n<0||n>limit||(delta!=0&&delta!=1)||n+delta==0||n+delta>limit)return nullptr;
  return &cfg::stages[offsets[i]+n+delta-1];
 }
 // Only after a validated building event. Never infer Academy from guild.
 bool built(Branch b,std::string_view id){
  auto next=stage(b,1);
  if(!next||next->id!=id)return false;
  ++levels[size_t(b)];
  return true;
 }
 template<class H>void serialize(H&h){for(auto &n:levels)h & n;}
};
enum class Entry { Hidden, Requirements, Transform };
struct GuildEntry {
 Entry action;
 int tierLimit;
 const cfg::Stage *current,*next;
};
inline GuildEntry guildEntry(const TownStages &town,int guildLevel){
 constexpr auto b=Branch::Academy;
 int n=town.level(b);
 if(guildLevel<1||n<0||n>3)return {Entry::Hidden,0,nullptr,nullptr};
 return {n?Entry::Transform:Entry::Requirements,std::array{0,3,6,8}[n],town.stage(b),town.stage(b,1)};
}
struct Preview {
 Offer offer;
 int64_t before,after;
 int percent;
};
inline std::optional<Preview> preview(const Request &r){
 auto offer=quote(r);
 if(!offer)return {};
 return Preview{*offer,int64_t(r.source.ai)*r.count,int64_t(r.target.ai)*offer->output,
   r.specialist?cfg::academy_specialistPct:cfg::academy_efficiencyPct};
}
}
