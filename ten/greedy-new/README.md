# Reverse-greedy counterexample

## Result

The proposed universal rule

> repeatedly delete the prime-power row leaving the smallest current defect

is false for deficient sets of odd prime powers with distinct prime bases.
The smallest counterexample found by the exhaustive screen in
`find_counterexample.py` is

    (7, 41, 81) = (7, 41, 3^4).

All three bases are distinct.  Its reduced half-abundances and defects are

| subset | half-abundance | defect |
|---|---:|---:|
| empty | 1/2 | 1 |
| 7 | 4/7 | 3 |
| 41 | 21/41 | 20 |
| 81 | 41/81 | 40 |
| 7,41 | 24/41 | 17 |
| 7,81 | 328/567 | 239 |
| 41,81 | 14/27 | 13 |
| 7,41,81 | 16/27 | 11 |

At the full state the raw rule keeps `(41,81)`, because its defect 13 is
smaller than 17 and 239.  It then keeps `(41)`.  Thus the corresponding
forward order is `(41,81,7)` and has peak defect 20.  The order
`(7,41,81)` has peak defect 17, which exhaustive enumeration of all six
orders proves optimal.

The script exhaustively checks all 190,864 deficient triples of odd prime
powers below 500 having distinct prime bases.  This is the only failure in
that finite domain.  It also asserts every displayed rational and path cost.
Run it with

    python3 ten/greedy-new/find_counterexample.py

## Exact characterisation at three rows

For three rows `x,y,z`, put

    H({u,v}) = max(d({u,v}), min(d({u}), d({v}))).

The optimum is exactly

    max(d({x,y,z}), min(H({x,y}), H({x,z}), H({y,z}))).

This follows immediately by conditioning on the first reverse deletion.
Raw reverse-greedy instead minimises only the first argument `d({u,v})`.
If `P_g` is the minimum-defect pair selected by its tie-break, a three-row
failure occurs exactly when

    max(d({x,y,z}), H(P_g))
      > max(d({x,y,z}), min_P H(P)).

In the counterexample, raw greedy chooses `(41,81)` with `H=20`, while
`(7,41)` has `H=17`.

One-step terminal lookahead, choosing the pair that minimises `H`, is an
exact corrected rule for every three-row state.  For arbitrary rank the
exact correction is the Bellman score already used in `ten/02_order.py`,

    M(S) = max(d(S), min_{x in S} M(S minus x)).

No proof was found that a fixed lookahead depth is exact or gives a uniform
approximation at arbitrary rank.  Separate exploratory checks found no
two-step-lookahead failure in 216,138 initial exhaustive rank-four cases or
in 120,000 random distinct-base prime-power sets of ranks five through
eight.  Those checks are evidence only and are not included as a theorem.

## Scope

This refutes any proof based only on these conditions: odd prime-power rows,
distinct prime bases, and half-abundance below one at every subset.  The
triple is not itself the odd part of a unitary perfect number.  Therefore it
does not refute the narrower statement that raw reverse-greedy is optimal
for every complete unitary-perfect factorisation.  Any proof of that narrower
statement must use a global completion or balance property absent here.

The failure is caused by cancellation.  Since `81+1=2*41`, the pair
`(41,81)` reduces to `14/27` and has deceptively small current defect 13,
while its best singleton predecessor already has defect 20.  Current defect
alone therefore does not have the exchange property required by the proposed
greedy proof.

More precisely, if the current reduced half-abundance is `A/O`, `d=O-A`,
and row `x` is deleted, direct cancellation gives

    d(S minus x) = (O + x*d) / H_x,
    H_x = gcd(x,O) gcd(A,x+1).

At `A/O=16/27`, deletion of 7 has `H_7=8` and leaves defect 13, deletion
of 41 has `H_41=2` and leaves defect 239, while deletion of 81 has
`H_81=54` and leaves defect 17.  The locally largest cancellation therefore
need not select the predecessor with the smallest eventual peak.
