#!/bin/bash
# Run only on a fresh checkout next to enhanced/ and original-source/.
set -euo pipefail
cd "$(dirname "$0")/../.."
src=engine-test
test "$(git -C "$src" rev-parse HEAD)" = d9c2c7e95cc6ca2aeabd7dd002a84f9edbcdf67e
bash enhanced/check.sh "$src"
bash kingdom/apply.sh "$src"
bash kingdom/tests/run.sh "$PWD/$src"
cd "$src"
for unit in lib/entities/artifact/ArtifactUtils.cpp lib/gameState/GameStatePackVisitor.cpp server/CGameHandler.cpp client/ArtifactsUIController.cpp lib/mapObjects/CRewardableObject.cpp; do
  echo "Checking $unit"
  "${CXX:-c++}" -std=c++20 -I. -Ilib -Iinclude -I"${unit%%/*}" -fsyntax-only "$unit"
done
