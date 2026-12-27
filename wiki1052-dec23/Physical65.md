# Finite extraction of paths of whole payments

A physical edge is labelled by its source and target **before**
any contraction. Its weight is the log of the entire target-prime
part of the source successor, divided by H. A pair of rows has
at most one such edge. A vertex subset is contracted by retaining
all labelled boundary edges separately. Nothing below selects
a fraction of an edge.

## Finite lemma

Let B be a finite set of ordinary rows. Each row has total input
equal to its height and total output at most its height. At each
row v except for a possible exception e choose a single incoming
edge f(v), with ties broken once. Write η_v for the total of
the remaining incoming weights there and η for their sum over
all ordinary nonexceptional rows of B. Suppose

* every row in B has height at least L>η,
* each nonempty subset of B has external input strictly above η.

Trace any edge leaving B backwards, using f at each row, and
stop at e or at an edge entering B. Every chosen parent edge
has weight at least L−η. No row repeats: the set of rows of
a directed loop would have every f internal, so would have
external input at most η. Finiteness therefore forces termination.

If all heights in B are less than 2w, w≤L−η, then traces of
**distinct** exit edges of weight ≥w share no row in B. Indeed
from any row there is at most one labelled outgoing edge of
weight ≥w by total output. Starting at a proposed shared row,
the two forward traces would use the same labelled edges until
the first exit, including that exit. They cannot follow two
different powers of the same target prime since the entire
valuation is one label. Thus they also cannot stop backwards
at the same e or the same entering edge.

For a trace terminating at an entering edge, let its successive
weights be w_0,...,w_d in forward order. It passes through
distinct nonexceptional rows v_1,...,v_d. The unused incoming
log weight is at most η, even for arbitrarily large d.
For each i the row height is w_{i−1}+η_{v_i}, so
w_i≤w_{i−1}+η_{v_i}. Hence

    w_d−η ≤ w_i ≤ w_0+η.

The total log of the physical multipliers on this trace,
divided by H, equals exactly

    w_0−w_d + Σ η_{v_i} + Σ log₂(1+1/X_{v_i})/H.

This uses X_v+1 divided by the full selected payment, including
the binary factors of the successor in the multiplier.

## Applications

For [Layers64](Layers64.md) take B=[l,h), L=l and w=3t/4.
Eventually h<2w and L−η>w. The subset lower bound is l−o(1)
uniformly and η=o(1). The latter is a sum, since the total
weight of *all* small edges to targets above t/2 is controlled
by section 1 item 3 of EntropyGap. If there are two exits to
the high path, they give disjoint traces. At most one can stop
below or at e: each such trace consumes t−o(1) from the lower
cut, either its labelled entering edge or the bundle entering
e from below. These bundles are disjoint since an entering edge
on a nonexceptional trace ends at a nonexceptional row. One
exit instead leaves the lower budget exhausted by the other
high-path inputs. This gives the asserted whole-edge attachment.

For [Matching63](Matching63.md) take the outside rows above a
fixed l in (t/2,t), with no exception. The first part alone
suffices for termination. A traced edge from below l would
cost l−η at an outside target in addition to the already
exhausting inputs at selected targets. Hence the trace reaches
the selected rows. The endpoint comparison in Matching63 then
gives w_0,w_d→t. The displayed inequalities force every internal
height to tend uniformly to t, excluding shared rows between
distinct fixed scales. This application does not assume the
upper bound 2w on the whole outside set.

## Verifying the small-input hypothesis without tracing

For the application in Matching63, fix any positive outside
height threshold l. The ranked list of selected residual inputs
has sizes 1/4,1/8,... and total 1/2 by Fork63. Every substantial
constituent fills its source, since the selected targets have
height at least 1/2−o(1) and each constituent is at most 1/4+o(1).
Thus for any fixed good cut h<1/2 between consecutive dyadic
levels, all entries of the list below h enter the selected set
across the cut, up to o(1). Their geometric sum is the entire
staircase budget. This uses finite sublists followed by a limit
and does not require the entries to be single payments. At cuts
above 1/2 the exhaustion by selected targets is proved in Fork63
before the two expansions. In Zero65 all rows above any fixed
cut greater than 1/2 are already selected.

If an outside row of height ≥l had a second input bounded below,
extract convergent heights and its two largest weights. By
EntropyGap section 1 both substantial inputs must be upward,
filling their sources. Either edge has a strict positive gap
between limiting source and target heights since the other has
positive weight. A fixed good nondyadic cut in that gap would
receive a positive payment to an outside target in addition to
the exhausted budget, impossible. Hence the maximum second
input tends to zero. Only now apply item 3 of EntropyGap to
deduce η=o(1). No paths were used to obtain this deduction.
