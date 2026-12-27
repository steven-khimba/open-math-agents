# Matching every dyadic return

Work under the assumptions and notation of [Fork63](Fork63.md).
Call the main cycle and the path supplying r the selected rows.
In H units their minimum height is at least 1/2−o(1).
The two lists of remaining inputs and outputs, including the final
appended multiplier, have limiting entries t=1/4,1/8,... once each.

For each fixed t the two entries are **individual payments** up to
o(1), joined by a path of rows of height t+o(1) with negligible
total extra inputs and side outputs. For any fixed finite set
of scales these paths can be taken simultaneously and are disjoint.

## Exhausted cuts

Take any fixed good cut l in (t/2,t). The whole smaller tail of
the input list, totalling t, enters from below the cut up to o(1).
Indeed each entry is at most t/2, each significant constituent
fills its source, and small terms are negligible by section 1
of EntropyGap. Taking finite sublists suffices for the lower bound.
This exhausts the entering cut weight t. Similarly the output tail
of total t goes below l, exhausting the outgoing cut. Here each
significant side payment fills its target and small terms to targets
above l have negligible total.

An entry of size t cannot contain two substantial constituent
payments. Otherwise take l sufficiently close to t so that one
of them also crosses the exhausted cut, using the source or target
property above. Nor can an input entry of size t be made of
vanishing terms. For outputs made of vanishing terms the part
above any fixed small good cut is negligible by the small-input
estimate, and the part below that cut tends uniformly to zero
as the threshold decreases. Thus for each fixed t, the largest
constituent accounts for t+o(1) on both sides.

For good cuts in (1/4,1/2), the entire two lists of total
1/2 each likewise cross in their respective directions. Indeed
all their significant constituents have weight at most 1/4,
and their outside endpoints have that same limiting height.
The staircase value there is 1/2. This supplies the remaining
interval immediately below 1/2.

## Tracing

For any given positive lower height threshold, all rows outside
the selected rows above that threshold have aggregate input
outside their largest parents o(1). Otherwise there is a second
input of positive limiting size by the small-input estimate.
It is upward from a strictly smaller limiting height, crossing
a fixed good cut. At levels below 1/2 the input tails above
already exhaust every such cut by varying t. Between 1/2 and
2 use the exhausted cuts in Fork63. All the exhausting inputs
end at selected rows, a contradiction.

Start at the outside supplier of the individual input of size t.
It has height t+o(1). Follow largest parents backwards above a
fixed good cut in (t/2,t) until reaching a selected row. An exit
below the cut would consume a positive part of the exhausted
input. In detail, let η be the sum of all
nonlargest inputs into outside rows above this fixed cut l.
We proved η=o(1). Every step of the backward trace uses a payment
of weight at least l−η. If a row repeats, the rows on the resulting
loop each have their chosen largest parent inside the loop. Thus
the entire incoming weight from its complement is at most η,
whereas the subset inequality requires at least l−o(1).
The trace is finite since the rows in each example are finite. Thus the
trace starts in forward order with a selected side payment of
limiting size at least t. Its size must equal t. Otherwise it
comes from an entry of strictly greater size, which itself goes
to a target of that greater height. Along the trace a fixed good
cut between these two heights must be crossed downwards by a
payment of weight at least t−o(1). This is impossible since all
downward crossings at that cut are already exhausted by the
smaller outputs directly from the selected rows. The larger
entry here is at most 1/4. The only possible selected outputs
to outside rows of positive weight are those in the output list.

The aggregate extra inputs along the trace are o(1). Since both
endpoint payments have weight t+o(1), balance gives aggregate
side outputs o(1) as well. Explicitly, let w_0,...,w_d be
the successive edge weights including the entering and exiting
payments. At each row w_i≤w_{i−1}+η_i, where η_i is the
weight of its other inputs. The rows are distinct, so Ση_i≤η.
Thus w_d−η≤w_i≤w_0+η for every i and each row height lies
between w_d−η and w_0+2η. The total log of the side multipliers
in H units equals w_0−w_d+Ση_i plus the sum of the row
abundance logs divided by H, which tends to zero since all rows
are above l and there are O(a+1) of them. For two distinct fixed
scales these intervals for the row heights are eventually disjoint,
so even a single shared row or common segment is impossible.
Taking the maximum of the finitely many required thresholds
gives simultaneous disjointness.

## A nested quadratic constraint on the actual payments

For a fixed finite prefix of scales write t_i=2^(−i−1) (i≥1),
r_i for the return payment to the main cycle and z_i for its
matched outgoing payment. Both have log t_i H+o(H). The trace
gives

    I_i z_i = M_i r_i − B_i,

with I_i,B_i odd, M_i even, all positive of log o(H). Here
indices refer to entire paths, not individual rows. Indeed the
products of extra inputs and side multipliers have log o(H) and
the additive numerator is bounded by the product of these two
products times the number of rows.

Start with the exact numerator and denominator V_0=V M/y_d,
W_0=P Q L I of the augmented abundance in Fork63. Add paths
in order of decreasing scale. Set

    V_i=V_{i−1} M_i/z_i,    W_i=W_{i−1} I_i/r_i,    E_i=V_i−W_i.

These are integers without reduction. Each z_i is a separate
physical factor in the initial output product, and each r_i
is a separate factor in the initial input product. Multiplication
by the path abundances gives exactly V_i/W_i. Thus E_i is
positive and odd, and log E_i=o(H) since log W_i=t_i H+o(H)
and all included heights are at least t_i H−o(H). The same
holds for E_0 by Fork63.

Eliminating V_i and z_i yields

    M_i E_i r_i = B_i W_i + B_i E_i + M_i I_i E_{i−1},
    W_{i−1}=r_i W_i/I_i.                                    (1)

Hence each earlier W is an exact quadratic in the next W
with positive rational coefficients of log height o(H) and
zero constant term. In particular every fixed initial segment
of the distinct odd prime powers r_i is given by polynomials
in one integer W_n of degrees 2^(n−i) with rational coefficients
of log height o(H). The coefficients may vary with the example.
This qualification is essential. The equations do not on their
own contradict the prime-power conditions.
