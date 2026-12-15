#!/bin/sh
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
REPO_ROOT=$(CDPATH= cd -- "$SCRIPT_DIR/.." && pwd)
WORKSPACE_ROOT=$(CDPATH= cd -- "$REPO_ROOT/.." && pwd)
FORMAL_ROOT=${FORMAL_CONJECTURES_ROOT:-$WORKSPACE_ROOT/open-math-agents/.oma/formal-conjectures}
TOOLCHAIN_BIN=${LEAN_TOOLCHAIN_BIN:-$WORKSPACE_ROOT/lean-toolchain/bin}
RESEARCH_ROOT=$REPO_ROOT/research/erdos1052
SHIM_ROOT=$RESEARCH_ROOT/upstream-integration-shim

PROBLEM_REL=FormalConjectures/ErdosProblems/1052.lean
R1_REL=OMAReductions/R_Erdos1052_erdos_1052_R1.lean
# The pinned reductions checkout exposes the byte-identical theorem source as
# `reductions/Erdos1052.erdos_1052.R1.lean`.  When adapting this checker to
# that checkout, point `R1_REL` at that file but still emit the expected
# `OMAReductions/R_Erdos1052_erdos_1052_R1.olean` import target below.
FOREST_SOURCE=$RESEARCH_ROOT/erdos1052-forest-telescoping.lean
ADAPTER_SOURCE=$RESEARCH_ROOT/erdos1052-upstream-global-identity-adapter.lean
COMPAT_SOURCE=$SHIM_ROOT/Erdos1052UnitaryGlobalIdentity.lean
MULTIPLICITY_SOURCE=$SCRIPT_DIR/Multiplicity.lean
LOG_FILE=$SCRIPT_DIR/Multiplicity.log

# These hashes identify the genuine upstream problem definition and R1
# identity against which the graph theorem was checked.  A source update must
# be reviewed before these pins are changed.
EXPECTED_PROBLEM_SHA=f845b976f10ea528f28b6b561b7d074fd76d34734cd5eeb77e3b7dee8397e1d4
EXPECTED_R1_SHA=d32512613466869404a92c13482c3df7e30637e52f843218c38d5f8631c901d0

fail() {
  echo "multiplicity integration check failed: $*" >&2
  exit 1
}

for required in \
  "$FORMAL_ROOT/$PROBLEM_REL" \
  "$FORMAL_ROOT/$R1_REL" \
  "$SHIM_ROOT/FormalConjecturesUtil.lean" \
  "$FOREST_SOURCE" \
  "$ADAPTER_SOURCE" \
  "$COMPAT_SOURCE" \
  "$MULTIPLICITY_SOURCE"
do
  [ -f "$required" ] || fail "missing source: $required"
done
[ -x "$TOOLCHAIN_BIN/lean" ] || fail "missing Lean: $TOOLCHAIN_BIN/lean"
[ -x "$TOOLCHAIN_BIN/lake" ] || fail "missing Lake: $TOOLCHAIN_BIN/lake"

actual_problem_sha=$(shasum -a 256 "$FORMAL_ROOT/$PROBLEM_REL" | awk '{print $1}')
actual_r1_sha=$(shasum -a 256 "$FORMAL_ROOT/$R1_REL" | awk '{print $1}')
[ "$actual_problem_sha" = "$EXPECTED_PROBLEM_SHA" ] ||
  fail "upstream 1052 source hash changed: $actual_problem_sha"
[ "$actual_r1_sha" = "$EXPECTED_R1_SHA" ] ||
  fail "upstream R1 source hash changed: $actual_r1_sha"
git -C "$FORMAL_ROOT" diff --quiet -- "$PROBLEM_REL" "$R1_REL" ||
  fail "upstream 1052 or R1 source has uncommitted changes"

TMP_BASE=${TMPDIR:-/tmp}
TMP_ROOT=$(mktemp -d "$TMP_BASE/erdos1052-multiplicity.XXXXXX")
cleanup() {
  case "$TMP_ROOT" in
    "$TMP_BASE"/erdos1052-multiplicity.*)
      [ ! -e "$TMP_ROOT" ] || rm -r -- "$TMP_ROOT"
      ;;
    *) echo "refusing to clean unexpected path: $TMP_ROOT" >&2 ;;
  esac
}
trap cleanup EXIT HUP INT TERM

OLEAN_ROOT=$TMP_ROOT/olean
mkdir -p "$OLEAN_ROOT/FormalConjectures/ErdosProblems"
mkdir -p "$OLEAN_ROOT/OMAReductions"
mkdir -p "$OLEAN_ROOT/FormalConjecturesUtil"
ln -s "$FORMAL_ROOT/.lake/build/lib/lean/FormalConjecturesUtil/Attributes" \
  "$OLEAN_ROOT/FormalConjecturesUtil/Attributes"

LEAN_BASE_PATH=$(cd "$FORMAL_ROOT" && \
  PATH="$TOOLCHAIN_BIN:$PATH" lake env printenv LEAN_PATH)
CHECK_PATH=$OLEAN_ROOT:$LEAN_BASE_PATH

run_lean() {
  PATH="$TOOLCHAIN_BIN:$PATH" LEAN_PATH="$CHECK_PATH" lean "$@"
}

validate_axioms() {
  output_file=$1
  label=$2
  grep -q 'sorryAx' "$output_file" && fail "$label depends on sorryAx"
  compact_file=$TMP_ROOT/compact-$(basename "$output_file")
  tr '\n' ' ' <"$output_file" | tr -s ' ' >"$compact_file"
  unexpected=$(sed \
    's/depends on axioms: \[propext, Classical.choice, Quot.sound\]//g' \
    "$compact_file")
  case "$unexpected" in
    *'depends on axioms:'*)
      echo "$unexpected" >&2
      fail "$label has a non-whitelisted axiom report"
      ;;
    *) ;;
  esac
}

expect_axioms_for() {
  output_file=$1
  theorem_name=$2
  compact=$(tr '\n' ' ' <"$output_file" | tr -s ' ')
  expected="'$theorem_name' depends on axioms: [propext, Classical.choice, Quot.sound]"
  case "$compact" in
    *"$expected"*) ;;
    *) fail "missing exact axiom report for $theorem_name" ;;
  esac
}

# Build a new isolated import graph.  In particular, no pre-existing local
# Erdos1052UnitaryGlobalIdentity olean can satisfy Multiplicity.lean's import.
run_lean -R "$SHIM_ROOT" "$SHIM_ROOT/FormalConjecturesUtil.lean" \
  -o "$OLEAN_ROOT/FormalConjecturesUtil.olean"
run_lean -R "$FORMAL_ROOT" "$FORMAL_ROOT/$PROBLEM_REL" \
  -o "$OLEAN_ROOT/FormalConjectures/ErdosProblems/1052.olean"
run_lean -R "$FORMAL_ROOT" "$FORMAL_ROOT/$R1_REL" \
  -o "$OLEAN_ROOT/OMAReductions/R_Erdos1052_erdos_1052_R1.olean"
run_lean -R "$RESEARCH_ROOT" "$FOREST_SOURCE" \
  -o "$OLEAN_ROOT/Erdos1052ForestTelescoping.olean" \
  >"$TMP_ROOT/forest-output.txt" 2>&1
run_lean -R "$RESEARCH_ROOT" "$ADAPTER_SOURCE" \
  -o "$OLEAN_ROOT/Erdos1052UpstreamGlobalIdentityAdapter.olean" \
  >"$TMP_ROOT/adapter-output.txt" 2>&1
run_lean -R "$SHIM_ROOT" "$COMPAT_SOURCE" \
  -o "$OLEAN_ROOT/Erdos1052UnitaryGlobalIdentity.olean" \
  >"$TMP_ROOT/compat-output.txt" 2>&1

validate_axioms "$TMP_ROOT/forest-output.txt" "forest dependency"
validate_axioms "$TMP_ROOT/adapter-output.txt" "upstream adapter"
validate_axioms "$TMP_ROOT/compat-output.txt" "compatibility module"
expect_axioms_for "$TMP_ROOT/adapter-output.txt" \
  Erdos1052UpstreamGlobalIdentity.global_odd_row_product_identity
expect_axioms_for "$TMP_ROOT/compat-output.txt" \
  Erdos1052.GlobalOddIdentity.global_odd_row_product_identity

MULTIPLICITY_OUTPUT=$TMP_ROOT/multiplicity-output.txt
run_lean -R "$SCRIPT_DIR" "$MULTIPLICITY_SOURCE" \
  >"$MULTIPLICITY_OUTPUT" 2>&1
validate_axioms "$MULTIPLICITY_OUTPUT" "multiplicity graph theorem"

for theorem_name in \
  successor_not_threeFull \
  exists_low_successor_witness_of_not_threeFull \
  exists_low_successor_witness \
  successor_valuation_conservation \
  odd_successor_valuation_conservation \
  odd_receiver_mem \
  high_receiver_has_another_source \
  isolated_source_forces_low_receiver \
  binary_source_has_odd_witness_of_not_threeFull \
  binary_source_has_odd_witness \
  high_dyadic_source_has_odd_witness \
  binary_row_receiver_dichotomy_of_not_threeFull \
  binary_row_receiver_dichotomy \
  source_receiver_dichotomy_of_not_threeFull \
  source_receiver_dichotomy
do
  expect_axioms_for "$MULTIPLICITY_OUTPUT" \
    "Erdos1052Multiplicity.$theorem_name"
done

{
  echo "Erdos 1052 multiplicity upstream integration check"
  echo "Lean: $($TOOLCHAIN_BIN/lean --version | head -1)"
  echo "Formal Conjectures commit: $(git -C "$FORMAL_ROOT" rev-parse HEAD)"
  echo "1052 source SHA-256: $actual_problem_sha"
  echo "R1 source SHA-256: $actual_r1_sha"
  echo
  echo "Axiom audit (all reports must be exactly the standard three):"
  grep -A2 "depends on axioms:" "$MULTIPLICITY_OUTPUT"
  echo
  echo "Result: PASS"
  echo "Conditional input: Erdos1052Multiplicity.PrimitiveSumWitness"
  echo "Unitary-perfect input: genuine upstream Erdos1052.IsUnitaryPerfect and R1 product identity"
} >"$LOG_FILE"

cat "$LOG_FILE"
