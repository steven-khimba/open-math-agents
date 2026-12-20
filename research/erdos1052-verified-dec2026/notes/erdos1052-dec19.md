# Erdős 1052 follow-up, 19 December 2026

## Verified current frontier

The upstream `main` snapshot `51591fd320542026f048db6ca95e2f532978ae89`
contains the merged parent reduction

`Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R1.H2.R1`

and no descendant reduction below its `H2` branch.  This was checked from a
fresh shallow clone.  Thus the live hard target is still the case in which

* `n` is unitary perfect,
* `a = padicValNat 2 n` is positive,
* `2^a + 1` divides `n / 2^a`,
* an odd repeated prime divides `n`, and
* the seed quotient `u = n / (2^a(2^a+1))` has at least three distinct prime
  factors.

## Next verified reduction

The prepared reduction

`reductions/Erdos1052.erdos_1052.R1.H2.R3.H2.R1.H3.R1.H2.R1.H2.R1.H2.R1.lean`

is now eligible because its parent merged on 18 December.  It divides the live
hard target into exactly three exhaustive cases:

1. `a <= 4`;
2. `5 <= a` and `u.primeFactors.card = 3`;
3. `5 <= a` and `4 <= u.primeFactors.card`.

The assembly theorem uses the maximum of the three supplied bounds.  The split
is exhaustive because the parent already gives `2 < u.primeFactors.card`, and
natural-number arithmetic gives either card exactly three or at least four.

Verification performed on 19 December:

* `python3 -I tools/lint.py <file> data/catalog.json` returned `ok: true`,
  recognised the intended parent `H2`, and reported no lint errors.
* `lake env lean ../../<file>` completed with exit code zero against the warm
  Formal Conjectures environment.  The compile took about 131 seconds and
  produced no diagnostics.
* A current GitHub PR search found no merged descendant of the parent at the
  time of checking.  Existing open submissions #314109 and #316338 concern
  the sibling `H1` (`card u <= 2`) and do not duplicate this reduction.

## What this advances and what remains

This gives a checked first reduction beneath the newly merged hard branch.  It
does not prove a global bound for `a`.  The low-exponent branch is designed to
be discharged from the existing `a <= 4` classification.  The exact-card-three
branch is a finite-cardinality target for the existing classification and
abundance machinery.  The card-at-least-four branch is the genuine uniform
obstruction.  Existing threshold splits that successively raise
`omega(n)` do not close that branch, because no uniform bound on the largest
support prime is known.

The reduction check was read-only. The backup push is recorded separately in [the status file](erdos1052-status.md).

## New restriction on the exact-three case

[The multiplicative-order argument](erdos1052-dec19-three-primes.md) further
restricts the second branch. When 16 divides the binary exponent, its odd
part must have at least two distinct prime factors. A second reader checked
the argument and [exact rational comparisons](erdos1052-dec19-constants.py)
passed. The argument is on paper. The verified Lean split alone does not
prove this restriction.
