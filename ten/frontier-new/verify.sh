#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
root="$(cd ../../.. && pwd)"
export PATH="$root/lean-toolchain/bin:$PATH"
export LEAN_PATH="$(cd "$root/open-math-agents/.oma/formal-conjectures" && lake env printenv LEAN_PATH)"
python3 -B queue_order.py | tee queue.log
python3 -B replay.py | tee replay.log
python3 -B ../../research/erdos1052/erdos1052-three-terminal-abundance-spectrum.py | tee spectrum.log
lean -j2 -DautoImplicit=false Phase.lean | tee check.log
lean -j2 -DautoImplicit=false Ordering.lean | tee ordering.log
lean -j2 -DautoImplicit=false Entry.lean | tee entry.log
lean -j2 -DautoImplicit=false Spacing.lean | tee spacing.log
lean -j2 -DautoImplicit=false Transfer.lean | tee transfer.log
lean -j2 -DautoImplicit=false Language.lean | tee language-lean.log
! grep -E 'sorry|admit|^axiom ' Phase.lean Ordering.lean Entry.lean Spacing.lean Transfer.lean Language.lean language-lean.log transfer.log spacing.log check.log ordering.log entry.log
