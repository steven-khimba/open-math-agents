# Dyadic-replacement family audit (2026-12-09)

Scope: `erdos1052-dyadic-squarefree-replacement.md` and
`erdos1052-low-mass-dyadic-replacement.md`.  Method: run every embedded
verification block and re-derive each concrete arithmetic claim exactly.

## Embedded checks

Both notes carry a `sh` block wrapping a python check.

- `dyadic-squarefree-replacement`: **PASS** -- "Dyadic caps and both
  replacement examples verified."  It checks
  `(5/4)(120/41) < 4`, `(3/2)(4/3)(6/5)(8/7) = 96/35 < 4`,
  `(10/9)(6/5) = 4/3`, `(4/3)(6/5)(8/7)(12/11) = 768/385 < 2` and
  `(4/3)(6/5)(8/7)(14/13)(32/31) = 4096/2015 > 2` (the `65M` family with
  `M = 31` has abundance above two).
- `low-mass-dyadic-replacement`: **PASS** -- "Dyadic thresholds, all
  singleton supports and the replacement families verified."

## Independent re-derivation

- **Path telescoping**: `prod_{i <= r} (1 + 1/(1 + 2^i d)) = (d+2)/(d+2^-r)`
  verified exactly for `d in {1,2,3,5,7,11,13,31,100}` and `r <= 7`.
- **Mersenne tails**: `sum over odd h <= 59 of 2/(2^h - 2) = 0.087764...`
  plus a tail bound is at most `4/45 = 0.088888...`; the step
  `2/(2^h-2) <= (32/15) 2^-h` is valid for odd `h >= 5`.  Then
  `1/(1 - 4/45) = 45/41` (geometric product bound) and
  `(8/3)(45/41) = 120/41` exactly.
- **Abundance caps**: `(5/4)(120/41)(82/75) = 4` exactly, so `G < 82/75`
  strictly gives `< 4`; at `a = 1`, `(3/2)(120/41)(82/75) = 24/5 < 8`.
- **One-repeat theorem**: an earlier exhaustive check of the dyadic
  abundance statement for all `W <= 10^6` found no counterexample
  (`e6b_dyadic_claim.py`): every `W` with dyadic unitary abundance and at
  most one repeated odd base has abundance exactly 2.

## External inputs

Graham's squarefree classification (merged upstream as `R1.H1`) and
Hargrave's Theorem A.  Not re-proved here.

## Verdict

Every concrete claim that can be checked in isolation re-derives exactly;
both embedded replays pass.  No mismatch found.
