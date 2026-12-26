# A radical bound or large branching trees without a size cap

**Proposed conditional result for Erdős 1052.** Use the rational-point
truncated Vojta input and written arguments of [SaturatedPaths](SaturatedPaths.md)
and [RadicalLayers](RadicalLayers.md). The geometry and the external
proof have not been independently checked. Logs are binary. Write
a=ν₂(n), X_v=v^e_v for the full power, H_v=log X_v and b_v=log v.
An edge u→v pays m=ν_v(X_u+1) copies, of total weight m b_v.
For odd v these payments sum to H_v. Let R_k be the number of
binary copies left after the largest k suppliers of 2.

Fix positive integers k,d,h and a real M>0. There are η,δ>0 and
an integer L such that for sufficiently large a, if n is unitary
perfect and R_k≤ηa, then at least one of the following holds.

* log rad(n) ≥ (3+δ)a.
* There is a collection of vertex-disjoint complete d-ary trees of
  depth h in the odd primes of n, with edges directed from children
  to parent. The sum of H_v over their vertices exceeds Ma.
  Separately one can choose distinct roots of total weight >Ma
  if their trees may intersect each other.
  Each selected edge pays exactly one copy. Every vertex of every
  tree, including leaves, has **every** individual incoming payment
  strictly smaller than H_v/d, including any payment from 2.
  Each tree vertex lies on an odd path of at most L edges to one
  of the top k suppliers, whose binary payment is ≥δa. All primes
  on the trees and paths have log base ≥δa. The connecting paths
  need not be disjoint, and the trees need not be induced.

There is **no hypothesis on log n**. The second alternative is
not excluded. In particular, if every odd vertex of base log ≥δa
on such a path has some supplier paying at least 1/d of its full
weight, the strict radical bound follows. Arbitrarily many small
inputs and arbitrary behaviour outside this ancestry are allowed.
Even forbidding one such tree suffices. The constants are ineffective.

## Constructing only the incoming graph

If the assertion fails, take a sequence of failures with a tending
to infinity, η,δ tending to zero and L tending to infinity. Pass
to a nonprincipal ultrafilter. From now on H,b and payments denote
their limits after division by a. The radical rate is at most 3.
By the projective-line case of the input applied to X_v+1, the
full heights are uniformly bounded on this scale. Indeed the
radical of X_v(X_v+1) divides rad(n), so already the fixed
factor-two bound gives log X_v≤2 log rad(n)+O(1) before taking
limits. Applying the inequality with arbitrarily small fixed
losses then gives H_v≤3 for each chosen row.

Start with the at most k positive limiting binary suppliers among
the top k. Their shares sum to one. Each has b_v>0 since a large
binary payment requires odd exponent and equals ν₂(v+1).
At an odd vertex with b_v>0 the exponent is bounded, so the list
of suppliers has bounded length, even without any control on the
other vertices. Order them by prime, fixing their number and
multiplicities in the ultrafilter. Each has full height ≥b_v.
Every odd supplier has positive base rate. Otherwise its exponent
tends to infinity and [SaturatedPaths (2)](SaturatedPaths.md)
with prime set {2} on the fixed path down to the terminal rules
out the positive binary share. All later exponents are fixed, and
the starting full height is comparable with a. This argument
applies inductively one level at a time.

Take the union V of these finite odd generations, identifying
equal prime sequences. Include 2 as a separate source, stopping
there. All incoming weight at every v in V is present, and every
finite selection of outgoing payments costs at most the source
height in the limit. We have Σ_V b_v≤3 by finite partial sums.
No ranking of all rows by full height or tightness of their sum
is required.

## Why infinite total height is necessary

If Σ_V H_v is finite, add 2 with height one. Every vertex receives
its full weight internally. By summable balance all outgoing
capacity must be used internally. Every vertex is reachable
from 2, since otherwise the unreachable set has no inputs from
outside but has a path out to 2. This gives exactly the balanced
component used by RadicalLayers. All finite-path applications
there need only individual heights O(a), and the sums need only
summability on this component. Its strictness argument contradicts
the radical rate ≤3. Thus

    Σ_V H_v = ∞.                                                     (1)

## The total weight of repeated copies is finite

For each source u in V, the log of the repeated part of X_u+1,
divided by a, has limit at most b_u. This follows by applying
truncated Vojta on the line to X_u, whose radical costs b_u.
At 2 the corresponding bound is zero. Summing nonnegative terms
by finite partial sums gives

    Σ_{u→v, v∈V} (m_uv−1)b_v ≤ Σ_V b_u ≤ 3.                         (2)

Consequently the sum of the **largest** payments into each odd
vertex is at most 6. The sum of all payments on edges of
multiplicity ≥2 is at most 6 as well. Unlike the sum in (1),
neither of these budgets can diverge.

## Growing disjoint trees despite shared suppliers

Let B₀ contain the vertices where some input is at least H_v/d.
Its total height is at most 6d. We may include any additional
set of finite total height. Fix a positive integer D. Given B_i,
add to it every vertex with fewer than D distinct odd single-copy
suppliers outside B_i, obtaining B_{i+1}. Then

    Σ_{B_{i+1}} H_v ≤ 2 Σ_{B_i} H_v + 1 + 6 + 3(D−1).                (3)

Indeed at the newly added vertices all inputs from B_i and 2
together cost at most Σ_{B_i} H_v+1. Repeated edges cost at most
6 and the remaining inputs cost at most (D−1)b_v per vertex.
Thus every fixed B_i has finite height.

Set D=1+d+...+d^h. Any root outside B_h supports an injective
tree. At each successive level choose d unused suppliers outside
the preceding bad set, one by one. Fewer than D vertices have
been used whenever a new one is needed. By (1) the eligible roots
alone have infinite total height. This gives the claim for trees
allowed to intersect one another.

For disjointness take a maximal disjoint family of admissible
trees, for example by enumerating the countably many trees and
accepting each disjoint one. If the **union of their vertices**
has finite weight, add that union to B₀ and repeat (3). A new
tree disjoint from the entire family is obtained, a contradiction.
Thus a finite disjoint subfamily has total vertex weight >M.
This does not show that the roots in the disjoint subfamily
alone have weight >M.

For each of the finitely many selected vertices choose a finite
path to a terminal as in the construction of V. Their minimum
base rate and minimum terminal share are positive. Take L large
enough for these paths. Every strict comparison, single-copy
edge and distinctness condition transfers to the original numbers
on an ultrafilter-large set. The comparisons against **all**
suppliers transfer because each selected recipient has a fixed
finite list. This contradicts the sequence of failures.

## The trees can use arbitrarily little of the radical

For any prescribed ε>0 we can also require the union of **all**
selected tree vertices, for both selections together, to have
total log base <εa. Before constructing either family, add
to B₀ a finite initial list capturing all but
ε/2 of Σ_V b_v. This costs only finite full height. The remaining
base sum is small and the chosen union is finite, so the strict
inequality transfers. The threshold δ may now depend on ε.

## Extra algebraic restrictions on the trees

We may impose the following further condition, increasing L and
decreasing δ if needed. There is a disjoint set of at most L
auxiliary odd primes from the same ancestry, of log base ≥δa,
with total log full height ≤(3+δ₀)a for any prescribed δ₀>0.
Each tree prime satisfies a polynomial in itself and the auxiliary
primes, with integer coefficients, total degree and absolute
coefficients bounded by L, having positive degree in that prime
and nonzero leading coefficient after substitution.

Indeed take a maximal algebraically independent subset I of the
prime sequences of V over ℚ. For each fixed finite subset the
full powers remain independent. Apply the product inequality
[ReverseRelations (2)](ReverseRelations.md) with scale a.
All coordinates and their shifts have prime support within n,
so Σ_I H_v≤3. Include I in B₀. Every tree vertex is now algebraic
over ℚ(I), and a finite selection of trees needs only finitely
many elements of I. Clear denominators in the minimal polynomials
and transfer as above. The proof gives no useful bound for L.

## What remains

The argument replaces a bound on total size by an explicit
alternative involving many branches in the ancestry of a few
suppliers. It cannot yet rule out the alternative. In particular
(2) charges repeated copies from one source, while many distinct
sources paying a single copy each can sustain a large exponent.

## Finite packing estimate independent of the limiting argument

Here use unnormalised binary logs again. Write N=log n, R=log rad(n),
and let Q be the total log weight of copies **after the first**
on edges with odd target. Take any maximal disjoint packing of
the trees defined above using only the incoming-share condition
and the odd single-copy edges, without ancestry or minimum size
constraints. Let W be the total full height of its union. Then
with D=1+d+...+d^h,

    N ≤ a + (h+1)(W+d(R+Q)) + h(a+1+2Q+(D−1)R).                     (4)

No conjectural input is used for (4). Put the packing and the
vertices with a large input into B₀. Its weight is at most
W+d(R+Q). Run the same deletion procedure. By maximality B_h
contains every odd vertex. For each i≥1 charge **all** vertices
in B_i outside B₀ at once. At the round of their deletion, the
edges from previously deleted odd sources together cost at most
the weight of B_{i−1} plus one, since the total log abundance
is one. Edges from 2 can be included in the same bound by adding
a. Repeated edges cost at most 2Q. The other edges have fewer
than D copies per target, hence cost at most (D−1)R. Each edge
is charged at most once in this calculation. Therefore

    H(B_i) ≤ H(B₀)+H(B_{i−1})+a+1+2Q+(D−1)R.

Iteration gives (4), with linear dependence on h outside D.

Using only the [rational abc input](Height.md), one obtains
N ≪_{d,h} R+W. Indeed Q≤R+εN+C_ε ω(n) by summing the radical
defects of the individual shifts. Use ω(n)≤R, take ε so the
coefficient of N on the right of (4) is at most 1/2, and use
a≤2R+O(1) from the starting power. Thus unbounded N/R forces
large disjoint trees even without binary concentration. This
last argument alone does not locate them near a leading supplier.

[Lean](RadicalForest.lean) checks local inequalities and the
unused-supplier step ([log](RadicalForest.log)). The [integer
checks](check_radical_forest.py) exercise the finite deletion
and packing argument ([output](radical_forest.log)). Neither
checks the asymptotic or geometric proofs.
