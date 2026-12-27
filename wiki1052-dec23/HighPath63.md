# The upper rows form one path

Assume only A/a→∞ and E/A→2 and use section 1 of
[EntropyGap](EntropyGap.md). Measure heights and weights in H=A/2
units. For every fixed good cut h in (1,2), keep the rows of height
at least h and only their internal payments of weight >1.

**Eventually this is one directed path covering all those rows.**
It can be a singleton. The same holds simultaneously for any fixed
finite family of good cuts. In particular every higher such path
is a contiguous subpath of the lower one.

## Proof

At most one retained edge enters each vertex and at most one leaves,
since the maximum height is two. All discarded internal edges
together weigh o(1). Indeed a positive limiting upward one would
have to fill a source of height at least h, while a downward one
would have to fill a target of height at least h. Thus their maximum
tends to zero and the small-input bound applies.

Each weak component takes at least h−o(1) from outside itself by
the subset inequality. Two components would therefore take at
least 2h−o(1) from below the cut, exceeding its budget 2+o(1).
So the retained graph is one path or one cycle.

There is an entering edge of weight at least 1−o(1). Indeed at
a fixed good cut l just below 1 at most 1+o(1) can come from
below l, so at least 1−o(1) must come from [l,h). The small-input
bound gives a substantial edge from this band. It fills its source
in the limit. Taking l arbitrarily close to 1 proves the assertion
about the maximum. Its target cannot receive a retained internal
edge, since every such edge has weight at least h−o(1) uniformly
by the same filling property. Hence the cycle alternative is
impossible. Contiguity follows from taking induced subgraphs.

## A direct half-height reversal is impossible

Suppose along a subsequence a row of height tending to 2 sends
weight tending to 1 to a row of height tending to 1, which in
turn sends weight tending to 1 to a row of limiting height s>1.
Choose a fixed good h between 1 and s. In the high path the
first of these rows must be the end and the last must be the
start, by the height budget. Together with the middle row they
give a simple physical cycle, including the case of a singleton
high path.

The total log of nonclosing side multipliers on this cycle is
o(H). For the middle row this follows by its heights. For the
high path, there can be no fixed positive drop between consecutive
rows. Otherwise a fixed higher good cut strictly within the drop
separates the row before the drop from the path end of limiting
height 2, contradicting contiguity. Every retained edge thus
has weight equal to its source height up to o(1) uniformly,
using the filling property in both directions. Every side payment
before the end is individually negligible. The sum to targets
above an arbitrarily small fixed good cut is o(1) by the small-input
bound. The sum below it is at most twice that cut height plus o(1)
by balance and the staircase. The total binary loss is o(1).
This proves the assertion about the multipliers.

All four conditions of [Exclude63](Exclude63.md) now follow,
a contradiction. The same proof allows an intervening simple
chain of rows of height tending uniformly to 1 whose endpoint
payments tend to 1 and whose total side outputs are negligible.
This still leaves a descent with substantial intermediate splits,
or a half-height path which does not rise by a single fixed gap.

## The end of the upper path must fall below the peak by a fixed amount

Take good cuts h→1 from above and l→1 from below diagonally
slowly so both cut weights tend to their staircase values 2
and 1, and the path theorem holds for h. We claim the end row
of this path cannot tend to height 2 even along a subsequence.

Suppose it does. As before, a fixed positive height drop along
the path would disconnect a fixed higher good cut between the
limiting heights. Its induced high path is contiguous also in
the moving path, since the retained-edge rule is the same.
Thus every internal path edge fills its source uniformly up
to o(1), and the previous small-output argument gives aggregate
side output o(1) from all rows except the end.

Call the rows of height in [l,h) the band. Their heights tend
uniformly to 1. Every substantial payment from the band into
the path has weight tending to 1. By the small-input bound,
there are either one or two such payments accounting for the
band contribution up to o(1), after extraction. There must be
at least one since at most 1+o(1) enters from below l.

Trace the band suppliers backwards using their largest parents
while in the band. A band row with two substantial inputs takes
1−o(1) from below l, because all substantial inputs are upward,
fill their sources, and are bounded away from 1. Thus there is
at most one such exceptional row (choose the maximal second
input and extract). Elsewhere in the band the aggregate inputs
outside the chosen parents are o(1) by the small-input estimate.
Stop at the exceptional row, an exit below l or the path.
Loops are impossible by the same subset bound as in Matching63.

With one band payment the rest of the entering path weight
already uses the entire lower cut, so only a path parent can
terminate the trace. With two, if neither trace meets the path,
both must terminate at the same exception or same exit edge,
since each such termination uses 1−o(1) of the lower cut.
They cannot diverge in forward order since each traced edge
carries 1−o(1) and a band row has height 1+o(1). Thus at
least one trace reaches the path. Only the end can supply
it since all other side outputs are negligible.

Follow this trace forward from the end and then the path from
its landing point back to the end. The first band row receives
a payment of weight tending to 1 and has height tending to 1.
The band segment has total side multipliers of log o(H) by
telescoping, since its aggregate secondary inputs are negligible
and both endpoint payments have weight 1+o(1). The path segment
has the same side bound except for the end. This is precisely
the cycle excluded in Exclude63.

Consequently any equality sequence must admit a substantial
drop within the upper path. Indeed the peak belongs to the path,
and if every drop tended uniformly to zero, every edge would
fill its source up to o(1). The aggregate side-output argument
would again give o(1) total loss along the path and the end
would tend to 2. Thus some retained edge has a fixed positive
height drop, with target still at least 1−o(1).
