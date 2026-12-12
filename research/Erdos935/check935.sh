#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
if [ -x .build/toolchain/bin/lean ]; then export PATH="$PWD/.build/toolchain/bin:$PATH"; fi
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-2}"
lean --version | grep 'version 4.34.1,'
python3 verify_sources.py
lake build AllFive
out=.lake/build/lib/lean
export LEAN_PATH="$(lake env printenv LEAN_PATH)"
for mod in Divide935 Glue935 Shift935 Pell935 Fold935 Poly935 Finish935; do
  echo "Checking $mod"
  lean -j"$LEAN_NUM_THREADS" -o "$out/$mod.olean" "$mod.lean"
done
lean -j"$LEAN_NUM_THREADS" All935.lean | tee .build/All935.out
test "$(grep -Fc '[propext, Classical.choice, Quot.sound]' .build/All935.out)" -eq 3
! grep -q 'sorryAx' .build/All935.out
