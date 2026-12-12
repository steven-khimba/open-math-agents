#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
if [ -x "$PWD/.build/toolchain/bin/lean" ]; then export PATH="$PWD/.build/toolchain/bin:$PATH"; fi
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-4}"
lake build AllFive > .build/compile.log 2>&1 || { tail -60 .build/compile.log; exit 1; }
lake env lean AllFive.lean | tee axioms.log
test "$(grep -c 'depends on axioms' axioms.log)" -eq 6
! grep -q 'sorryAx' axioms.log
