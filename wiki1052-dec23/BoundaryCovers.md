# A fixed number of other trees cannot cover the outgoing primes

Use the full truncated Vojta input and
[the small-support theorem](SaturatedPaths.md). All logs are binary.
The first result is uniform in the number of outgoing primes,
including primes paid with unbounded multiplicity.

## A tree and a list of other rows

Consider a rooted tree of at most B positive integer values X_v.
Its root is P=p^d, H=log P, d→∞. Fix the following equations
for its vertices, with all labels positive integers,

    (X_v+1) ∏_{w child of v} I_w = L_v ∏_{w child of v} X_w.            (1)

Here ∑ log I_w=o(H), and p divides none of the L_v. One can
also allow a total of o(H) bits of p in the L_v. The factors
in L_v are the payments left after supplying the children, with
2 included. Put L=∏ L_v. Multiplying through the tree gives

    L = P ∏ I_w ∏_v (1+1/X_v),       log L = H+o(H).                  (2)

Use a fixed bounded number of other trees as witnesses. Each
has a root r^e with r≠p, log(r^e)=O(H) and log r=o(H).
Its integer rows Z are O(H) in log size and satisfy the forward
condition of SaturatedPaths, with every additional input costing
o(H). Write W for the product of **all** their shifted rows Z+1.
We allow W=1. Then

    log rad(L away from W) ≫ H.                                       (3)

Here the radical counts each prime of L not dividing W once.
The lower coefficient can depend on B, the fixed witness bounds
and the height ratios. It does not depend on the exponents on the
boundary primes or on how many such primes occur. As usual the
asymptotic meaning is that a sequence with left side o(H) cannot
exist under the stated assumptions.

### Proof by reconstructing the root

Suppose the left side in (3) is o(H). Build a saturated model
starting with a point over Q, using S={p} for the local estimate.
Each witness root can be adjoined because its sole prime costs
o(H) and is different from p. Following the bounded trees and
exposing their shifts preserves saturation and negligible local
height at p by [the induction](SaturatedPaths.md#adding-the-next-row).
Include the I_w as well, since their entire height is o(H).
All choices use the one generic-sequence field for the combined
list, allowing any algebraic dependencies among the witnesses.

Now adjoin each whole integer L_v. Its log height is O(H) by (2).
It has o(H) log valuation at p. All its prime support apart from
o(H) bits is already covered by W. In the transcendental case
the product with a projective line marked at zero and infinity
thus increases the count by o(H) and costs o(H) locally at p.
In the algebraic case use the finite extension step. There is
no need to adjoin its prime factors individually.

Reading (1) upwards, every X_v belongs to this field, since

    X_v = L_v ∏_{w child of v} (X_w/I_w) − 1.                          (4)

In particular P is a fixed rational expression on the final model.
The rational-function conclusion of SaturatedPaths gives
ν_p(P) log p=o(H), whereas it is H. This contradiction proves (3).

More generally the witness list can be any bounded construction
starting with numbers of radical cost o(H) and log valuation o(H)
at p, adjoining new values of log height O(H) with the same
local bound and with support already exposed up to o(H). One
may also expose rational functions of earlier coordinates.
This last operation needs no separate local assumption by (5)
of SaturatedPaths.

## Consequence for the exceptional matching case of #1052

Use the binary notation of [VirtualPairs](VirtualPairs.md).
Let a=ν₂(n) grow, h=Ω(oddpart(a)) with multiplicity, m=ω(n)−1.
Assume m=O(h) and log a=O(h). Fix 0<δ<1. The bipartite graph
has odd suppliers on the left and odd primes q on the right with
log q≥a^(1−δ) and at least two suppliers, including 2 if it supplies
q. Its edges are the actual payments. Suppose a maximum matching
has size o(h), with left and right endpoint sets S₀,T, respectively.

Use the subsequence of order h disjoint trimmed trees constructed
in VirtualPairs. Their roots are P_i=p_i^d_i for distinct seed
primes, d_i the dyadic parts of their exponents, min d_i→∞,
and H_i=log P_i. They have uniformly bounded size, avoid S₀,
and H_i≥c a^(1−ε) for fixed ε<δ/4. Delete the o(h) trees with
p_i∈T. **There is no payment to p_i from a row in its tree**:
p_i is a large split target, and such an edge would have neither
endpoint in the vertex cover. Virtual payments divide actual
payments. In particular (1) has no p_i on its boundary.

For clarity, the cut in VirtualPairs uses E=a^(1−2ε) and
Q consisting of the bases whose missing input after a largest
payment has log greater than E. A retained nonroot has missing
input of log ≤E, plus at most O(log a) for lifting at the
virtual root. This gives (1) with ∑ log I_w=o(H_i).
The unused payments to vertices outside Q have total log
O(mE)=o(H_i), since each is part of an unselected input.
For Q at or above the graph threshold every paid prime is in T.
The others, including the prime 2 separately, have total **radical**
log at most 1+m a^(1−δ)=o(H_i). By (2) of SaturatedPaths their
total log including multiplicities is o(H_i), since the boundary
contains no p_i. All estimates are uniform by subsequence
selection. In particular, if U_i denotes the set of primes in T
paid by the trimmed tree, then

    ∑_{q∈U_i} ν_q(L_i) log q = H_i + o(H_i),                          (5)

where L_i is its boundary product.

For any fixed K and C≥1, any i, and any list J of at most K other
trees with H_j≤C H_i, one has

    ∑_{q∈U_i outside ⋃_{j∈J} U_j} log q ≫_{K,C} H_i.                   (6)

Indeed apply (3), taking the other trees as witnesses. The base
of each other tree has log at most C H_i/min d_j=o(H_i).
Every q counted by another U_j divides the other tree's shifted
product. Dropping non-T primes costs o(H_i). The implied constant
also permits the original fixed parameters. The other trees may
have arbitrarily smaller heights.

### Ordering by size removes every fixed bound on target count

Order the trees by nondecreasing H_i, breaking ties arbitrarily.
Mark a tree if it is the first in the order to use some q∈T.
At most |T|=o(h) trees are marked. For any unmarked tree, each
q∈U_i is paid by some earlier tree. Choose one such earlier
witness per prime in a subset R⊆U_i of size at most K. Applying
(6) with C=1 yields, uniformly on all unmarked trees,

    ∑_{q∈U_i outside R} log q ≫_K H_i,           |R|≤K.                (7)

This uses a single marking independent of K. Thus for **every**
fixed K, all but o(h) trees require more than K distinct targets.
Even the K largest can be deleted without removing a positive
lower bound on the remaining normalised radical. The constant
may decrease with K.

This rules out the entire bounded-target alternative considered
in [VojtaChildren](VojtaChildren.md), at every fixed tree depth.
It also implies that on the selected trees the sum of the numbers
of distinct outgoing targets divided by h tends to infinity.
Since a vertex occurs in only one selected tree, the number of
actual edges divided by h tends to infinity as well.

## A sufficient sparsity assumption for a matching

If the number of edges in the above bipartite graph is O(h), there
is a matching of size ≫h. Otherwise take a sequence of ratios of
maximum matching size to h tending to zero and apply (7). The
same conclusion holds if for every η>0 there is a fixed K such
that at most ηh odd suppliers have more than K such targets for
all sufficiently large systems. Indeed the selected trees are
disjoint and have bounded size, so for each fixed K all but o(h)
of them have a row with more than K targets. Choose η smaller
than the positive lower coefficient for the number of selected
trees. This contradiction does not require the sum of the
degrees to be O(h).

The matching conclusion permits unbounded exponents and unbounded
numbers of suppliers per target. The argument does not bound the
number of very large distinct targets a single supplier can pay.
It also gives no upper bound contradicting a large matching.
Consequently this is still short of proving finiteness.

## The full powers between two larger rows

In this section restore the **original** trees before trimming in
VirtualPairs. The good-layer bound counts these entire trees.
Discard any selected layer whose original trees meet S₀, even when
all such vertices disappeared on trimming. The original trees are
disjoint by the selected-parent construction in LayerRadicals,
so this costs at most |S₀|=o(h) layers. The remaining trees
have bounded size, are disjoint, avoid S₀, and have
the same roots outside T. Now put

    H_i = log X_{p_i} = e_{p_i} log p_i,      H(v)=log X_v.

The earlier arguments (1)–(7) apply unchanged to these H_i and
their corresponding boundaries, because e_{p_i}≥d_{p_i}→∞,
the missing inputs are at most E in log, and the threshold
comparisons only improve. Reorder and mark using the full heights.

For each fixed C≥1, all but o(h) of these trees receive
(1−o(1))H_i bits at their root from odd suppliers v∈S₀ with
H(v)>C H_i, and send (1−o(1))H_i bits to primes q∈T with
H(q)>C H_i. Equivalently both errors divided by H_i converge
to zero in the mean over the selected trees. The cutoff C
may even tend to infinity sufficiently slowly.

For the incoming direction, the binary supplier pays exactly one
copy of p_i eventually. Indeed p_i has log at least cA_i on a
layer of height A_i and the radical defect of 2^A_i+1 is o(A_i).
The log of p_i exceeds log a, so the valuation cannot increase
under the final lift. This copy costs H_i/e_{p_i}=o(H_i).
Every other supplier of p_i is in S₀ by the cover property.
For a fixed odd supplier v, write b_vi for its log payment to p_i.
Then

    ∑_{i:H(v)≤C H_i} b_vi/H_i ≤ C ∑_i b_vi/H(v) ≤ C.

The last inequality uses that the entire odd part of X_v+1 is
less than X_v. Summing over S₀ costs at most C|S₀|=o(h).

For the outgoing direction use (5). For any q∈T let b_iq be the
log payment to q from all vertices of tree i. Disjointness gives

    ∑_{i:H(q)≤C H_i} b_iq/H_i ≤ C ∑_i b_iq/H(q) ≤ C.

Sum over T and use Markov's inequality for both directions.
For a growing cutoff it suffices that C(|S₀|+|T|)=o(h).
The averages here use the individual H_i as denominators. They
are not claims about the fraction of total unnormalised mass.

Furthermore, for each fixed K, on all but o(h) trees, after
removing any K witnesses of at most
the current tree's height and any K individual targets, a positive
multiple of H_i remains in distinct log bases even among the
larger destinations. Indeed apply (6) with 2K earlier or
equal-height witnesses, using the ordering argument for the
individual targets. The total log bases deleted by restricting
to larger destinations is bounded by the negligible discarded
log payment. Thus the loss of coverage must persist even where
the destination powers grow much larger than the originating row.

## The suppliers of high degree can have bounded exponent

A stronger sufficient condition for a linear matching is the
following. In the graph above, write deg(v) for the number of
large split targets of the odd supplier v. Suppose for **each
fixed D**,

    lim_{K→∞} limsup_{h→∞} h⁻¹ #{v : e_v≤D, deg(v)>K} = 0.           (8)

There is no degree assumption on suppliers whose exponents tend
to infinity. For example (8) holds if the number of graph edges
from suppliers of exponent at most D is O_D(h) for each fixed D.

To see this use the **trimmed** trees again. Almost all selected
trees have o(H_i) total log radical on direct targets in T paid
by the virtual root. Indeed the direct overlap estimate
[VirtualPairs (2)](VirtualPairs.md#controlling-reuse-of-a-direct-factor)
bounds the sum of these normalised radicals by O(|T|)=o(h).
Also, for each fixed η>0, every retained nonroot with
log X_v≥ηH_i has bounded exponent, uniformly for large h. If
e_v→∞ then log v=o(H_i) by the height bound. Take the small
prime set {v} along the path up to its parent. Since v differs
from the origin, (2) of SaturatedPaths implies the parent pays
o(H_i) bits to v, contrary to its missing-input allowance.

Now suppose the matching is o(h) along a sequence satisfying (8).
Let γ h be a lower bound for the selected tree count. For each
positive integer D choose K_D so that eventually fewer than
γh/2^(D+3) rows violate its degree cutoff at exponent at most D.
Use a diagonal subsequence satisfying the first j such estimates
at stage j. Choose one unmarked tree avoiding all those rows,
with normalised root radical to T tending to zero. This is possible
by disjointness and the direct estimate. Pass to limits for its
bounded list of relative log sizes. Every nonroot of positive
limiting size has bounded exponent along this subsequence, so all
of them together pay only a bounded number of distinct targets
by the fixed K_D for a sufficiently large fixed D. The remaining
nonroots pay o(H_i) bits in total. Deleting the bounded list
of targets therefore leaves o(H_i) radical, contrary to (7).

In particular a small matching forces, along a further subsequence,
a fixed positive proportion of h suppliers of **one fixed exponent**
with degrees tending to infinity. Indeed failure of (8) gives a
fixed D and positive lower proportion for arbitrarily large degree
cutoffs on a subsequence. Use a pigeonhole argument over 1,…,D.

## Verification

[Six local Lean checks](BoundaryCovers.lean) cover the numerical
error inequalities, rational reconstruction, the order calculation,
the normalised capacity estimate and selection of earlier witnesses.
The [axiom report](BoundaryCovers.log) lists only standard axioms.
The [finite checks](check_boundary_covers.py) reconstruct 538 paths
in the five known examples and 1,200 synthetic integer trees, and
test 34,483 witness choices and 3,028 normalised capacity sums
([results](boundary_covers.log)). The synthetic data make no
claim of unitary perfection. These checks do not formalise the
geometry, asymptotic deductions or maximum matching claim.
