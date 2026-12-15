#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
project_root=$PWD

lean_toolchain=leanprover/lean4:v4.34.1
mathlib_revision=d13f23b723b8a846827a245b89c10fc7d3f11612
openai_revision=d8a83e95f2784780115951f4e26343f0de305676
replay_root=${REPLAY_ROOT:-"$PWD/.replay"}
jobs=${REPLAY_JOBS:-3}
lean_threads=${REPLAY_LEAN_THREADS:-2}
check_only=false
only_939=false

usage() {
  echo "usage: $0 [--939-only] [--check-only] [--jobs N] [--lean-threads N]" >&2
  echo "  --939-only builds the #939 result without successor-graph extensions" >&2
  echo "  --check-only validates source lists/import closure without building" >&2
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --check-only)
      check_only=true
      shift
      ;;
    --939-only)
      only_939=true
      shift
      ;;
    --jobs)
      [ "$#" -ge 2 ] || { usage; exit 2; }
      jobs=$2
      shift 2
      ;;
    --lean-threads)
      [ "$#" -ge 2 ] || { usage; exit 2; }
      lean_threads=$2
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      usage
      exit 2
      ;;
  esac
done

case "$jobs:$lean_threads" in
  *[!0-9:]*|0:*|*:0)
    echo "job and thread counts must be positive integers" >&2
    exit 2
    ;;
esac

final_modules=(BealHeight Negative939)
if ! $only_939; then
  for optional in \
    WitnessPrimes \
    FifthData FifthVerified FifthSound FifthBound FifthPrimes \
    Successor112 Erdos1052UnitaryGlobalIdentity Multiplicity Graph112
  do
    if [ -f "$optional.lean" ]; then
      final_modules+=("$optional")
    fi
  done
fi

local_final_args=()
for module in "${final_modules[@]}"; do
  local_final_args+=(--local-final "$module")
done

if $check_only; then
  openai_source=${OPENAI_SOURCE:-"$replay_root/openai-math"}
  if [ -d "$openai_source/lean/OAI" ]; then
    openai_lean="$openai_source/lean"
  else
    openai_lean="$openai_source"
  fi
  if [ ! -d "$openai_lean/OAI" ]; then
    echo "No prepared OpenAI source tree at $openai_lean" >&2
    echo "Set OPENAI_SOURCE to the pinned checkout (or its lean directory)." >&2
    exit 2
  fi
  python3 replay_beal.py \
    --source "$openai_lean" \
    --module-list beal-modules.txt \
    --mathlib-list beal-mathlib.txt \
    --expected-revision "$openai_revision" \
    --local-root "$PWD" \
    "${local_final_args[@]}" \
    --check-only
  exit 0
fi

for command in git python3 elan; do
  command -v "$command" >/dev/null 2>&1 || {
    echo "required command is unavailable: $command" >&2
    exit 1
  }
done

case "$(uname -s)" in
  Darwin) native_cc=${CC:-clang} ;;
  Linux) native_cc=${CC:-cc} ;;
  *)
    echo "unsupported platform for native replay: $(uname -s)" >&2
    exit 1
    ;;
esac
command -v "$native_cc" >/dev/null 2>&1 || {
  echo "required C compiler is unavailable: $native_cc" >&2
  exit 1
}

elan toolchain install "$lean_toolchain"
export ELAN_TOOLCHAIN="$lean_toolchain"
lean --version | grep -F "version 4.34.1," >/dev/null

mkdir -p "$replay_root"
replay_root=$(cd "$replay_root" && pwd)
mathlib="$replay_root/mathlib4"
openai_source="$replay_root/openai-math"
cache="$replay_root/mathlib-cache"

initialise_repository() {
  repository=$1
  remote=$2
  if [ -e "$repository" ] && [ ! -d "$repository/.git" ]; then
    echo "refusing non-Git path reserved for replay: $repository" >&2
    exit 1
  fi
  if [ ! -d "$repository/.git" ]; then
    mkdir -p "$repository"
    git -C "$repository" init -q
    git -C "$repository" remote add origin "$remote"
  fi
  actual_remote=$(git -C "$repository" remote get-url origin)
  if [ "$actual_remote" != "$remote" ]; then
    echo "unexpected origin for $repository: $actual_remote" >&2
    exit 1
  fi
  if [ -n "$(git -C "$repository" status --porcelain --untracked-files=no)" ]; then
    echo "refusing modified tracked files in $repository" >&2
    exit 1
  fi
}

initialise_repository "$mathlib" https://github.com/leanprover-community/mathlib4.git
if [ "$(git -C "$mathlib" rev-parse HEAD 2>/dev/null || true)" != "$mathlib_revision" ]; then
  git -C "$mathlib" fetch --depth 1 origin "$mathlib_revision"
  git -C "$mathlib" checkout --detach FETCH_HEAD
fi
test "$(git -C "$mathlib" rev-parse HEAD)" = "$mathlib_revision"
git -C "$mathlib" diff --exit-code HEAD -- '*.lean' lakefile.lean lake-manifest.json lean-toolchain

export MATHLIB_CACHE_DIR="$cache"
(
  cd "$mathlib"
  lake build Cache.Main
  cache_modules=(
    Mathlib.Tactic
    Mathlib.Algebra.GCDMonoid.Finset
    Mathlib.Data.Nat.Factorization.Basic
    Mathlib.Data.Nat.ModEq
    Mathlib.Data.Nat.Prime.Basic
  )
  if ! $only_939; then
    cache_modules+=(
      Mathlib.NumberTheory.LucasPrimality
      Mathlib.Algebra.BigOperators.Group.Finset.Basic
      Mathlib.Analysis.Complex.ExponentialBounds
      Mathlib.NumberTheory.Padics.PadicVal.Basic
    )
  fi
  while IFS= read -r module; do
    [ -n "$module" ] && cache_modules+=("$module")
  done < "$project_root/beal-mathlib.txt"
  lake env lean --run Cache/Main.lean get "${cache_modules[@]}"
)

initialise_repository "$openai_source" https://github.com/openai/math.git
git -C "$openai_source" fetch --depth 1 --filter=blob:none origin "$openai_revision"
git -C "$openai_source" sparse-checkout init --no-cone
sed 's|^|/|' beal-modules.txt | \
  git -C "$openai_source" sparse-checkout set --no-cone --stdin
git -C "$openai_source" checkout --detach FETCH_HEAD
test "$(git -C "$openai_source" rev-parse HEAD)" = "$openai_revision"
git -C "$openai_source" diff --exit-code HEAD -- lean

run_root=$(mktemp -d "$replay_root/run.XXXXXX")
oai_build="$run_root/oai"
local_build="$run_root/local"
mkdir -p "$local_build"

mathlib_lean_path_raw=$(cd "$mathlib" && lake env printenv LEAN_PATH)
mathlib_lean_path=$(MATHLIB_ROOT="$mathlib" MATHLIB_LEAN_PATH="$mathlib_lean_path_raw" \
  python3 -c 'import os
root = os.environ["MATHLIB_ROOT"]
entries = os.environ["MATHLIB_LEAN_PATH"].split(os.pathsep)
print(os.pathsep.join(os.path.abspath(os.path.join(root, p)) if not os.path.isabs(p) else p for p in entries if p))')
lean_binary=$(elan which lean)

python3 replay_beal.py \
  --source "$openai_source/lean" \
  --module-list beal-modules.txt \
  --mathlib-list beal-mathlib.txt \
  --expected-revision "$openai_revision" \
  --output "$oai_build" \
  --lean "$lean_binary" \
  --lean-path "$mathlib_lean_path" \
  --jobs "$jobs" \
  --lean-threads "$lean_threads" \
  --local-root "$PWD" \
  "${local_final_args[@]}"

export LEAN_PATH="$local_build:$oai_build:$mathlib_lean_path"
export LEAN_NUM_THREADS="$lean_threads"

compile_lean() {
  module=$1
  shift
  log="$local_build/$module.log"
  "$lean_binary" "-j$lean_threads" -s65536 \
    -o "$local_build/$module.olean" "$@" "$module.lean" >"$log" 2>&1 || {
      echo "Lean failed for $module; see $log" >&2
      exit 1
    }
  echo "Checked $module"
}

compile_native_module() {
  module=$1
  compile_lean "$module" -c "$local_build/$module.c"
  lean_prefix=$($lean_binary --print-prefix)
  case "$(uname -s)" in
    Darwin)
      "$native_cc" -O3 -dynamiclib -undefined dynamic_lookup \
        -I"$lean_prefix/include" -o "$local_build/$module.dylib" "$local_build/$module.c"
      ;;
    Linux)
      "$native_cc" -O3 -shared -fPIC \
        -I"$lean_prefix/include" -o "$local_build/$module.so" "$local_build/$module.c"
      ;;
    *)
      echo "unsupported platform for native replay: $(uname -s)" >&2
      exit 1
      ;;
  esac
}

native_library() {
  module=$1
  case "$(uname -s)" in
    Darwin) printf '%s' "$local_build/$module.dylib" ;;
    Linux) printf '%s' "$local_build/$module.so" ;;
  esac
}

# Native checker prerequisites and the exact exhaustive certificate.
compile_native_module FastPairs
compile_native_module RunData
compile_native_module ParallelPairs
compile_lean OddPair
compile_lean FullEnumeration
compile_lean FastSound
compile_lean Target939

native_args=(
  "--load-dynlib=$(native_library FastPairs)"
  "--load-dynlib=$(native_library RunData)"
  "--load-dynlib=$(native_library ParallelPairs)"
)
compile_lean Verified74 -s131072 "${native_args[@]}"

# Keep the public result and graph-extension modules in the documented order.
# FifthData is native-compiled at its position, and FifthVerified loads that
# freshly built library for its native_decide certificate.
for module in "${final_modules[@]}"; do
  case "$module" in
    FifthData)
      compile_native_module FifthData
      native_args+=("--load-dynlib=$(native_library FifthData)")
      ;;
    *)
      compile_lean "$module" "${native_args[@]}"
      ;;
  esac
done

if grep -R -n -F --include='*.log' sorryAx "$run_root"; then
  echo "axiom audit failed: sorryAx appears in a build log" >&2
  exit 1
fi

python3 audit_dec15.py "$local_build"
echo "Replay completed from pinned sources. Fresh artefacts: $run_root"
