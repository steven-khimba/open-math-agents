# H2 residuals at `(1201,32)` and `(1201,47)` (2026-12-10)

> **Superseded proof status.** The factor search below found no factor and by
> itself gave no exclusion.  Both pairs were subsequently excluded by the
> [binary–three collision proof](erdos1052-h2-1201-definitive-exclusions-2026-12-10.md),
> which does not require either cofactor.

## Outcome

Neither remaining composite cofactor was factored, so this route did not
exclude either pair.  The bounded experiment is nevertheless substantially
deeper and fully specified: for each cofactor it completed 300 deterministic
ECM curves at `B1=10^6`, 50 at `B1=3*10^6`, two P-1 runs through `B1=10^8`,
and 30 deterministic P+1 runs.  All returned no factor.

There is one new exact structural result.  In any surviving branch, each
composite cofactor forces at least two distinct unknown roots and at least two
distinct new simple odd successor children.  Together with `z=1201` and the
five already forced primes, either branch therefore has at least ten distinct
odd prime components.  This is a narrowing result, not an H2 exclusion: H2
itself has no component-count ceiling.

## Exact residuals and compositeness

The dependency-free replay `experiments/h2_1201_residual_structure.py` checks

```text
1201^32 + 3 = 148 * Q32,
1201^47 + 1 = 2 * 601 * Q47,
Q47 = Phi_94(1201).
```

It also records non-one base-2 Fermat residues for both `Q32` and `Q47`.
Those residues are elementary compositeness witnesses; this conclusion does
not depend on FactorDB or a probable-prime test.

In a surviving H2 branch the only repeated odd prime is `z=1201`, so the
factorisation of either composite `Q` must be squarefree.  Hence it contains
at least two distinct prime roots.

## Why every residual root needs a new simple child

For `Q32`, every prime divisor `r` satisfies
`1201^32 = -3 (mod r)`.  The left side is a square, so quadratic reciprocity
gives `r=1 (mod 3)`.  For `Q47`, the cyclotomic order gives
`r=1 (mod 94)`; the already saturated 3-capacity sharpens survival to
`r=1 (mod 282)`.

A root with no new simple odd successor child could have its successor
supported only on 2 and the repeated prime:

```text
r + 1 = 2^a * 1201^b,  a >= 1, 0 <= b <= e.
```

The upper bound `r <= Q` makes this a finite exact calculation.  The replay
checks every such integer by gcd with the relevant cofactor:

* `e=32`: 5,156 candidates, all gcds one;
* `e=47`: 11,035 candidates, all gcds one.

The `b=0` subcase is also exposed separately.  At `e=32`, the congruence
modulo 3 restricts a Mersenne root to odd `k <= 321`; all 161 candidates have
gcd one with `Q32`.  At `e=47`, `ord_47(2)=23` and the modulo-3 condition
force `k=1 (mod 46)`, `k<=471`; all 11 candidates have gcd one with `Q47`.

Thus each of the at least two residual roots has a new simple odd child.
An already demanded child would exceed its simple capacity, and two roots
cannot share a new child for the same reason.  The children are therefore
distinct.  The known closures each contain six odd components including
`z`: `z,P,37,19,5,3` for exponent 32 and `z,601,7,43,11,3` for exponent 47.
Adding two roots and two children gives the lower bound of ten.

Replay:

```text
python3 experiments/h2_1201_residual_structure.py
python3 -m unittest experiments.tests.test_h2_1201_residual_structure -v
```

## Bounded factor experiment

GMP-ECM 7.0.7 was built only under `/private/tmp`, against GMP 6.3.0.  Its
upstream test suite passed 5/5.  The source archive SHA-256 is
`cfc1c0745694e7b24a8a373d8e854f8ab42cff177dbd98beba3b093e3858ca8a`;
the tested binary SHA-256 is
`2c9b66ba132ae4510d0935ff9513c6e6d0d422239d27f201b98a77bb6c223b89`.

The complete parameters, fixed sigma or `x0` intervals, elapsed times and
outcomes are in
`experiments/reports/h2_1201_residual_bounded_factor_20261210.json`.
FactorDB records `1100000004591690154` and `1100000000012348063` were checked
again on 2026-12-10; both still report an unfactored composite.

These are deterministic bounded negative results.  Failure to find a factor
does not prove a lower bound on the least factor and cannot be promoted to a
certificate. The later binary-seed proof supplies the definitive verdict.
