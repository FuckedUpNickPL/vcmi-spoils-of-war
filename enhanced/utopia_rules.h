#pragma once
#include <array>
#include <cstddef>
namespace enhanced {
struct UtopiaTier { std::array<int,4> dragons; int gold, rare, artifacts, relics; };
inline constexpr std::array<UtopiaTier,4> tiers{{
 {{8,6,4,2},40000,10,4,0},
 {{16,12,8,4},90000,25,4,1},
 {{32,24,16,8},200000,60,5,2},
 {{64,48,32,16},450000,150,6,3}
}};
constexpr int total(const UtopiaTier &t) { int n=0; for(auto v:t.dragons) n+=v; return n; }
static_assert(total(tiers[0])==20 && total(tiers[3])==160);
constexpr int transferable(int available,int balance,int cap) {
 return available<=0 || balance>=cap ? 0 : (available<cap-balance?available:cap-balance);
}
}
