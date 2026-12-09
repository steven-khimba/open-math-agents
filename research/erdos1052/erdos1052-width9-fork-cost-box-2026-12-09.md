# The width-nine fork with anchor `3`: an empty box up to cost 135 (2026-12-09)

The two-repeat width-nine case reduces (`width9-anchor-odd-repeats.md`,
`width9-anchor-nonreturning-fork.md`) to the nonreturning fork.  The notes
place the least repeated origin in the two-row anchor `(9,5)` (spare exponent
`delta = 1` at 3) or `(27,7)` (spare exponent `delta = 3` at 3).  So
`p = 3`, and the fork system is

    q^f + 1 = 2^c 3^u (2^d 3^v - 1)(2^d' 3^v' - 1),
    u + v + v' <= delta,   both shifts prime,   q prime,   f prime,

with the daughters `s = 2^d 3^v - 1`, `t = 2^d' 3^v' - 1` distinct from each
other and from the anchor base 3, and the second repeated base `q` distinct
from 3 and from the anchor partner (5 or 7).

## Exhaustive search over the cost parameters

Rather than search over `q`, the search runs over the dyadic costs
`(c, d, d')` of the three rows `q^f`, `s`, `t`, together with the small
exponents `(u, v, v')` constrained by `u + v + v' <= delta`.  For each
choice, `N = 2^c 3^u s t - 1` is computed and tested for being a prime power
`q^f` with `q` prime and `f` prime.

**Result: with `c, d, d' <= 45` and `delta in {1, 3}`, there are 34,650
candidate values of `N` and no valid fork.**  The three spurious hits before
the distinctness filters were `s = 3` (colliding with the anchor base) and
`q = 7` (colliding with the anchor partner).

## What the box covers

`N = q^f <= 2^{c+d+d'} 3^{delta} <= 2^{135} * 27`, so the search covers all
`q^f` up to about `10^42`, and equivalently all forks whose three rows have
total dyadic cost `C_2 = c + d + d' <= 135`.  Since `a + 1` is at least the
total cost of the five fixed rows, this is effectively a complete check of
the fork for binary exponents up to roughly `a ~ 135`.

This is much larger than the earlier box (`q <= 199`, `f <= 19`), because the
cost parameters are the natural coordinates: `s` and `t` are forced to be
`2^d 3^v - 1`, a very restricted family, and `q^f` is then determined.

## Honest scope

The box is `c, d, d' <= 45`, not all costs.  The remaining task for the fork
is to bound `C_2 = c + d + d'` (equivalently the dyadic budget of the three
rows), which is the obstruction identified in
`erdos1052-width9-fork-matveev-obstruction-2026-12-09.md`: Matveev on the
three-logarithm form is vacuous in the unbounded height `log q`.  The
present search shows that no fork exists up to `C_2 = 135`; closing the
sub-case needs `C_2` bounded, not merely searched.
