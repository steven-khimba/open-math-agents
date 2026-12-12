#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
lean --version | grep 'version 4.34.1,'
python3 verify_sources.py
mkdir -p .build
if [ ! -e .build/mathlib/.git ]; then
  git init -q .build/mathlib
  git -C .build/mathlib remote add origin https://github.com/leanprover-community/mathlib4.git
  git -C .build/mathlib fetch --depth 1 origin d13f23b723b8a846827a245b89c10fc7d3f11612
  git -C .build/mathlib checkout --detach FETCH_HEAD
fi
test "$(git -C .build/mathlib rev-parse HEAD)" = d13f23b723b8a846827a245b89c10fc7d3f11612
MATHLIB_NO_CACHE_ON_UPDATE=1 lake update
lake exe cache get
bash check935.sh
