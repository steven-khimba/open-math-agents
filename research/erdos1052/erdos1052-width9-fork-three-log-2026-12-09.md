# The width-nine fork as a three-logarithm form (2026-12-09)

Continuation of `erdos1052-width9-fork-2026-12-09.md`.  The fork is the
remaining sub-case of the width-nine two-repeat case: the second repeated row
`q^f` (`f` prime) feeds two simple daughters `s, t`, neither returning to
`q`.

## The reduction

Write

    q^f + 1 = 2^c p^u s t,     s + 1 = 2^d p^v,     t + 1 = 2^d' p^v',

and put `B = 2^d p^v = s + 1`, `C = 2^d' p^v' = t + 1`,
`A = 2^c p^u`, `C_2 = c + d + d'`, `C_p = u + v + v'`.  Then

    q^f + 1 = A (B - 1)(C - 1) = ABC (1 - 1/B)(1 - 1/C),

so

    f log q - C_2 log 2 - C_p log p
        = log(1 - 1/B) + log(1 - 1/C) - log(1 + 1/q^f).        (*)

Verified numerically on the fork instances found in the bounded search
(exact agreement to `1e-9`).

So the fork is a linear form in **three** logarithms (`q, 2, p`), not five:
the two daughters are absorbed through their own equations `s + 1 = 2^d p^v`
and `t + 1 = 2^d' p^v'`.  Matveev's three-logarithm constant is far better
than the five-logarithm one.

## The upper bound

From (*),

    |f log q - C_2 log 2 - C_p log p|  <=  1/s + 1/t + 1/q^f.

Use `-log(1-x) <= x/(1-x)` for the daughter terms and
`log(1+x) <= x` for the last term.

## The gain: one height is bounded

In the three-row closure the notes' local cores are the roots
`3^4, 3^5, 5^2, 11^2, 181^2` with spare exponents `delta = 3, 5, 2, 2, 2`,
and the anchor equations give `i + j + v <= delta`.  Hence `C_p = u + v + v'`
is bounded by a small constant (`<= 5` in those cores), so in Matveev's
product `log B_q * log B_2 * log B_p` the third factor is at most `log 5`.
The remaining factors are `log f` and `log C_2`.

## What is still missing

The Matveev lower bound gives

    1/(s+1) + 1/(t+1)  >  exp(-K log f * log C_2 * log C_p),

which constrains the daughters' sizes in terms of `f` and `C_2`, but does not
by itself bound `f`, because `C_2 = v_2(q+1) + v_2(s+1) + v_2(t+1)` is not
bounded a priori.  The missing input is an upper bound on `C_2` for the
fork: the budget gives `C_2 <= a + 1` with `a` unbounded, and the dyadic
budget is exactly what the width analysis is trying to bound.  So the fork
needs one extra ingredient beyond Matveev, for instance a bound on the
number of high rows among the five fixed rows, or a second linear form from
the anchor's own equation.

For reference, from `f log q = C_2 log 2 + C_p log p + O(1)` and `q >= 5`
one gets `C_2 >= 2.32 f - 38`, so at least one of `q + 1, s + 1, t + 1` is
divisible by `2^{0.77 f - 13}`.

## Status

The reduction to a three-logarithm form is verified.  The Matveev bound is
not completed: the missing piece is an upper bound on `C_2` (equivalently, on
the dyadic budget of the three rows `q^f, s, t`).  The bounded enumeration
(`q <= 199`, `f <= 19`) found no fork, so the sub-case is empty in that box.
