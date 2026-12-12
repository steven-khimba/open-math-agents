#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
if [ -x "$PWD/.build/toolchain/bin/lean" ]; then export PATH="$PWD/.build/toolchain/bin:$PATH"; fi
lean --version | grep 'version 4.34.1,'
mkdir -p .build
if [ ! -e .build/mathlib/.git ]; then
  git init -q .build/mathlib
  git -C .build/mathlib remote add origin https://github.com/leanprover-community/mathlib4.git
  git -C .build/mathlib fetch --depth 1 origin d13f23b723b8a846827a245b89c10fc7d3f11612
  git -C .build/mathlib checkout --detach FETCH_HEAD
fi
test "$(git -C .build/mathlib rev-parse HEAD)" = d13f23b723b8a846827a245b89c10fc7d3f11612
if [ ! -d OAI ]; then
if [ ! -e .build/source/.git ]; then
  git init -q .build/source
  git -C .build/source remote add origin https://github.com/openai/math.git
  git -C .build/source fetch --depth=1 --filter=blob:none origin 0a7d702ba75db81ba09de7600adeefcd637588c1
  git -C .build/source sparse-checkout init --no-cone
  sed 's|^|/|' modules.txt | git -C .build/source sparse-checkout set --no-cone --stdin
  git -C .build/source checkout --detach FETCH_HEAD
fi
python3 prepare.py .build/source
fi
python3 verify_sources.py
export MATHLIB_CACHE_DIR="$PWD/.build/cache"
(cd .build/mathlib && lake build Cache.Main && lake env lean --run Cache/Main.lean get $(cat ../../mathlib-modules.txt))
mkdir -p .lake
if [ ! -e .lake/packages ]; then ln -s ../.build/mathlib/.lake/packages .lake/packages; fi
MATHLIB_NO_CACHE_ON_UPDATE=1 lake update
./verify.sh
