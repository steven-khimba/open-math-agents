# Geometrically increasing payments on nested cycles

Let n be unitary perfect, a=ν₂(n) and m the number of odd prime
divisors. Write X_p=p^ν_p(n), h_p=log X_p and use binary logs.
Draw one odd edge p→q for each positive payment, with multiplicity
j=ν_q(X_p+1) and weight j log q. Remove any set of odd edges of
total weight D. For a strongly connected component C of the remaining
graph put

    H=max_{p∈C} h_p,      B=a+1+D+log(2m),
    d=min(|C|−1, #retained internal edges of C − |C| + 1).

**Unconditional estimate.** Fix ρ>1. One can choose k upward edges
inside C with all the following properties.

* The suppliers are distinct and in strictly increasing order of
  full power. Every recipient has at least two suppliers.
* A recipient may appear repeatedly, but its successive payment
  multiplicities increase by a factor at least ρ each time.
* Each edge is on a retained cycle through its supplier, inside a
  strongly connected set in which this supplier has the smallest
  full power. These sets are nested and all contain the peak row.
* If k=0 then H≤B. Otherwise

      H/B ≤ [2(1+ρ(d−k)/k)]^k,        1≤k≤d.                        (1)

This refines the elementary estimate in [Feedback](Feedback.md)
by measuring how often genuinely larger multiplicities are needed.
It has no threshold on the growth of log n relative to a, no degree
bound, and uses no abc or geometric input.

For example, if H≥2^(θa) for some fixed θ>0 and the deletion
consists of all odd edges of weight at most 2^(θa/2), the peak
component has k≫_{θ,ρ}a. Indeed D≤m²2^(θa/2), m≤a+1, and
k log(2+2ρa/k)=o(a) when k=o(a). Thus a positive fraction of
all rows are distinct suppliers making very large upward payments
on cycles. If the split recipients have bounded exponents, this
is a linear matching with distinct recipients too. More generally
it suffices that at each recipient the ratio of largest to smallest
retained upward multiplicity is bounded. An unbounded common scale
for the multiplicities is allowed.

For ρ=2 let j_q be the first selected multiplicity at each selected
recipient and k_q its number of selections. Then

    Σ_q k_q = k,       (2^k_q−1) j_q ≤ ν_q(n).                     (2)

Consequently along the exponential-height sequence just described,
if the number s of split recipients in the component is o(a), then
some recipient has at least c a/s distinct suppliers on these
nested cycles, the last selected payment is at least 2^(c a/s−1)
times the first, and its exponent is at least 2^(c a/s)−1.
Here c>0 depends only on θ. The alternatives are simultaneous,
with the same prime. This leaves concentrated high multiplicities
and slower height growth possible.

## Proof

Use the [component inventory](Feedback.md#inventory-and-deletion).
For clarity, replace every removed edge by an external input at
its target and a loss at its origin, both of the same weight.
Each odd row receives h_p and sends strictly less odd weight,
since the odd part of X_p+1 is at most (X_p+1)/2.
Processing components in topological order cannot increase
the available supply, initially log(2^a+1)+D. Thus the modified
external input to C is at most a+1+D.

For any nonempty subset S of odd vertices, let I be its original
incoming product, including all binary inputs, and O its original
outgoing product including payments to 2. Cancellation gives

    1 < O/I = ∏_{p∈S}(1+1/X_p) < 2.

Thus 1/(2I)≤1−I/O≤m/min_{p∈S} X_p. In particular the smallest
height in S is at most log(2m) plus its modified external input.
Replacement of deleted edges can only increase that input.

Start with S=C and a running allowance F=B. Maintain that the
modified external input to S plus log(2m) is at most F. While S
is not a singleton, remove its smallest vertex v and pass to the
strongly connected component containing the peak in the remaining
induced graph. Let w be the sum of weights of the retained edges
from v to other vertices of the current S. We have

    w ≤ h_v ≤ F,                  F_new=F+w.                         (3)

Indeed send the former inputs to v into a sink and add only its
outgoing edges within S as new sources. Processing the components
preceding the new peak component proves the invariant. The minimum
height bound gives H≤F at termination. There are at most d steps.
Each deletion removes at least one vertex and drops the undirected
cycle rank by at least one, since a directed cycle through v is
independent of every cycle of the remaining component. Opposite
edges count separately.

All edges contributing to w are upward since v is smallest. If
one of them paid the entire power of q, we would have
X_q≤(X_v+1)/2<X_v, impossible. Each is on a cycle in S. The
successive minima strictly increase.

At the start give each target a frozen maximum of zero. Mark a
step if some edge counted in (3) has multiplicity at least ρ
times its target's frozen maximum. Choose one such edge at the
mark. Immediately after each mark set each frozen maximum to
the greatest multiplicity at its target among **all** edges
counted in (3) so far, selected or otherwise. Keep these values
unchanged until the next mark. The selected edges therefore
have the claimed geometric spacing.

A marked step multiplies F by at most two. In the following run
of l unmarked steps let F₀ be the allowance immediately after
the mark. The frozen maxima weighted by log q sum to at most
F₀ because they come from earlier increments in (3). Each unmarked step
is therefore worth at most ρ F₀, using that there is at most one
edge per target at the step. The whole run multiplies F₀ by at
most 1+ρ l. The first step, if present, must be marked by strong
connectivity. There are at most d−k unmarked steps. Multiplying
over the k runs and using the arithmetic-geometric mean proves
(1). Summing the selected multiplicities at each target proves (2).

## Quantitative form away from exponential heights

Write R=log(H/B)>0. Then R≤d by (3), and for fixed ρ

    k ≫_ρ R / log(2+d/R).                                         (4)

Indeed put x=R/k and y=d/R≥1. By (1),
x≤log(2+2ρxy). For x≥4 use log x≤x/2 and
2+2ρxy≤(2+2ρy)x, giving x≤2 log(2+2ρy).
The same bound with a larger constant covers x<4.

Taking H to be the largest odd height and D=0 gives an estimate
as soon as this height grows faster than a. For total size alone
one may substitute H≥(log n−a)/m. This substitution loses the
factor m. In particular the argument does not rule out log n/a
growing through many long paths whose individual heights stay
comparable to a.

## Branching and checks

The nested cycles have a further spatial constraint. Whenever a
selected cycle has a later selected cycle, it must visit a vertex
of retained outdegree at least two in the earlier component.
Otherwise that cycle would be closed in its strongly connected
component, making the entire component a single directed cycle.
Deleting the minimum would then leave no nontrivial component.
The branching vertices can coincide. If the peak component has
maximum internal outdegree Δ≥2, then at least (k−1)/(Δ−1) distinct
vertices branch there, by summing internal outdegree minus one.
Thus bounded outdegree yields positive density of actual branching
vertices at exponential height, in addition to the selected edges.

I tested the numerical recurrence on 9,600 synthetic schedules
with d from 1 through 80, ρ in {2,3,7}, twelve target slots and
initial allowance 5. Each step distributed a positive integer
amount at most the current allowance over up to four slots.
The frozen maximum rule passed the spacing and unmarked-step
checks and the final integer inequality

    F_final k^k ≤ 5 [2(k+ρ(d−k))]^k.

This checks the recurrence only. The arithmetic cut estimates
and the construction of the nested components are written proofs.
