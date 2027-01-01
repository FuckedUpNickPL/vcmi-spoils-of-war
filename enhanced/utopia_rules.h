#pragma once
#include <array>
#include <cstddef>
namespace enhanced {
struct UtopiaTier { std::array<int,4> dragons; int gold, rare, artifacts, relics; };
inline constexpr std::array<UtopiaTier,4> tiers{{
 {{8,6,4,2},40000,10,4,0},
 {{16,12,8,4},65000,20,4,1},
 {{32,24,16,8},110000,35,5,2},
 {{64,48,32,16},180000,60,6,3}
}};
constexpr int total(const UtopiaTier &t) { int n=0; for(auto v:t.dragons) n+=v; return n; }
static_assert(total(tiers[0])==20 && total(tiers[3])==160);
constexpr int transferable(int available,int balance,int cap) {
 return available<=0 || balance>=cap ? 0 : (available<cap-balance?available:cap-balance);
}
}

namespace enhanced {
constexpr int chooseTier(unsigned long long strength, unsigned long long base) {
 int tier = 0;
 while(base && tier < 3 && strength / base >= (4ULL << tier))
  ++tier;
 return tier;
}
struct Capture {
 int tier = -1;
 int owner = -1;
 int kind = -1;
 int seed = 0;
 bool lock(int choice) {
  if(tier != -1 || choice < 0 || choice >= 4 || owner >= 0) return false;
  tier = choice;
  return true;
 }
 bool claim(int color) {
  if(owner >= 0 || tier < 0 || color < 0 || color >= 8) return false;
  owner = color;
  return true;
 }
 template<class Handler> void saveFields(Handler &h) {
  if(h.hasFeature(Handler::Version::ENHANCED_04)) {
   h & tier;
   h & owner;
  } else if(!h.saving) *this = {};
  if(h.hasFeature(Handler::Version::ENHANCED_06)) {
   h & kind;
   h & seed;
  } else if(!h.saving) {
   kind = tier>=0 ? 0 : -1;
   seed = 0;
  }
 }
};
}
#include <vector>
#include <string>
#include <algorithm>
#include <cstdint>

namespace enhanced {
// Explicit registry. Only active, non-special creatures enter the candidate set.
inline bool admitted(const std::string &key) {
 return key=="wake-of-gods.level8units:bloodDragon" ||
        key=="wake-of-gods.level8units:diamondDragon" ||
        key=="wake-of-gods.level8units:darknessDragon";
}
using Power = std::int64_t;
inline Power strength(const std::vector<int>& costs, const std::vector<int>& counts) {
 Power sum=0;
 for(size_t i=0;i<costs.size();++i) sum+=Power(costs[i])*counts.at(i);
 return sum;
}
// Spread the budget, then spend the remainder on the nearest affordable stack.
inline std::vector<int> allocate(Power budget, const std::vector<int>& costs) {
 if(budget<=0 || costs.empty() || costs.size()>7) return {};
 std::vector<int> n(costs.size());
 Power left=budget;
 for(size_t i=0;i<n.size();++i) {
  if(costs[i]<=0) return {};
  if(costs[i]<=left) { n[i]=1; left-=costs[i]; }
 }
 for(size_t i=0;i<n.size();++i) {
  auto extra=std::min<Power>(9999-n[i],left/Power(n.size()-i)/costs[i]);
  n[i]+=int(extra);
  left-=extra*costs[i];
 }
 while(left>0) {
  size_t best=n.size();
  Power error=left;
  for(size_t i=0;i<n.size();++i) {
   Power diff=left>costs[i]?left-costs[i]:costs[i]-left;
   if(n[i]<9999 && diff<error && costs[i]-left<=budget/10) {
    best=i;
    error=diff;
   }
  }
  if(best==n.size()) break;
  ++n[best];
  left-=costs[best];
 }
 if(left>budget/5) return {};
 return n;
}
}
