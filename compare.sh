#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 compare.py
proof_dir=$PWD
cd "${1:?Pass the absolute path of the Formal Conjectures checkout}"
test "$(git rev-parse HEAD)" = 9097e2f90e66d2f6244209cb1c07f7120d17ec53
git diff --exit-code HEAD -- FormalConjectures/Wikipedia/Hall.lean
lean --version | grep 'version 4.33.1,'
lake build FormalConjectures.Wikipedia.Hall
lake env lean "$proof_dir/Compare.lean"
