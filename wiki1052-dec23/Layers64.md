# A physical return at every dyadic level

Suppose A/a→∞ and E/A→2 in [Entropy](Entropy.md). Use only
section 1 of [EntropyGap](EntropyGap.md). In units H=A/2 fix
t=1,1/2,1/4,... . The staircase values immediately above and
below t are 2t and t.

For t<1 choose a good cut g tending to 2t from below slowly
enough that its entering weight tends to 2t. Contract **all**
rows at or above g into one vertex, deleting loops but retaining
separate physical payments across the boundary. Call it the core.
Its incoming and outgoing weights both tend to 2t by balance.
At t=1 use the actual peak row alone as core. All remaining
row heights below the core are at most 2t.

## The path with a contracted core

At any fixed good h in (t,2t), keep the core and the other
rows at or above h, retaining individual internal edges of
weight >t. Eventually they form one directed path.

Every nonvanishing internal edge has weight at least h−o(1)
in the sense that any subsequence bounded away from zero has
liminf at least h. Indeed it fills the lower endpoint
asymptotically, including a boundary edge of the core since its
exterior endpoint is lower. Discarded internal edges therefore
have vanishing total by the small-input estimate. Every vertex
including the core has incoming and outgoing capacity at most
2t+o(1), so both degrees are at most one. Two components would
consume at least 2h−o(1) from below, impossible. Here apply the
subset bound to actual rows, expanding the core when it belongs
to a component.

There is an entering edge of weight ≥t−o(1), since at most
t+o(1) comes from below a fixed good cut just below t, and
any substantial input from the intervening band fills its source.
Use the small-input bound and then let that fixed cut approach t.
Such an edge cannot coexist with an internal retained input
at the same target. This rules out a cycle. For the same core,
higher good cuts thus give contiguous subpaths.

## Exact attachment through the band

Take h down to t diagonally and a good cut l up to t from
below. Write ε=h−t. For each fixed pair first take examples
sufficiently far along the sequence so that

* t−l<ε/8, both cut weights are within ε/16 of their limits,
  and core capacity errors are less than ε/16,
* each retained edge is at least h−ε/8, and every edge
  between the band [l,h) and the path of weight ≥t/4
  has weight at least l−ε/8.

These bounds follow from the preceding fixed-cut argument and
the endpoint filling property, by choosing l after h and before
the example. Thus a substantial band-to-path payment can land
only at the start of the path, and a substantial payment from
the path into the band can originate only at its end. In fact
the two lower bounds sum to more than the maximum capacity.
Any band-to-path or path-to-band payments below t/4 together
are negligible since even along the diagonal their positive
limits would have to be at least t.

There are one or two substantial band payments to the path,
each of weight t+o(1). The total entering weight is 2t+o(1)
and at most t+o(1) comes from below l. For this and subsequent
finite choices pass to subsequences if necessary.

Choose the band row with largest second input as exceptional if
that maximum has positive limit, otherwise none. A positive second
input forces all substantial inputs there to be upward and to
come from strictly below t in the limit. The small-input bound
then shows this row consumes t−o(1) from below l. Hence there
is at most one exception. At the remaining band rows the sum η
of inputs other than their chosen largest parents tends to zero
by the small-input bound.

Trace each band supplier backwards by these largest parents
until reaching the exception, an exit below l or the path.
Every traced edge weighs at least l−η. A loop would take at
most η from outside the loop, yet at least l−o(1) by the
subset bound. Hence the trace stops. With one band payment,
the other input to the path already uses t−o(1) from below l,
so a lower exit or exception is impossible. With two, if
neither reaches the path, both must terminate at the same
exception or the same exit edge since each termination uses
the full lower budget. They then diverge somewhere in forward
order, possibly with one paying the path while the other
continues. Two payments of weight t−o(1) are impossible from
a band row of height t+o(1).

Consequently a simple chain runs from the path end through
band rows to its start. The chain's aggregate extra inputs
are at most η and the log of its aggregate side multipliers
is o(H), by telescoping the endpoint payments of weight t+o(1)
and the negligible abundance excess. This proves an actual
cycle in the contracted graph. At t=1 it is a physical cycle.
For smaller t, deleting the core from that cycle gives a
physical path from one core output to one core input. No
internal connection between their particular endpoints within
the core is presumed.

## Exact budgets

Let z be the selected output from the core, r its selected
input, and write s,u for their limiting weights. Both belong
to [t,2t]. The path outside the core has successive equations
U_i d_i+1=c_i d_{i+1}, starting at z and ending at r. Write
I=∏U_i and M=∏c_i. Then

    log I/H → u−t,        log M/H → s−t.                     (1)

Indeed the residual input of the entire contracted cycle is
t+o(1): the rows above h take 2t+o(1) from below, one selected
band payment subtracts t+o(1), the discarded internal edges
weigh o(1), and the band chain contributes o(1) secondary
input. The core accounts for 2t−u+o(1) of this residual input.
This proves the first formula and telescoping proves the second.

Divide the exterior path at its band portion. From core to band,
the initial and final weights differ by s−t+o(1), so this
portion alone uses at least s−t−o(1) of side multipliers.
Thus the rest has negligible side multipliers and the descending
portion has negligible extra inputs. This is an aggregate statement,
without an assumption of exact monotonicity of consecutive heights.

All choices for finitely many levels can be made simultaneously
by taking each upper level's l as the next level's g and choosing
the fixed cuts from top to bottom before taking the diagonal.

## The exact integer row represented by the core

Write W for the product of the payments entering the core,
including from the binary source. Write V for all successor
factors leaving the core, including powers of two. Use physical
products before any rational reduction. Then V=W+T with positive
odd T of log o(H). Indeed V/W is the product of the core
abundances, the minimum core height is ≥2t−o(1), and W has
height 2t+o(1). For the singleton top core T=1.

Compose the exterior path equations as I z+B=M r. Put

    V'=V M/z,      W'=W I/r,       T'=V'−W'.

These are integers since z divides V and r divides W.
By (1) both displayed products have height t+o(1), and their
ratio is the abundance of the core with the exterior path added.
Since the minimum row height is ≥t−o(1), T' is positive odd
with log o(H). This works even if additional internal payments
were not cancelled. In fact their product divides T', so it
has log o(H). Direct elimination gives

    T' r=I T+(V/z) B,     T' z=M T+(W/r) B.                  (2)

In particular log B/H→s+u−2t, since I T has height u−t and
V/z has height 2t−s. The identity holds for paths with multiple
substantial drops and increases.
