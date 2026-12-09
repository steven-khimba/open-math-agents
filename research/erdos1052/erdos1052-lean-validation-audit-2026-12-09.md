# Standalone Lean validation audit (2026-12-09)

Scope: all 35 standalone `*.lean` files in `research/erdos1052/`, compiled
against the pinned Lean 4.33.1 + Mathlib v4.33.1, siblings mapped to their
canonical module names and compiled in topological order.

## Result: 28 of 30 compiled files pass, with clean axioms

**153 `#print axioms` outputs were all `[propext, Classical.choice, Quot.sound]`**,
except one (below).  Files passing include, among others:
`641-13-61-abundance-cap`, `actual-simple-forest` (32 checks),
`actual-simple-terminal-adapter`, `actual-simple-terminal-depth`,
`actual-stopped-closure` (59 checks), `boundary-depth-card`,
`fermat-three-row-source`, `forest-telescoping`, `large-fermat-recipient`,
`pure-half-chain`, `receiver-layer-cut`, `residual-row-horizon`,
`stopped-closure-capacity-cut`, `terminal-bound-arithmetic`,
`unitary-forest-bridge`, `unitary-global-identity`,
`wiki-bounded-prime-components-validation`, `wiki-coreboundary-validation`,
`wiki-coreorders-{counting,minimal,}-validation`, `x9-repeated-ancestry`,
`x9-repeated-five-closure`.

Files with no axiom output (they print none): `aggregate-root-bound`,
`carrier-congruence`, `pure-gap-cutoff`, `root-order-coprime`,
`shared-site-spacing`.

## Two failures

1. `erdos1052-actual-boundary-depth-composition.lean`: not a proof error but
   a module incompatibility.  It imports both
   `Erdos1052WikiBoundedPrimeComponentsValidation` and (transitively)
   `Erdos1052UnitaryGlobalIdentity`, and both declare
   `Erdos1052.IsUnitaryPerfect`.  Each file passes alone; they cannot be
   imported together.
2. `k2-scratch.lean`: proof errors in `even_binary_prime_power_seed` (an
   `omega` counterexample, a type mismatch, a bad `rfl`); it elaborates as
   `sorry`, so its axiom output contains `sorryAx`.  It is a scratch file,
   not a validation.

## Five skipped (unresolved imports, nothing in the workspace provides them)

- `OMAReductions.R_Erdos1052_erdos_1052_R1` (3 files) - the workspace only
  has `OMAReductions/R_Erdos1052_erdos_1052_R49*`.
- `OMAReductions.R_Erdos1052_..._H4_R2`, `..._H4_R2_H2_R1` (1 file).
- `Erdos1052GrahamSquarefree` (1 file).

## Verdict

Every validation file that can be compiled in this workspace compiles with
standard axioms only.  The two failures are a namespace collision between
two valid files and a scratch file with `sorry`.  No unsound dependency was
found.
