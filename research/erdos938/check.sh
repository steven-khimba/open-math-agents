#!/bin/bash
set -eu
cd "$(dirname "$0")"
base="$(cd ../abc-downstream/standalone && pwd)"
export PATH="$base/.build/toolchain/bin:$PATH" LEAN_NUM_THREADS=2
export LEAN_PATH="$base/.lake/build/lib/lean:$PWD:$(cat "$base/.build/935path")"
lean -j2 "$1.lean"
