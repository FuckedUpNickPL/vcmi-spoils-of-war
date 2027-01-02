#!/bin/bash
set -eu
cd "$(dirname "$0")/.."
temp=$(mktemp -d)
trap 'rm -f "$temp/rules" "$temp/save"; rmdir "$temp"' EXIT
if [ "$#" -eq 2 ]; then python3 source_inputs.py "$2"; fi
python3 generate.py "$@"
python3 assets.py
python3 artifacts.py
python3 tests/artifacts.py
python3 tests/fusion.py
python3 -B tests/profile_check.py
${CXX:-c++} -std=c++17 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all tests/rules.cpp -o "$temp/rules"
"$temp/rules"
if [ "$#" -gt 0 ]; then
  ${CXX:-c++} -std=c++20 -I"$1" -I"$1/lib" -I"$1/include" -fsyntax-only adapters/vcmi173.cpp
  ${CXX:-c++} -std=c++20 -I"$1" -I"$1/lib" -I"$1/include" tests/save.cpp "$1/lib/serializer/CMemorySerializer.cpp" -o "$temp/save"
  "$temp/save"
fi
