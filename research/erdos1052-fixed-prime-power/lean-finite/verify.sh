#!/usr/bin/env bash
set -euo pipefail

project=$(cd "${1:?Pass a Lean project with the pinned Mathlib dependency}" && pwd)
sources=$(cd "$(dirname "$0")" && pwd)

export ELAN_TOOLCHAIN=leanprover/lean4:v4.33.1
build=$(mktemp -d)
trap 'rm -rf "$build"' EXIT
deps=$(cd "$project" && lake env printenv LEAN_PATH)
export LEAN_PATH="$build:$deps"
cd "$sources"

while IFS= read -r module; do
  lean -o "$build/$module.olean" "$module.lean"
done < build-order.txt

lean -o "$build/Balance.olean" Balance.lean
lean -o "$build/ClassifyExtra.olean" ClassifyExtra.lean
lean -o "$build/FermatObstructions.olean" FermatObstructions.lean
lean OfficialBalance.lean
lean -o "$build/PrimeForestCompact.olean" PrimeForestCompact.lean
lean PrimeForestLimit.lean
lean BorrowedCore13.lean
