#!/bin/zsh
set -euo pipefail
out=.cache_hargrave/h2-charge/ten-rebuild
python3 -B experiments/h2_3e19_deep_cover.py "$out"
cmp "$out/deep.cpp" .cache_hargrave/h2-charge/deep.cpp
shasum -a 256 "$out/deep.cpp" "$out/deep-full" .cache_hargrave/h2-charge/deep-full
python3 -B experiments/h2_3e19_supply_check.py "$out/deep-full" --caps 7 8 9 10
