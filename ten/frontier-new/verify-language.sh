#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -f "$work/words"; rmdir "$work"' EXIT
c++ -O3 -std=c++17 language71.cpp -o "$work/words"
"$work/words" | tee language71.log
python3 -B language3_71.py | tee language3_71.log
