#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PATH="$(cd ../abc-downstream/standalone/.build/toolchain/bin && pwd):$PATH"
work=$(mktemp -d)
trap 'unlink "$work/check.c" 2>/dev/null || true; unlink "$work/check" 2>/dev/null || true; rmdir "$work"' EXIT
lean -c "$work/check.c" Exact23.lean
lib="$(lean --print-prefix)"
/usr/bin/clang -I"$lib/include" -L"$lib/lib/lean" -Wl,-rpath,"$lib/lib/lean" -lleanshared -lInit_shared -O3 -o "$work/check" "$work/check.c"
"$work/check"
