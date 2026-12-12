#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
if [ -x .build/toolchain/bin/lean ]; then export PATH="$PWD/.build/toolchain/bin:$PATH"; fi
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-3}"
lean --version | grep 'version 4.34.1,'
python3 verify_sources.py
lake build Result137
lake env lean Result137.lean | tee .build/audit.log
for theorem in multiple_powerful_factors inclusive finite_powerful_blocks; do
  grep -Fx "'Erdos137.erdos_137.variants.$theorem' depends on axioms: [propext, Classical.choice, Quot.sound]" .build/audit.log
done
