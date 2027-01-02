#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
dest="$1/lib/mapObjects/kingdom"
git -C "$1" apply "$PWD/enhanced/v07-fusion.patch" "$PWD/enhanced/v07-rewards.patch"
mkdir -p "$dest/rules" "$dest/generated"
cp kingdom/rules/rewards.h "$dest/rules/"
cp kingdom/generated/reward_ids.inc "$dest/generated/"
