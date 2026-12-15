#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
root="$(cd ../../.. && pwd)"
export PATH="$root/lean-toolchain/bin:$PATH"
export LEAN_PATH="$(cd "$root/open-math-agents/.oma/formal-conjectures" && lake env printenv LEAN_PATH)"
python3 -B audit.py | tee audit.log
lean -j2 -DautoImplicit=false Growth.lean | tee growth.log
lean -j2 -DautoImplicit=false Prices.lean | tee prices.log
lean -j2 -DautoImplicit=false Dual.lean | tee dual.log
lean -j2 -DautoImplicit=false Escape.lean | tee escape.log
lean -j2 -DautoImplicit=false Heights.lean | tee heights.log
lean -j2 -DautoImplicit=false Envelope.lean | tee envelope.log
! grep -E 'sorry|admit|^axiom ' Growth.lean Prices.lean Dual.lean Escape.lean Heights.lean Envelope.lean envelope.log heights.log escape.log growth.log prices.log dual.log
