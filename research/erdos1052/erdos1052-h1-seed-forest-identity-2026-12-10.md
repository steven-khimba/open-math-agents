# H1 seed forest: the exact identity, and why abundance gives no extra information (2026-12-10)

## Erratum to the cascade note

`erdos1052-h1-cascade-screen-2026-12-10.md` claimed zero residual capacity
at `z` itself.  Correct values: demand at `z` is `1` for `z = 3` and `0` for
the other ten survivors, so residual capacity at `z` is `1` resp. `2`.
Coprimality of `2^a + 1` holds against the *forced* primes, not against `z`.

## The forest identity

Let `n` be unitary perfect with unique repeated odd prime `z`, exponent 2.
Let `F` be the forced simple closure from the cascade, `G` the remaining
(seed-funded) simple primes, `R ⊆ G` the roots (primes dividing `2^a + 1`),
`S = sum_{q in G} v_2(q+1)`, `V_z = 1 + sum_{p in F} v_2(p+1)`, and
`d0` the demand at `z` from the `z`-row and `F`-rows (`1` for `z=3`, else
`0` for survivors).  Put

* `eps = v_z(2^a + 1)`, `gamma` = total payments to `z` from successors of
  primes in `G`.  The cap at `z` gives `eps + gamma + d0 = 2`.
* Every prime of `2^a + 1` lies in the support of `n`; it cannot lie in `F`
  (residual capacity zero there), so `2^a + 1 = z^eps * prod_{q in R} q`
  with each root occurring to the first power.
* Every prime of `G` has total incoming valuation exactly 1.  Hence the odd
  parts of `q + 1` for `q in G` multiply to
  `z^gamma * prod_{q in G \ R} q`: each non-root appears exactly once, roots
  appear zero times from `G`, and no `F`-prime appears at all.

Therefore the seed abundance factor is

    prod_{q in G} (1 + 1/q) = 2^S * z^gamma / prod_R q
                            = 2^S * z^{eps+gamma} / (2^a + 1).

Dyadic bookkeeping gives `S = a + 1 - V_z`.  Substituting into the total
abundance equation `(1 + 2^{-a}) K_z * (seed factor) = 2` and cancelling
`2^a + 1` gives the purely forced-side condition

    K_z * z^{2 - d0} = 2^{V_z}.        (*)

## (*) holds for every cascade survivor — verified

| `z` | `d0` | `V_z` | `K_z * z^{2-d0}` | `2^{V_z}` |
|---|---|---|---|---|
| 3 | 1 | 2 | 4 | 4 |
| 5 | 0 | 5 | 32 | 32 |
| 11 | 0 | 7 | 128 | 128 |
| 31 | 0 | 11 | 2048 | 2048 |
| 139 | 0 | 15 | 32768 | 32768 |
| 179 | 0 | 16 | 65536 | 65536 |
| 181 | 0 | 15 | 32768 | 32768 |
| 199 | 0 | 16 | 65536 | 65536 |
| 271 | 0 | 17 | 131072 | 131072 |
| 349 | 0 | 18 | 262144 | 262144 |
| 499 | 0 | 19 | 524288 | 524288 |

This is the telescoping of a perfect demand tree: when every demand is
exactly 1, the odd parts of the forced successors multiply to the forced
primes (times `z^{d0}`), leaving only a power of two.  **Consequently the
abundance equation is equivalent to the forest structure itself; it yields
no further constraint.**  (An earlier draft of this analysis incorrectly
concluded a contradiction from `resid_z = 0`; the identity above shows the
correct statement is automaticity.)

## What remains: the `eps`/`gamma` case split

With `resid = 2 - d0`, `eps + gamma = resid`, and `eps = v_z(2^a + 1)` is
constrained by LTE.  Writing `a0 = ord_z(2)/2` when the order is even:

| `z` | `ord_z(2)` | `eps >= 1` condition | `gamma` |
|---|---|---|---|
| 3 | 2 | `a` odd, `eps = 1 + v_3(a) <= 1` forces `v_3(a) = 0` if `gamma = 0` | `1-eps` |
| 5 | 4 | `a = 2 * odd`, `eps = 1 + v_5(a/2) <= 2` | `2-eps` |
| 11 | 10 | `a = 5 * odd` | `2-eps` |
| 139 | 138 | `a = 69 * odd` | `2-eps` |
| 181 | 180 | `a = 90 * odd` (so `a >= 90`) | `2-eps` |
| 199 | 99 (odd) | impossible: `eps = 0` always | `2` |
| 271 | 135 (odd) | impossible: `eps = 0` always | `2` |

(For every survivor `v_z(2^{a0}+1) = 1`, verified directly; the LTE step is
`v_z(2^a+1) = v_z(2^{a0}+1) + v_z(a/a0)` for `a/a0` odd.)

Structural consequences for the seed forest `G`:

* `2^a + 1 = z^eps * prod_{roots} q` is **squarefree away from `z`**, and
  its root primes are exactly the roots of `G`.
* The smallest prime of `G` has odd successor part a power of `z` only
  (its odd factors are smaller-or-equal support primes, and by minimality
  none lies in `G`); in particular if `gamma = 0` it is a Mersenne prime.
* `sum_G v_2(q+1) = a - V_z + 1`, so `|G| <= a - V_z + 1` and every root
  contributes at least 1 to that sum.

No bound on `a` follows yet: `a` is tied to `S` by the dyadic identity, and
the abundance identity is automatic.  The remaining content is the
existence of a successor-closed forest `G` with the prescribed root product
`2^a + 1 = z^eps * prod_R q` — an exponential Diophantine condition on `a`
for each of the seven primes.

## H2 `e = 32` incomplete pairs: trial bound `10^8`

For `e = 32`, `z^e + 1 = Phi_64(z)`, all prime factors `== 1 (mod 64)` or 2.
Trial division by all 180066 such primes up to `10^8` resolves the initial
factorisation for only 4 of the 44 incomplete primes
(`z = 163, 229, 839, 1201`, where `Phi_64(z)` is prime).  The other 40
cofactors are composite 52–99-digit numbers with no prime factor
`<= 10^8`; Pollard/ECM at that size is not feasible here.  They remain
incomplete, not survivors.

## Status

* H1: seven primes remain; abundance is now understood to be automatic
  given the forest, and the open content is the root-product equation
  `2^a + 1 = z^eps * prod_R q` together with successor-closure of `G`.
* H2 `e >= 19`: six exponents fully excluded, `(3,19)` a complete survivor,
  134 incomplete pairs (40 of the `e=32` ones now shown to have no prime
  factor `<= 10^8` in `Phi_64(z)`).
* Leases for H1/H2 still `404`; PR #228887 still open (checked 2026-12-10).
