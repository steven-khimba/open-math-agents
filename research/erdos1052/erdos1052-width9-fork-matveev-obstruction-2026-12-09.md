# The width-nine fork: constraints and the Matveev obstruction (2026-12-09)

Continuation of `erdos1052-width9-fork-three-log-2026-12-09.md`.

## Two exact constraints on the daughters

Verified here exactly (756 + 749 checks, zero violations):

* **(A) Baseline daughter.**  If `s | q + 1` and `f` is an odd prime, then
  `v_s(q^f + 1) = v_s(q + 1) + [s = f]`.  Since the emission contains `s`
  once, this forces `v_s(q + 1) = 1` and `s != f`.
* **(B) Non-baseline daughter.**  If `s | q^f + 1` but `s` does not divide
  `q + 1`, then `ord_s(q) = 2f`, hence `s = 1 mod 2f` and `s >= 2f + 1`.
  Examples found: `(q, f, s) = (5, 3, 7), (5, 5, 521), (5, 7, 29)`.

Constraint (B) sharpens the upper bound on the linear form
`f log q - C_2 log 2 - C_p log p`: instead of `1/4` it is at most

    1/s + 1/t + 1/q^f  <=  2/(2f + 1) + 1/q^f

when both daughters are non-baseline.

## The Matveev step does not close the fork

Matveev's three-logarithm bound for
`Lambda = f log q - C_2 log 2 - C_p log p` (rational, degree one) reads

    log |Lambda|  >  -C_3 (1 + log B) log q * log 2 * log p,

with `B = max(f, C_2, C_p)`.  Combined with `|Lambda| <= 2/f`, a
consequence of the displayed bound, this gives

    log(f/2)  <  C_3 (1 + log B) log q * log 2 * log p.

The right side grows like `log q` (the height of the second repeated base),
so for every fixed `f` the inequality holds for all sufficiently large `q`.
**Matveev therefore bounds `f` in terms of `q`, not uniformly.**  In the
one-repeat star note the analogous step works because the base `p` is
already bounded by `10^13` from the fixed-frontier argument, so the heights
there are bounded constants.  In the fork the *second* repeated base `q` is
unbounded, and it enters as a height.

## What is therefore missing

A bound on the second repeated base `q` in the two-repeat width-nine fixed
set.  The fixed-frontier argument bounds only the *least* repeated base
(`<= 10^13`).  With a bound on `q`, the three-logarithm Matveev estimate
would bound `f`, and the fork would reduce to a finite exact screen of the
kind the one-repeat star note already runs.

An alternative to bounding `q` is an iterated argument like the star's
recurrence over the `b_i`; that has not been attempted for the fork.

## Status

* Constraints (A) and (B) are verified and recorded.
* The single Matveev application on the fork's three-logarithm form is
  vacuous in `q`; this is a negative result, not a proof.
* The bounded enumeration (`q <= 199`, `f <= 19`) found no fork.
* Width nine remains open in the two-repeat case, and in the three-, four-
  and five-repeat cases.
