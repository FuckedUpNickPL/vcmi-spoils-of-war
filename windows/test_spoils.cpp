#include "SpoilsOfWar.h"
#include <cassert>
#include <cstdint>
#include <iostream>
using namespace spoilsOfWar;

int main()
{
    assert(battleBasisPoints(1, 0, 1, 0) == 0);
    assert(battleBasisPoints(1, 80, 1, 80) == 14);
    assert(battleBasisPoints(5, 5000, 5, 5000) == 1500);
    assert(battleBasisPoints(12, 10000, 20, 40000) == 572);
    assert(battleBasisPoints(12, 10000, 12, 10000) == 1500);
    assert(battleBasisPoints(25, 10000000, 15, 10000) == 1500);
    assert(battleBasisPoints(12, 10000, 20, 40000)
           < battleBasisPoints(12, 10000, 12, 10000));
    for (std::uint64_t lv = 1; lv < 50; ++lv)
        for (std::uint64_t army = 0; army < 100000; army += 999)
        {
            const int bp = battleBasisPoints(lv, army, 25, 50000);
            assert(bp >= 0 && bp <= 1500);
            assert(bp <= battleBasisPoints(lv + 1, army, 25, 50000));
            assert(bp <= battleBasisPoints(lv, army + 1, 25, 50000));
        }
    assert(goldTransfer(100000, 5000, 1000000000, 1500) == 15000);
    assert(goldTransfer(85000, 20000, 1000000000, FULL_TREASURY_BPS) == 85000);
    assert(goldTransfer(0, 10, 1000, 1500) == 0);
    assert(goldTransfer(1, 0, 1000, 1500) == 0);
    assert(goldTransfer(1000, 990, 1000, 1500) == 10);
    assert(goldTransfer(1000, 1000, 1000, 1500) == 0);
    assert(goldTransfer(1000000000, 0, 1000000000, 10000) == 1000000000);
    const auto loot = goldTransfer(100000, 5000, 1000000000, 1500);
    const auto final = goldTransfer(100000 - loot, 5000 + loot, 1000000000, 10000);
    assert(loot + final == 100000);
    assert((100000 - loot - final) + (5000 + loot + final) == 105000);
    std::cout << "PASS: dynamic benchmark, monotonicity, 15% cap, full remaining treasury, gold conservation, resource cap.\n";
}
