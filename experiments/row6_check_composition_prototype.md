# Row6 low-memory constructor composition prototype

[`row6_check_composition_prototype.lean`](row6_check_composition_prototype.lean)
checks the first two constructors of the archived 5-squared certificate while
leaving both large child certificates abstract.

The archived root is:

```lean
.A 3 [] (.K [] 0 2 t1 t2)
```

Starting from `run` state `([], 2, 26, 25, 3)`, Lean proves that the `A`
guard and the `K` guards compose two child equalities at the exact reached cut
states:

```text
include branch: ([3], 2, 104, 75, 4)
exclude branch: ([],  2,  26, 25, 4)
```

This establishes that a generated library of cut-state equalities can be
assembled without normalising the whole certificate tree.  It does not yet
generate or prove the 265,010 child equalities.

## Reproduction

The checker has only one dependency and both compile quickly without any
certificate module.  Run these commands from
`/Users/stevenkearney/dev/lefttosolve-work`:

```sh
mkdir -p /private/tmp/row6-composition-proto

LEAN_PATH=/private/tmp/row6-composition-proto \
  .elan/bin/elan run leanprover/lean4:v4.33.1 lean \
  --root=/private/tmp/hargrave-v6/lean \
  -o /private/tmp/row6-composition-proto/ThmAChecker.olean \
  -i /private/tmp/row6-composition-proto/ThmAChecker.ilean \
  /private/tmp/hargrave-v6/lean/ThmAChecker.lean

LEAN_PATH=/private/tmp/row6-composition-proto \
  .elan/bin/elan run leanprover/lean4:v4.33.1 lean \
  --root=/private/tmp/hargrave-v6/lean \
  -o /private/tmp/row6-composition-proto/Row6Checker.olean \
  -i /private/tmp/row6-composition-proto/Row6Checker.ilean \
  /private/tmp/hargrave-v6/lean/Row6Checker.lean

LEAN_PATH=/private/tmp/row6-composition-proto \
  .elan/bin/elan run leanprover/lean4:v4.33.1 lean \
  --root="$PWD/erdos1052-research" \
  -o /private/tmp/row6-composition-proto/row6_check_composition_prototype.olean \
  -i /private/tmp/row6-composition-proto/row6_check_composition_prototype.ilean \
  "$PWD/erdos1052-research/experiments/row6_check_composition_prototype.lean"
```

Observed result with Lean 4.33.1:

```text
'Row6CompositionPrototype.compose_root_A' does not depend on any axioms
'Row6CompositionPrototype.compose_root_K' does not depend on any axioms
'Row6CompositionPrototype.compose_first_cut' does not depend on any axioms
exit 0
```
