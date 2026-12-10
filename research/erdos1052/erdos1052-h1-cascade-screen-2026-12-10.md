# H1 cascade screen: 193 of 204 primes `z < 1269` excluded for every `a` (2026-12-10)

> **Erratum (2026-12-10).**  The section "Residual capacities" below states
> that residual capacity is zero at `z` itself and that
> `gcd(2^a+1, z * prod(forced)) = 1`.  That is wrong at `z`: the demand at
> `z` is `1` for `z = 3` and `0` for the other survivors, so the residual
> capacity at `z` is `1` resp. `2`.  Coprimality holds only against the
> forced primes.  See `erdos1052-h1-seed-forest-identity-2026-12-10.md`.

## Setting

PR #241016 (merged 2026-12-10) split H4 into

* **H1**: `{n | UPN n, some z < 1269 is the only repeated odd prime,
  factorization z = 2}` is finite;
* **H2**: the same with `3 <= factorization z`.

This note screens H1.  Replay: `experiments/h1_cascade.py` (all assertions
pass).

## The cascade argument

Let `n` be unitary perfect with unique repeated odd prime `z`, exponent
exactly two.  Every odd prime `r | z^2 + 1` divides `sigma*(n) = 2n`, hence
lies in the support of `n`; and `r != z` since `gcd(z, z^2+1) = 1`.  So `r`
is simple in `n`: `v_r(n) = 1`.  The odd prime factors of `r + 1` likewise lie
in the support, with total valuation contributions from every component of
`n` summing to `v_p(n)`, which is `1` for `p != z` and `2` for `p = z`.

Define the *demand* on a prime `p` as the total valuation contributed by the
`z`-row (`z^2 + 1`) and by the forced simple rows discovered recursively (odd
factors of successors of forced primes).  The binary row `2^a + 1` and any
seed-funded simple rows only add nonnegative demand.  Hence:

> if any demand exceeds its cap (`1`, or `2` at `z`), no such `n` exists —
> for **every** `a`.

The cascade terminates because the odd part of `r + 1` is at most `(r+1)/2 < r`.

## Result

193 of the 204 primes `z < 1269` are excluded for all `a`.  The eleven
survivors, with forced simple primes and demands (every demand is exactly 1):

| `z` | forced simples | demand at `z` |
|---|---|---|
| 3 | 5 | 1 |
| 5 | 7, 13 | 0 |
| 11 | 31, 61 | 0 |
| 31 | 3, 5, 7, 13, 19, 37 | 0 |
| 139 | 3, 5, 19, 151, 4831, 9661 | 0 |
| 179 | 3, 5, 7, 19, 31, 37, 433 | 0 |
| 181 | 8191, 16381 | 0 |
| 199 | 3, 5, 31, 619, 4951, 9901, 19801 | 0 |
| 271 | 3, 7, 11, 31, 43, 61, 36721 | 0 |
| 349 | 3, 5, 7, 13, 19, 37, 103, 823, 60901 | 0 |
| 499 | 3, 5, 7, 13, 31, 61, 79, 157 | 0 |

Control: `n = 90 = 2 * 3^2 * 5` is the `z = 3` example and survives, as it
must (demand at 3 is 1 from 5's successor, 1 from the binary row `2^1+1=3`).

## Residual capacities: the seed is coprime to the closure

For every survivor except `z = 3`, the residual capacity
`cap - demand` is **zero at every forced prime and at `z`**.  Therefore:

* no prime factor of `2^a + 1` lies in the forced closure or equals `z`
  (for `z != 3`);
* no seed-funded simple prime can pay into the closure or into `z`.

For `z = 3` the only residual capacity is `1` at `3` itself, which is exactly
what `a` odd supplies (`3 | 2^a + 1`).

The known dyadic sum (`v_2(z^2+1) = 1` plus the forced rows' costs) gives a
lower bound on `a` for each survivor: `a >= V_z - 1` with
`V_3=2, V_5=5, V_11=7, V_31=11, V_139=15, V_179=16, V_181=15, V_199=16,
V_271=17, V_349=18, V_499=19` (seed-funded rows add further dyadic cost).

## Honest scope

* This narrows H1 from 204 candidate primes to 11, uniformly in `a`.  It does
  not prove H1: the eleven survivors are not excluded, because seed-funded
  simple trees (roots dividing `2^a+1`, successors avoiding the closure) are
  not ruled out by demand counting alone.
* The coprimality conclusion is unconditional for the ten survivors other
  than `z = 3`: `gcd(2^a+1, z * prod(forced)) = 1`.
* The same cascade applies to H2 with cap `e_z` in place of `2` and demands
  from `z^{e_z} + 1`; that screen is not run here.

## Next step for the survivors

For each surviving `z`, the abundance equation separates into a fixed factor
`(1 + z^{-2}) * prod_{forced}(1 + 1/p)` times the seed-funded contribution,
which must equal `2 / (1 + 2^{-a})` times the reciprocal of the fixed factor.
Combining that with the verified large-simple-prime bound (note 1673160:
seed trees with large primes contribute at most
`2 log(2^{a+1}c)/(Y log Y)`) and the coprimality above is the natural route
to bound `a` for each of the eleven.
