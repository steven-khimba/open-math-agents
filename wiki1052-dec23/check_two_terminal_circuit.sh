#!/bin/bash
set -eu
cd "$(dirname "$0")"
FC="$PWD/../open-math-agents/.oma/formal-conjectures"
export LEAN_PATH="$FC/.lake/build/lib/lean"
for d in "$FC"/.lake/packages/*/.lake/build/lib/lean; do export LEAN_PATH="$LEAN_PATH:$d"; done
../lean-toolchain/bin/lean -j2 TwoTerminalCircuit.lean
