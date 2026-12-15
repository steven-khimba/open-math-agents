#!/usr/bin/env bash
# Run from the proof package, with a built Formal Conjectures checkout.
set -euo pipefail
proof=$(cd "$(dirname "$0")" && pwd)
cd "${1:?pass the path to the Formal Conjectures checkout}"
test "$(git rev-parse HEAD)" = 9097e2f90e66d2f6244209cb1c07f7120d17ec53
git diff --exit-code HEAD -- FormalConjectures/ErdosProblems/939.lean
out=$(mktemp -d)
lake env bash -c 'set -eu; cd "$1"; export LEAN_PATH="$2:$LEAN_PATH"
lean -j2 -o "$2/Target939.olean" Target939.lean
lean -j2 CompareNegative.lean' -- "$proof" "$out"
