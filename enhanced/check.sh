#!/bin/bash
set -eu
cd "$1"
git apply ../original-source/spoils-of-war-1.7.3.patch
git apply ../enhanced/v04.patch
git apply ../enhanced/v06.patch
cp ../enhanced/utopia_rules.h lib/mapObjects/
${CXX:-c++} -std=c++17 -Iserver/battles ../enhanced/test_epic.cpp -o /tmp/test_spoils
/tmp/test_spoils
${CXX:-c++} -std=c++17 -Wall -Wextra -Werror ../enhanced/test_rules.cpp -o /tmp/test_rules
/tmp/test_rules
