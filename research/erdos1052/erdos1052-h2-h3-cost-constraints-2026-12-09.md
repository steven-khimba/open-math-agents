# Cost constraints for `R49.H3.R1.H2` and `R49.H3.R1.H3` (2026-12-09)

Companion to `erdos1052-h1-cost-constraints-2026-12-09.md`.  Same notation:
`t(c) = v2(c + 1)`, and `R` is the set of repeated odd primes with exponents
`e_p >= 2`; `s` is the squarefree odd part coprime to `R`.

## The general constraints

* **(G1) Budget.**  `sum_{p in R} t(p^{e_p}) + sum_{r | s} v2(r + 1) = a + 1`.
* **(G2) Cost of a repeated component.**
  `t(p^{e}) = 1` if `e` is even; `t(p^{e}) = v2(p + 1)` if `e` is odd.  So an
  odd exponent costs at least two exactly when `p = 3 mod 4`.
* **(G3) Emission** (kernel-checked, `Erdos1052SquareEmission.lean`).
  If `e_p` is even, every odd prime factor of `p^{e_p} + 1` is `1 mod 4`, so
  such a component supplies only components of dyadic cost one.
* **(G4)** If `e_p` is odd, then `p^{e_p} + 1 = (p + 1) * (p^{e-1} - ... + 1)`
  and the second factor is odd, so the emission may contain primes `3 mod 4`.
* **(G5) Consequence.**  A prime `3 mod 4` receives nothing from any
  even-exponent component.  Its supply `e_r - v_r(2^a+1)` therefore comes
  only from odd-exponent components.
* **(G6) LTE** (borrowed, `OMA.R_oeis_a395746_R1.padicValNat_odd_pow_add_one`).
  For odd `e` and `P | p + 1`,
  `v_P(p^{e} + 1) <= v_P(p + 1) + v_P(e)`.  So the supply from an
  odd-exponent component into a prime dividing `p + 1` is at most
  `v_P(p + 1) + v_P(e)`, i.e. bounded by the base valuation plus the
  valuation of the exponent.
* **(G7) Size from the budget.**  With
  `K = prod over all odd components c of (1 + 1/c)` we have `K < 2`, and
  `a + 1 = sum t(c) <= sum log2(c + 1) = log2 sigma*(m) = log2 m + log2 K`.
  Hence `log2 m >= a + 1 - log2 K`, and since `2^a + 1 | m` the same holds
  with `m` replaced by `m / (2^a + 1)`.

## `H2`: two repeated odd primes, not both squared

At least one of the two exponents is at least three.  Then:

* if that exponent is even, the component still costs one and emits only to
  cost-one primes (G2, G3), so it behaves exactly like a square for the
  budget and the emission structure;
* if that exponent is odd, the component costs `v2(p + 1)` (at least two when
  `p = 3 mod 4`) and its supply into primes dividing `p + 1` is bounded by
  `v_P(p + 1) + v_P(e)` (G6), which is the quantitative restriction that
  does not appear in the `H1` case.

The remaining budget for the simple components is
`a + 1 - t(p^{e_p}) - t(q^{e_q})`, at most `a - 1` and smaller when an
exponent is odd with base `3 mod 4`.

## `H3`: three or more repeated odd primes

With `k >= 3` repeated odd primes:

* the repeated components cost at least `k` in total, so
  `sum_{r | s} v2(r + 1) <= a + 1 - k` (G1);
* the repeated components' abundance contribution is at most
  `(10/9)^k` (each `p^{e} >= 9`), so the simple part must supply at least
  `2 / ((1 + 2^-a)(10/9)^k)`, which for `k = 3` is about `1.459` and
  decreases with `k`;
* every even-exponent repeated component emits only to cost-one primes
  (G3), so the more repeated primes there are, the more of the supply is
  forced into the `1 mod 4` part of the support.

## Box evidence

`experiments/e14_seed_aware_two_repeated.py --repeats {2,3}` covers, for
`a = 1..40` at bound `10^6`:

| repeated odd primes | plain INFEASIBLE | seed-aware INFEASIBLE | incomplete |
|---|---|---|---|
| 2 | 32 | 5 | 3 |
| 3 | 32 | 5 | 3 |

No solution in either case.  The three incomplete exponents are
`a = 31, 32, 40`, where the large seed prime's successor has a factor above
the bound.

## Honest assessment

(G1)-(G7) constrain the configurations, and the odd-exponent case adds the
LTE bound (G6) that `H1` lacks.  As in `H1`, the constraints are mutually
consistent rather than contradictory: the budget can be met by a suitable
squarefree `s`.  What is missing is the global closure condition, which the
existing fixed-support machinery handles only for a bounded support.
