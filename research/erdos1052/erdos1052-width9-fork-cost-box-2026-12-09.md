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

## Domain of the box

For each tested tuple, `q^f ≤ 2^{135}·27` and `C₂ ≤ 135`. The search
imposed `c,d,d' ≤ 45` separately. Those inequalities omit some tuples
with total cost at most 135. The [later simplex replay](erdos1052-width9-fork-box-270-2026-12-10.md)
covers the complete total-cost domain through 270.

The analytic task remains to bound `C₂ = c+d+d'`, or to exclude the
unbounded fork directly.
