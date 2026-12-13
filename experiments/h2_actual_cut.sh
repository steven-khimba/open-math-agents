#!/bin/bash
set -euo pipefail
src="$(cd "$(dirname "$0")" && pwd)"
root="$(cd "$src/../.." && pwd)"
export PATH="$root/lean-toolchain/bin:$PATH"
export LEAN_NUM_THREADS=2
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
cd "$root/open-math-agents/.oma/formal-conjectures"
export LEAN_PATH="$tmp:$(lake env printenv LEAN_PATH)"
lean --version
lean -R "$src" -o "$tmp/H2IntegerCut.olean" "$src/H2IntegerCut.lean"
lean -R "$src" "$src/H2ActualCut.lean"
