#!/bin/sh
set -eu
dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$dir/../open-math-agents/.oma/formal-conjectures"
export PATH="$HOME/.elan/bin:$PATH"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
lake env sh -ec 'cd "$1"
lean -j2 -o "$2/LiftAscent.olean" LiftAscent.lean
LEAN_PATH="$2:$LEAN_PATH" lean -j2 Replacement.lean' _ "$dir" "$tmp"
