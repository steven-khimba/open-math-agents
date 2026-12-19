#!/bin/bash
set -eu
cd "$(dirname "$0")"
FC="${FORMAL_CONJECTURES:-../.oma/formal-conjectures}"
export LEAN_PATH="$PWD:$FC/.lake/build/lib/lean"
for d in "$FC"/.lake/packages/*/.lake/build/lib/lean; do export LEAN_PATH="$LEAN_PATH:$d"; done
lean -o "$1.olean" "$1.lean"
