# Strategy B: the absorption mechanism (2026-12-09)

First concrete step on strategy B of
`erdos1052-strategy-analysis-2026-12-09.md`: extract the absorption
mechanism that already reduces the effective width in the notes, and state
what a general lemma would have to say.

## The mechanism as it is used

At a fixed residual width, pass to a subsequence on which every residual row
and every base is either fixed or tends to infinity.  Let `S` be the fixed
rows.

1. **Closedness.**  A successor of a fixed row has no growing odd recipient
   eventually, so `S` is closed
   (`erdos1052-width9-fixed-frontier.md`).
2. **Deletion.**  Remove the simple binary rows that supply any growing
   repeated base, together with their simple ancestors towards the seed.
   The deletion estimate shows the loss of log abundance tends to zero at
   every fixed width, so the retained forest approaches `2 / A_S` from
   below, where `A_S = prod_{x in S} (1 + 1/x)`
   (`erdos1052-width6-transfer-bound.md`).
3. **Absorption.**  A fixed simple row lying outside the downstream closure
   of the fixed repeated bases can be *absorbed into the retained forest*:
   it is added to the forest, and it supplies neither the core nor the old
   forest, because a simple row of the core is downstream of a repeated base
   (so its unique supplier is in the core) while a simple row of the old
   forest keeps its original supplier in the binary group.  The enlarged
   forest then approaches the core target from below with the remaining
   receiving capacities at its repeated bases
   (`erdos1052-width9-fixed-frontier.md`, following
   `erdos1052-width6-transfer-bound.md#extending-the-anchor-exclusion-past-two-fixed-rows`).
4. **Consequence at width nine.**  If the union of the downstream closures
   of the fixed repeated bases does not contain all five fixed rows, the
   missing rows are simple and get absorbed, leaving a core of at most four
   rows, to which the existing exclusions apply.

So absorption converts "fixed rows outside the repeated bases' downstream
closure" into "rows that can be deleted from the core", which is exactly a
reduction of the effective width.

## What a general lemma would need to say

A width-independent version would be:

> **Absorption lemma (conjectural form).**  Let `n_j` be unitary perfect
> numbers with unbounded binary transfer, and let `S` be the set of rows
> that stay bounded along a subsequence.  Then every simple row of `S`
> outside the downstream closure of the repeated rows of `S` can be removed
> from `S` without changing the retained forest's limiting target, so the
> transfer is already carried by the core
> `S' =` downstream closure of the repeated rows of `S`.

If that held, then any unbounded-transfer family would have a core whose
rows are all downstream of repeated rows, and the fixed-set exclusions
(which are proved for cores of at most eight rows) would apply once the
core size is bounded.  The remaining task would be to bound the size of that
core, i.e. to show that the downstream closure of the repeated rows cannot
grow with the width.

## Where the difficulty lies

The absorption step needs three things at once:

* the absorbed row is *fixed* (otherwise it can have growing recipients);
* the retained forest's loss of log abundance tends to zero (the deletion
  estimate, proved at every fixed width);
* the receiving capacities at the repeated bases are the exponents minus
  the supply from the core, which must stay non-negative.

At a fixed width these are available.  In a family of growing width, the
third condition is where the argument loses control: a growing number of
rows can keep supplying a fixed repeated base, so its capacity is not
bounded by the core alone.  That is the same obstruction as in the
two-repeated-primes work: a fixed small receiver with growing supply.

## Status

No new theorem is proved here.  The mechanism is extracted from the existing
notes, the conjectural general form is stated, and the obstruction is
identified.  The width-eight closure and the width-nine reductions in the
notes are the existing instances of the mechanism.
