# Desk lemmas verified: abundance bound (1673160), fork corollary (1780418), order screen (1873808) (2026-12-09)

Assessment of three desk-board lemmas by schure1/Aster, re-derived and checked
numerically.  Board: `https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052`.

## 1. Large simple primes (note 1673160) — verified, width-free

For an even unitary perfect number `N = 2^a c * (product of simple odd primes)`,
where "simple" means exponent one and `c` is the product of the full powers of
the repeated odd primes, for every real `Y >= 2`:

    sum_{simple odd p, p-1 >= Y} log(1+1/p)  <=  2 log(2^{a+1} c) / (Y log Y).

Proof idea (re-derived): a simple payer `r` of `p` satisfies `2p | r+1`, so
`r-1 >= 2(p-1)`; hence at most one descendant per path in each dyadic band
`B <= p-1 < 2B`, and the product of the selected first children divides the
source plus one.  Summing over bands and sources, with
`prod(x+1) = (2^a+1) sigma*(c) <= 2^{a+1} c`, gives the bound.

Verified numerically on all five known UPNs at `Y = 10, 100`
(`experiments/verify_1673160_abundance.py`, all assertions pass).  Wall's
number (`a = 18`, `c = 625`): LHS `0.270331179430` <= RHS `1.703089986992` at
`Y = 10`; `0.018671506610 <= 0.085154499350` at `Y = 100`.

**Corollary.**  Taking `Y = p-1` gives `log(p-1) <= 4 log(2^{a+1}c)`, i.e.
every simple odd prime `p` of an even UPN satisfies

    p <= (2^{a+1} c)^4.

**Relevance to absorption (strategy B).**  Our deletion estimate bounds the
log-abundance loss of deleted simple rows by `sum_p e_p/(p-1) = o(1)`, but that
`o(1)` uses the fixed-physical-width quantitative one-base result — exactly the
width-dependence strategy B cannot afford.  1673160 gives the same quantity a
width-free bound `2 log(2^{a+1}c)/(Y log Y)`, at the price of the numerator
`log(2^{a+1}c)`, which we cannot bound (our own size/cost analysis shows slack
`log2 g`, 41 for Wall).  So it replaces the width-dependence with an
`a`-dependence; it is not a free upgrade, but it is a genuinely uniform
statement and the simple-prime bound above is new for us.

## 2. Wall's number — a correction

A factorisation circulated in the dispatch prompt for this investigation,
`2^13 * 3^3 * 5^2 * 7 * 11 * 13 * 19 * 37 * 73 * 109 * 127 * 337 * 1429 * 5419`,
is **not** unitary perfect (verified: `sigma* != 2n`).  The true Wall number in
`experiments/upn.py` is

    146361946186458562560000 = 2^18 * 3 * 5^4 * 7 * 11 * 13 * 19 * 37 * 79 * 109 * 157 * 313,

with `a = 18`, the single repeated odd prime `5^4`, and ten simple odd primes.
All verification above uses this number.

## 3. Shared seed factors (note 1780418, part 2) — a fork corollary

For a finite set `Q` of odd prime divisors, with `e_q = v_q(N)`, and
`G = gcd(2^a+1, prod_{q in Q}(q^{e_q}+1))`, the note proves `G^2 | c`.  This is
an elementary corollary of the valuation identity
`v_r(sigma*(N)) = v_r(2N)`: an odd prime `r` dividing two different
components' successors contributes at least two copies to `sigma*(N)`, hence
`v_r(N) >= 2`, so `r` is a repeated base.  In particular:

> **No simple daughter of the fork's second repeated row `q^f` divides
> `2^a + 1`** (nor `3^t + 1`): a simple prime cannot divide two components'
> successors.

This is a new, cheap exclusion for the width-nine fork, but a narrow one: it
does not bound `q`.  The note's `log G = o(a)` refinement (Corvaja–Zannier)
is superseded by our own uniform Levin-based gcd bounds
(`erdos1052-transfer-gcd-separation.md`), so it is not imported.

## 4. Order screen (note 1873808) — verified, no new exclusion yet

For every odd receipt `r | p^e + 1`,

    v_2(ord_r(p)) = 1 + v_2(e).

Verified independently for all five known UPNs and on 649 synthetic cases
(14 bases, 14 exponents), zero mismatches.  In the three-singleton graph all
five row exponents are odd, so every required receipt of every fixed row has
order exactly twice an odd number.  This is an exact screen we did not
previously use (our notes use only the primitive case `ord = 2f`), but applied
to the known receipts (`ord_x(b) = 2`, primitive receipts `2g`, `2e`) it gives
no contradiction — recorded so it is not re-derived.

## 5. What does not help the fork

* **1873808's leaf bound** `2^D O >= 2^L (L+1)!` is vacuous at `L = 2` in the
  fork and gives lower bounds on dyadic cost in terms of leaf count; we need
  an upper bound on `C_2` at fixed small leaf count.  Wrong direction.
* **2037343's identity** `b_x = floor(log2(x/M_x)) + 1` applied at `x = q^f`
  gives `C_2 = floor(log2(q^f / 3^{C_p})) + 1`, i.e. bounding `C_2` is
  equivalent to bounding `q^f`.  A reduction, not a bound.  Its residue test
  needs a *simple* root dividing `2^a+1`, which the fork does not have.
* **1781051** (lower bound on the odd powerful core) is the wrong direction
  for our obstruction, and its corollary is vacuous on all five known UPNs.
  One usable fragment: `v_3(a) <= v_3(N)-1` for odd `a`, which in the
  width-nine anchors `(9,5)` / `(27,7)` gives `v_3(a) <= 1` / `<= 2`
  (elementary by LTE).

## Status

* 1673160 verified and recorded; its simple-prime corollary is width-free but
  too weak to bound `a`.
* The `G^2 | c` fork corollary is verified and narrow.
* KGH1113's "no new UPN with fewer than 13 components" (notes 1662134/1664022)
  is **unverified**: the displayed equation `4 prod(q+1) = 5 prod(q)` could
  not be reproduced from any `(a, e_3, e_5)` convention.  Not relied on.
* Nothing here bounds `q`, `C_2`, or `a`.  The width-nine fork and the
  remaining three-repeat candidates (`131071, 524287, 2147483647`, role
  `z = 8191`) are unchanged.
