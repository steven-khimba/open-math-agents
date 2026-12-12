#!/usr/bin/env bash
# Run in a clean checkout, or reuse a prepared Lean search path with --prepared.
set -euo pipefail
cd "$(dirname "$0")"
python3 evidence/verify_evidence.py
python3 check_examples.py
case "${1:-}" in
  --quick) exit 0 ;;
  --prepared) : "${LEAN_PATH:?Set LEAN_PATH to the pinned OAI and Mathlib build outputs}" ;;
  "")
    mkdir -p .build
    if [[ ! -d .build/Erdos393 ]]; then
      python3 -m zipfile -e evidence/releases/Erdos393-v1.0.0.zip .build
    fi
    (
      cd .build/Erdos393
      bash verify.sh
      lake build Mathlib.RingTheory.Radical.NatInt
    )
    # Resolve relative Lake search paths before returning to the paper directory.
    LEAN_PATH=$(cd .build/Erdos393 && lake env python3 -c \
      'import os; print(os.pathsep.join(map(os.path.abspath, os.environ["LEAN_PATH"].split(os.pathsep))))')
    export LEAN_PATH
    ;;
  *) echo "Usage: bash verify.sh [--quick|--prepared]" >&2; exit 2 ;;
esac
lean --version | grep 'version 4.34.1,'
mkdir -p .build
work=$(mktemp -d "$PWD/.build/audit.XXXXXX")
trap 'rm -rf "$work"' EXIT
export LEAN_PATH="$work:$LEAN_PATH"
for module in UniformGap Distance; do
  lean -j1 -o "$work/$module.olean" "$module.lean" | tee "$work/$module.log"
  diff -u "$module.log" "$work/$module.log"
done
echo "Companion Lean checks passed."
