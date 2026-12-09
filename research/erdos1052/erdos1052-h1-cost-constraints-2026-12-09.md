# Cost constraints for `R49.H3.R1.H1` (2026-12-09)

`R49.H3.R1.H1` is the leaf: unitary perfect `n = 2^a * p^2 * q^2 * s` with
`p < q` odd primes and `s` squarefree, odd, coprime to `pq`.  Below are the
constraints that follow from the kernel-checked emission lemma and the
borrowed LTE lemma, together with the extended box evidence.

## Constraints

Write `t(c) = v2(c + 1)` for the dyadic cost of a component `c`.

* **(C1)** `t(p^2) = t(q^2) = 1` (kernel-checked in
  `Erdos1052LayerPrimeCost.lean`).
* **(C2) Budget.** `sum_{r | s} v2(r + 1) = a - 1`.
* **(C3) Emission** (kernel-checked in `Erdos1052SquareEmission.lean`).
  `p^2 + 1 = (p)^2 + 1` and `q^2 + 1 = q^2 + 1`, so every odd prime factor of
  `p^2 + 1` and of `q^2 + 1` is `1 mod 4`, and such a prime has dyadic cost
  exactly one at every exponent.  Hence the two squares supply only
  components of cost one.
* **(C4)** Consequently a prime `3 mod 4` receives nothing from the two
  squares.  In the `H1` setting every other component has exponent one, so
  such a prime is supplied only by the simple primes of `s` (or by the seed).
* **(C5) LTE** (borrowed: `OMA.R_oeis_a395746_R1.padicValNat_odd_pow_add_one`).
  For a simple prime `r` and a prime `P` with `P | r + 1`,
  `v_P(r^e + 1) <= v_P(r + 1) + v_P(e)` for odd `e`.  At `e = 1` the supply
  from `r` into `P` is exactly `v_P(r + 1)`.
* **(C6)** Therefore, if `p = 3 mod 4`, then
  `2 - v_p(2^a+1) = sum_{r | s, p | r+1} v_p(r + 1)`, and every such `r`
  satisfies `r > p` (since `r = p - 1` is even).  The same holds for `q`.
* **(C7) Size.** `2^a + 1 | p^2 q^2 s`, so `s >= (2^a + 1)/(p^2 q^2)`.
* **(C8) Size from the budget.** Since `s` is squarefree,
  `sigma*(s) = prod_{r|s}(r+1)`, and
  `a - 1 = sum v2(r+1) <= log2 sigma*(s) = log2 s + log2 K` with
  `K = prod_{r|s}(1 + 1/r) = 2/((1+2^-a)(1+p^-2)(1+q^-2))`.  Hence
  `log2 s >= a - 2 + log2((1+2^-a)(1+p^-2)(1+q^-2))`.
  For `p = 3, q = 5` this is `s >= 2^(a-1.79)`, stronger than (C7) once
  `a >= 10`.
* **(C9) Mersenne slack.**  The slack in (C8) is
  `sum_{r|s} (log2(r+1) - v2(r+1)) = log2 s + log2 K - a + 1 >= 0`, with
  equality exactly when every `r | s` is a Mersenne prime.  Each prime
  `r = 1 mod 4` in `s` contributes at least `log2(6) - 1 = 1.585` to the
  slack.
* **(C10) Divisibility of the squares' emissions.**  `(p^2+1)/2` and
  `(q^2+1)/2` have all prime factors `1 mod 4` and divide `s`, so `s` is
  divisible by their least common multiple.

## Consistency with the known solutions

The emission lemma holds in the known examples: `3^2 + 1 = 2 * 5` with
`5 = 1 mod 4`; `5^4 + 1 = 2 * 313` with `313 = 1 mod 4`; and for even `a` the
seed primes of `2^a + 1` are `1 mod 4`.  The known solutions have at most one
repeated odd prime, so none of them is an `H1` instance.

## Extended box evidence

`experiments/e14_seed_aware_two_repeated.py` removes the seed-smoothness
restriction of the plain box: a seed prime above the bound is admitted as a
component with its exact seed exponent when the odd part of its successor is
bound-smooth, and the closure is extended accordingly.

For `a = 1..40` at bound `10^6` with `repeated_count = 2`:

* 32 exponents: plain instance, `INFEASIBLE`;
* 5 exponents (`a = 23, 28, 29, 37, 39`): seed-aware instance, `INFEASIBLE`;
* 3 exponents (`a = 31, 32, 40`): the large seed prime's successor has a
  factor above `10^6`, so the instance is incomplete and is reported as such.

So the evidence now covers 37 of the 40 exponents, against 32 before.  No
unitary perfect number in any of these boxes has two or more repeated odd
primes.  This is bounded evidence, not a proof.

## Honest assessment

(C1)-(C10) constrain the `H1` configuration sharply (the two squares cost one
each, emit only to cost-one primes, and force `s` to be large), but they are
mutually consistent: the budget can be met by a squarefree `s` containing
Mersenne and `1 mod 4` primes with the right total cost.  The gap is the
global closure condition, which the fixed-support machinery handles only for
a bounded support.
