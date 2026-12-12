#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lean --version | grep 'version 4.34.1,'
python3 verify_sources.py
python3 compare.py
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-3}"
pin=d13f23b723b8a846827a245b89c10fc7d3f11612
mkdir -p .build .lake
if [ ! -e .build/mathlib/.git ]; then
  git init -q .build/mathlib
  git -C .build/mathlib remote add origin https://github.com/leanprover-community/mathlib4.git
fi
if ! git -C .build/mathlib rev-parse --verify HEAD >/dev/null 2>&1; then
  git -C .build/mathlib fetch --depth 1 origin "$pin"
  git -C .build/mathlib checkout --detach FETCH_HEAD
fi
test "$(git -C .build/mathlib rev-parse HEAD)" = "$pin"
git -C .build/mathlib diff --exit-code HEAD -- '*.lean' lake-manifest.json lean-toolchain
echo "Mathlib $pin"
if [ ! -e .lake/packages ] && [ ! -L .lake/packages ]; then
  ln -s ../.build/mathlib/.lake/packages .lake/packages
fi
if [ "${1:-}" != --cached ]; then
  export MATHLIB_CACHE_DIR="$PWD/.build/cache"
  (cd .build/mathlib && lake build Cache.Main &&
    lake env lean --run Cache/Main.lean get $(cat ../../mathlib-modules.txt))
fi
lake build WeakHall
lake env lean Audit.lean | tee .build/axioms.log
python3 - <<'PY'
from pathlib import Path
import re
names = {'OAI.NumberTheory.ABC.abc.variants.lt_constant_mul',
         'Hall.weak_hall_conjecture', 'Hall.eventual_gap'}
report = Path('.build/axioms.log').read_text()
audits = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", report)
if len(audits) != len(names) or {n for n, _ in audits} != names:
    raise SystemExit('Missing or unexpected declaration in the audit')
for name, axioms in audits:
    if set(axioms.split(', ')) != {'propext', 'Classical.choice', 'Quot.sound'}:
        raise SystemExit('Unexpected axioms for ' + name)
print('All three declarations passed the axiom audit.')
PY
