# A small set hitting all cycles forces long returns or large jumps

Use the hypotheses and conditional geometric inputs of
[CyclicMatching](CyclicMatching.md). As there, G is a set
of odd rows, E=max log₂ X_v, L=log₂ E, |G|≤C L,
H is the incoming log weight, M counts internal payments
and D=max(1,M/L). Write b_v=log₂ X_v and y_v=log₂ v.
Assume H≤E^(1−δ) for fixed 0<δ<1, with E tending to infinity.

Fix a positive integer r. There is a constant B such that
the graph keeping payments of log weight at least

    t₀ = E^(1−δ/2)/(BD)

has the following property. Let F be any set of at most
r vertices meeting every directed cycle of that graph.
There are ≫_{C,δ,r} L disjoint matched pairs v→q from
CyclicMatching, and for **each** pair, every cycle through
the edge in its own scale graph must visit a vertex f in F
of height

    b_f ≥ b_v E^c,         c=δ/(16(r+1)).                     (1)

Here the scale graph of a pair at Z=2^j keeps the payments
of weight at least Z/(BD). The cycle is allowed to be
arbitrarily long. In particular every such cycle needs
either length at least k or an upward edge u→w with

    ν_w(n) / ν_w(X_u+1) ≥ E^(c/k)                            (2)

for any positive integer k. This constrains the actual
prime-power ratios even when the return paths overlap.

For example, if all exponents of vertices receiving
upward payments in this graph are at most K≥2, then
each of the displayed pairs belongs only to cycles of
length at least cL/log₂ K in its scale graph. The same
holds if the full exponents are unbounded but the
ratios in (2) are at most K. If they are bounded and
all cycles have bounded length, no fixed number of
vertices can meet all cycles. This is a conditional
result with the same verification limits as CyclicMatching.

## Proof

Use the interval [(1−δ/2)L,(1−δ/4)L] for j. Put
λ=δ/(4(r+1)), so c=λ/4. The at most r numbers log₂ b_f
split the interval into at most r+1 gaps, including the
end gaps. Some gap has length at least λL. Take the
middle third of that gap. All its indices are eligible
and there are at least λL/3−2 of them. Use CyclicMatching
with allowance η=λ/8, which gives one constant B
independently of F. Retain the successful indices
in this middle third and take a residue class with
spacing greater than 2 log₂ B. As in CutMatching,
greedy deletion leaves order L disjoint pairs.

Each selected edge belongs to a cycle at its own
threshold, and that threshold is at least t₀. Any
cycle there therefore meets F. If a member f lies
below the gap, then b_f≤Z E^(−λ/3). But the outgoing
weight from f is less than b_f, and D≤max(1,C²L).
Thus f cannot even have an outgoing edge at the
chosen threshold for sufficiently large E.

Every F vertex on the cycle lies above the gap, with
b_f≥Z E^(λ/3).
Since E^(λ/12)≥B eventually this gives (1).

On the segment from v to f the product of successive
height ratios equals b_f/b_v. For each edge u→w,
the odd payment is smaller than X_u, so

    b_w/b_u < ν_w(n)/ν_w(X_u+1).

If the cycle has fewer than k edges, at least one
ratio is ≥E^(c/k). Its edge goes upward, proving (2).
The bound on length follows by multiplying the upper
bounds on the successive ratios and using (1).

## Disjoint cycles or large changes of scale

There is a version that needs no assumption on a
hitting set. Use CyclicMatching with η=δ/16 on
the entire interval above. For each successful j
choose an edge and among its cycles in the scale
graph minimise the log height span

    s_j = max_{v on cycle} log₂ b_v − min_{v on cycle} log₂ b_v.

For any R≥0, suppose N of these scales have s_j≤R.
Then there are at least

    N / (2R+4 log₂ B+3)

vertex-disjoint cycles in the graph at threshold t₀.
Indeed every vertex of the corresponding cycle has
log₂ b_v within R+log₂ B of j by (1) of CyclicMatching.
Retain a largest residue class with integer spacing
strictly greater than twice that radius. The intervals
are disjoint, proving the bound.

In particular, if the maximum number of vertex-disjoint
cycles stays bounded, then order L of the selected
edges require **every** cycle through them at the scale
threshold to have log height span ≫L. On such a cycle
the product of the ratios ν_w(n)/ν_w(X_u+1) over upward
edges is at least 2^s_j, by following the segment from
a minimum to a maximum. When the number of disjoint
cycles is o(L), the minimum span tends to infinity
on all but o(L) of the selected scales, by applying
the same bound at each fixed R.

These restrictions still allow a common high vertex
reached by long paths or through very large exponents.
