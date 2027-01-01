#pragma once
#include "../generated/balance.h"
#include <algorithm>
#include <cstdint>
#include <limits>
#include <optional>
namespace ke07 {
struct Unit {int id,faction,tier,ai,gold;};
struct Offer {int output; int64_t gold;};
struct Request {
 Unit source,target;
 int count,academy;
 bool specialist,authorizedVIII,legalPath;
};
inline std::optional<Offer> quote(const Request &r) {
 const auto &a=r.source;
 const auto &b=r.target;
 const int required=a.tier<=3?1:a.tier<=6?2:3;
 if(a.id<0 || b.id<0 || a.id==b.id || a.faction==b.faction || a.tier!=b.tier ||
    a.tier<1 || a.tier>8 || r.academy<required || r.academy>3 ||
    (a.tier==8&&!r.authorizedVIII) || !r.legalPath || r.count<=0 ||
    a.ai<=0 || b.ai<=0 || a.gold<0 || b.gold<0)return {};
 const int eff=r.specialist?cfg::academy_specialistPct:cfg::academy_efficiencyPct;
 // Wide intermediate also covers INT_MAX stacks on Clang x86_64.
 using Wide=__int128;
 const Wide n=Wide(r.count)*a.ai*eff/(Wide(100)*b.ai);
 if(n<1 || n>std::numeric_limits<int>::max())return {};
 const Wide out=n*b.gold;
 const Wide cost=(out*cfg::academy_feePct+99)/100+std::max<Wide>(0,out-Wide(r.count)*a.gold);
 if(cost>std::numeric_limits<int64_t>::max())return {};
 return Offer{int(n),int64_t(cost)};
}
// Transaction model for the server adapter. Costs other than gold are supplied
// by an approved policy. An unresolved cost cannot be confirmed.
using Rare=std::array<int,4>;
struct Ledger {
 int source,target,available,existing,space;
 int64_t gold;
 Rare rare;
 int64_t revision;
};
inline bool commit(Ledger &state,const Request &current,int64_t expectedRevision,
                   bool confirmed,std::optional<Rare> rareCost) {
 auto offer=quote(current);
 if(!confirmed || !offer || !rareCost || state.revision!=expectedRevision ||
    state.revision==INT64_MAX || current.source.id!=state.source || current.target.id!=state.target ||
    state.available<current.count || state.gold<offer->gold || state.existing<0 ||
    state.space<offer->output || state.existing>INT32_MAX-offer->output)return false;
 auto next=state;
 for(size_t i=0;i<next.rare.size();++i) {
  int needed=(*rareCost)[i];
  if(needed<0 || needed>next.rare[i])return false;
  next.rare[i]-=needed;
 }
 next.available-=current.count;
 next.existing+=offer->output;
 next.space-=offer->output;
 next.gold-=offer->gold;
 ++next.revision;
 state=next;
 return true;
}
}
