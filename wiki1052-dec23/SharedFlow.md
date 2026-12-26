# A global payment bound surviving arbitrary odd cycle cancellation

Let n be unitary perfect. Write X_q=q^ν_q(n), a=ν₂(n), t=log log a,
v the odd part of a and G=Σ_{d|v}(φ(d)/d)√(d/v). All logs are
binary. Draw the full prime payments of X_q+1. Select any paths
from 2 back to 2 with nonempty odd interiors, distinct throughout
and across interiors. Write h for the last binary valuation and
J for the sum of logs of full interior powers divided by their
incoming path payments. Put

    P = a+1−Σh+J,     A = G√(at).

This uses just **one** copy of J. Call an odd prime simple if it
occurs once in n. Choose 0<ε<1 and 0<δ<1/2 fixed. Put

    Y = 2^((log a)^(1−ε/4)),     Z₀ = √a/(log a)^2.

At each odd target erase up to floor(a^(1/2−δ)) incoming payments
of arbitrary size for counting purposes. We may erase the largest.
Define F to count the remaining odd payments, in log bits, from
the last vertices of selected all-simple paths to primes q≤Y.
Require the last vertex to exceed Z₀. Also exclude targets on an
arbitrary list T. Erasure does not change the underlying graph.

## Results

For fixed c>1 and |T|≤t^(c²/(c²−1)),

    P + (c²−1) F/2 ≥ (c−o(1)) A.                                (1)

For T empty there is a uniform range 1≤c²≤(log a)^(1−ε),

    P + (c²−1) F/2 ≥ (1−o(1)) c G √(a (t−log(c²))).             (2)

Also P≥(2/√3−o(1))A. No upper hypothesis on P or n is used.
For example (1) at c=√3 gives P+F≥(√3−o(1))A even after
discarding t^(3/2) targets and the indicated inputs at every
other target. If P≤CA, C≥1 fixed, take c=2C. Then

    F ≥ (2C/(4C²−1)−o(1)) A

even after deleting t^(4C²/(4C²−1)) targets. For T empty, if
P/A→b finite, optimising at c=b+√(b²−1) gives

    liminf F/A ≥ b−√(b²−1).

Each payment in F occurs just once. Even after cancelling **any
collection of circulations on the odd graph** the following hold.

* At every base cutoff Y≤R≤Z₀ the residual odd payments from bases
  ≤R to larger bases have weight ≥F−O(Z₀).
* Let H be the sum of binary valuations at odd vertices outside
  all selected interiors with base >Z₀. Then H+J≥F−O(Z₀).
* In any complete decomposition after removing odd circulations,
  at least F−O(Z₀) bits travel on distinct portions of flow from
  2 through a counted payment to a final binary supplier of base
  >Z₀. At least F−J−O(Z₀) bits finish outside the selected paths.

Thus F in (1) or (2) may be replaced by any one of these upper
budgets, including the minimum over cutoffs and cancellations.
These are alternate measurements of the same flow. They cannot
be added as independent supplies.

## Why shared components cannot erase the payments

Give an odd edge its log weight. At each odd vertex x the total
incoming weight exceeds the odd outgoing weight by

    ν₂(X_x+1)−log(1+1/X_x)>0.

Send this difference to a sink, using 2 as source. This gives
ordinary conserved real flow, with the sink weight at a vertex
bounded by its actual binary valuation. Subtracting odd circulations
preserves the balances. No edge counted by F belongs to an odd
cycle, since the supplier and all its predecessors on the chosen
path are simple and have just one incoming edge, back to 2.

For any odd q, ν₂(X_q+1)≤ν₂(q+1) by parity and factorisation.
The sum for q≤Z₀ is O(Z₀) by counting multiples of each power
of two among the integers up to Z₀+1. Across the first cut every
counted edge enters, so conservation gives the first assertion.
For the second, a counted edge entering a selected interior is
an extra input. If it enters the complement, any subsequent
entry into a selected path is also an extra input. The entering
edges of both types together have weight at most J. Alternatively
decompose the remaining flow into source-to-sink paths and cycles
by repeatedly subtracting a minimum edge weight. No odd walk
after a counted edge can reach another counted supplier, by the
same unique-predecessor property. Thus tagged portions of flow
are disjoint, even if they later follow identical routes. The
sink capacity below Z₀ and the first re-entry charge give both
remaining assertions. As c Z₀=o(G√(a(t−log(c²)))) throughout
(2), substituting the budgets does not change the estimates.

## Charging first bits with one copy of the input cost

Use the shortened payments of [DoubleLabels](DoubleLabels.md),
in group d|v with Z=ad/v and η=φ(d)/d. Retain d/v≥a^(−γ),
γ=min(δ,1/20). Write X for the shortened first payment, j for
the path's extra input log after shortening, l for its remaining
output log after removing edges and final binary payment, D=j+l.
Let U_d count unused shortened first bits. Then

    U_d+Σ log X ≥ η Z−O(log a),      Σ_d (U_d+Σ l) ≤ P+O(log a).

Indeed the cost inequality in DivisorReturns includes j on the
left and 2J on the right, and Σj≥J over all groups. Also Σj≤J+log a
and J≤P. Omitted groups contribute o(1) to G.

In (1) put m=t and in (2) put m=t−log(c²). Write
κ=c√(m/Z), L=log Y. Uniformly c²m=o(L). From path compression
log X≤h+D, and h≤4(D+2) or h²≤14Z(D+2). Thus for D>L,

    κ log X ≪ (κ + c√(m/L))D = o(1)D.

This can be charged to l plus o(1)j. This step is what allows
the removal of the second J. For D≤L, h=O(√(ZL)). Discard
paths meeting any base ≤8·2^L. By disjointness the cost in
first bits is O(2^L√(ZL))=o(ηZ). Now j=0, since any extra
input including a shortened factor contains a base on its path.

If D≥κh we have l≥(1−o(1))κ log X directly. Otherwise D≥1
(the sole zero case X=3 is not in these groups), h>1/κ and
h=O(c√(Zm)), D=O(c²m). The square spacing argument of
[SimplePaths](SimplePaths.md) removes O(2^L log a) more paths
to leave just simple interiors. Its lower h threshold holds since
1/κ dominates L. All last bases exceed Z₀ since they are at least
2^h−1. At most Y a^(1/2−δ) paths per group lose an odd terminal
payment to the erasures, costing o(ηZ) first bits by the choice
of γ. All other terminal payments are to primes ≤Y.

## The terminal count

Write u for the final odd cofactor, y=log u, z for its log part
outside T and x=D−y. On remaining paths z contributes in full
to F. By the two roundings in DoubleLabels,

    h²/Z ≤ 2x+y+1+o(1).

The rounding error O(h(D+1)/Z) is uniformly o(1). There are
O(c√(Zm)/log a) classes by spacing, since D=o(log a). At most
one path in a class has a given u. Thus any family of M different
labels costs O(Z c²m M/log a) in first bits in this group.

For (2), discard y<m−10 log t. There are at most 2^m/t^10
such labels and c²2^m=log a. This loses o(ηZ), using
η≫(1+t)^(-4). Since z=y, on the survivors
y+(c²−1)z≥(1−o(1))c²m.

For (1) set s=1/c², b=1/(1−s). We can discard

    s y+(1−s)z < (1−o(1))t

with an error tending to zero sufficiently slowly. Indeed y=O_c(t).
Writing u as a part supported on T times the other part w,
sum the inverse (s+1/√log t)-powers on T. The Euler product
has log O_c((t^b)^(1−s−1/√log t))=o(t), by comparison with the
first floor(t^b) integers, starting at 2. Sum 1/w up to 2^O_c(t)
at cost O_c(t). Hence labels below (1−ξ)t number at most
2^((1−ξ)t+o(t)) for every fixed ξ>0, sufficient by the group count.
This again gives y+(c²−1)z≥(1−o(1))c²m.

In either case

    2(l+(c²−1)z/2) = (2x+y) + (y+(c²−1)z)
                    ≥ (1−o(1)) 2κh

by the arithmetic-geometric mean inequality. Replace h by log X
with a negligible relative adjustment since log X≤h+l and κ=o(1).
Summing the group charges and absorbing o(1)J into o(1)P proves
(1) and (2). The bound on P alone follows by the same large-D
argument and using both labels of DoubleLabels at D≤L, with
κ=(2/√3)√(t/Z) and no erasures.

## A spanning-forest consequence

At each odd target keep any one incoming edge. Write F_all for
the log sum of the others. From 2 follow kept edges. In each
reached tree mark a largest binary payment and let D_tree sum
the other binary payments in reached trees. Use the paths to
these marks. Then P≤D_tree+F_all+1. Indeed the unreached set
receives only unkept edges from outside, its binary payments
are bounded by their log sum plus one by abundance, and these
edges are separate from the extra inputs counted by J. Thus
(1) gives, even after the indicated deletions,

    D_tree + F_all + (c²−1)F/2 ≥ (c−o(1)) A.

This is compatible with large secondary binary payments or large
splitting. No uniform upper bound on either has been proved.

[Lean](SharedFlow.lean) checks local cost and cut inequalities
([axioms](SharedFlow.log)). The asymptotic argument is written.

[Finite controls](check_shared_flow.py) use exact integer products on
the five examples and synthetic integer flows with overlapping paths
and four adjustable circulations ([counts](shared_flow.log)).
