# What remains at residual width nine (2026-12-09)

Width nine is the first width above the closed range (widths `<= 8` are
closed).  This note records the exact remaining cases, as read from the
notes, and the first sub-case to attack.

## The reduction

`erdos1052-width9-fixed-frontier.md`: at any fixed width an unbounded-transfer
family has, after passing to a subsequence, at least five fixed rows and at
least four growing rows.  At width nine that means **exactly five fixed rows
and four growing rows**, and every fixed simple row must descend from a fixed
repeated row.  Absorption (strategy B) reduces the fixed set to the
downstream closure of its repeated rows, so a five-row fixed set whose rows
are not all downstream of repeated rows is already excluded by the
four-fixed-row results.

So the remaining cases are the fixed sets of five rows by number of repeated
rows.

## One repeated row: closed

`erdos1052-width9-one-repeat-star.md` reduces the four-child star to

* `p` in `{5, 13, 61, 16381, 1048573}`,
* `e = 1 mod 4`,
* exactly one returning child and exactly one baseline child,

and bounds `e < 2^260` by a Matveev estimate.  Its exact exponent screen
(`counts == [(8, 2640, 1856), (35, 5775, 2345), (63, 2835, 693),
(61, 549, 61)]`, verified to pass in the width-nine audit) closes the case:

* in the exact branch the assertion `n != 1 or e < 3 or e % 2 == 0` leaves
  only `e = 1` once `e = 1 mod 4` is imposed, and a repeated row needs
  `e >= 2`;
* in the lifted branch `e is None or e < 3 or e >= bound` leaves only
  `e = 1` below the Matveev bound.

So the one-repeat width-nine case is excluded.

## What is left

| fixed repeated rows | current state |
|---|---|
| 1 | excluded (above) |
| 2 | The least-origin-does-not-reach-other branch is exhausted by the existing closure reductions and the [all-cost nonreturning fork exclusion](erdos1052-width9-fork-two-sided-log-bound-2026-12-10.md). The case where the least origin reaches the other remains open. |
| 3 | reduced: the all-high three-singleton graph has its singleton Mersenne bases constrained (`width9-three-singleton-arithmetic.md`) |
| 4 | reduced: with four repeats and one simple row there is no three-row terminal component (`width9-many-repeats.md`) |
| 5 | reduced: with five fixed repeats the supply graph is strongly connected (`width9-many-repeats.md`) |

`width9-two-three-repeats.md` also establishes, by exact deficit and forest
checks, that **`C_S >= 11` for any surviving width-nine fixed set**, so at
least one of the five fixed rows is high (dyadic cost at least two).

## A structural consequence

A row of dyadic cost at least two is, by the parity rule
(`Erdos1052LayerPrimeCost.lean` and the general constraints G2 in
`erdos1052-h2-h3-cost-constraints-2026-12-09.md`), a component with **odd
exponent and base `3 mod 4`**.  Hence every surviving width-nine fixed set
contains such a component, and its supply into any prime `P` dividing
`p + 1` is bounded by `v_P(p + 1) + v_P(e)` (the borrowed LTE lemma).  This
is the same structure that constrains the `R49.H3` leaves, so the width-nine
work and strategy A share a tool.

## Two-repeat frontier

The existing reductions for the case where the least origin cannot reach
the other leave the odd nonreturning fork above the `(9,5)` or `(27,7)`
anchor. The [all-cost exclusion](erdos1052-width9-fork-two-sided-log-bound-2026-12-10.md)
now closes that fork. The remaining two-repeat case is the one in which
the least origin reaches the other.

## Status

Width nine is **not** closed.  One of its five cases is excluded; the other
four are reduced but open.
