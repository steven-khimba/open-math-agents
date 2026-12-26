# A one-third moment of the cyclotomic degrees suffices

Use the conditional limiting ancestry and geometric inputs of
[Internal7](Internal7.md), including the [cubic gcd estimate](Merge6.md).
The distance here is the original shortest backwards distance.
Write D_i for a layer, M_L for the ball size through distance L,
c > 0 for the terminal payment, b_v for prime rates and H_v=e_v b_v
for full rates. Assume Σ b_v ≤ C. Use classes over ℚ.

At v define

    t_v = max( {1} ∪ { φ(ord_v(u)) : u→v within the same class } ).

In this note t_v denotes a cyclotomic degree, separate from the
binary payments. The orders are fixed in the ultrafilter. Each
displayed degree divides the degree d_v of the prime polynomial
on the common class curve, by [Internal7](Internal7.md#why-the-internal-edges-are-polynomial-divisibilities).
The maximum is over a finite set.

**Claim.** For any s > 1/3,

    Σ_v b_v t_v^s < ∞       ⇒       M_L/L³ → ∞.                      (1)

The same conclusion holds if t_v is replaced in the hypothesis by
the degree of the largest cyclotomic subfield of the residue field
at v, or by d_v. In particular (1) strengthens the exponent 2/5
of Internal7 and allows arbitrarily high degrees even when the
orders actually observed are much smaller.

## A quantitative obstruction without a moment hypothesis

Suppose M_L ≤ A L³ along an unbounded subsequence. For every fixed
0 < δ < 1/2, at all sufficiently large L on that subsequence
there is a T with

    L^{1−δ} ≤ T ≤ L^{3/2},
    T Σ_{v in layers [L/3,L], t_v ≥ T} b_v ≥ L^{1−δ}.               (2)

In particular, for 1/3 < s ≤ 1 the sum of b_v t_v^s in that
annulus is at least L^{(3s−1)/2−δ}, by multiplying the second
inequality by T^{s−1}. Taking δ small proves (1), with larger
s covered by monotonicity.

## The order threshold grows on a path

Suppose (2) fails along a further subsequence. For fixed δ set

    P_j = min(L^{3/2}, L^{1−δ+jδ/3}),      j = 0,…,k,

stopping at the first k with P_k = L^{3/2}. Thus k depends
only on δ. Call a prime high if t_v ≥ P_k. Within the annulus
apply the following rule to internal edges u→v.

* If t_u < P_0, require φ(ord_v(u)) ≥ P_0.
* If P_j ≤ t_u < P_{j+1}, require φ(ord_v(u)) ≥ P_{j+1}.
* If u is high, require φ(ord_v(u)) ≥ P_k.

Each retained edge advances at least one threshold or stays
high. After h = k+1 forward edges the endpoint must be high.
Thus deleting also the high-to-high edges eliminates all walks
of length h+1, including walks with repeated vertices.

For fixed u the first copies at recipients of order m together
cost at most φ(m)b_u by divisibility into Φ_m(u). The possible
m divide 2e_u. Let l_u be the total weight of first copies
on internal edges in the annulus failing the rule. Then

    Σ_{u in annulus} l_u = o(L).

Indeed for e_u ≤ L^{20} we have τ(2e_u) ≤ L^{δ/3} eventually,
where τ counts divisors. Sources below P_0 then cost at most
C L^{1−2δ/3}. In each group starting at P_j, including the high
group, the cost is at most

    L^{2δ/3} P_j Σ_{u in annulus, t_u≥P_j} b_u ≤ L^{1−δ/3}

by failure of (2). There are only boundedly many groups for
fixed δ. For e_u > L^{20} use τ(2e_u) ≤ 3√e_u instead to get
a cost at most 3L^{3/2} H_u/√e_u per row, negligible in total by
H_u ≤ 2C and the assumed ball bound.

## Estimating all deletions inside one interval

Fix an integer B to be chosen large compared with h. Let J be any
interval of at most 4B consecutive levels inside [L/3,L−1]. Put

    n_J = Σ_{i∈J} |D_i|,      Q_J = Σ_{v in these levels} b_v,
    R_J = Σ_{v high in these levels} b_v,
    Y_J = (1+n_J/L²)(L Q_J + L^{3/2} R_J) + Σ_{v in these levels} l_v.

Call a vertex large if its class has at least L members **in that
vertex's own layer**. Let W_J consist of the large vertices in J
and T_J = Σ_{u∈W_J} H_u. For each fixed ε > 0, the following
edges together have total weight at most

    ε T_J + O_{ε,B}(Y_J).                                           (3)

Here both ends lie in the levels of J, and the listed edges are

* all edges from small vertices,
* between large vertices, all edges between different classes,
  those failing the order rule, and those between two high vertices.

To verify this, copies beyond the first cost ≤ Q_J by the line
inequality, so count just one copy per edge. Among the small
suppliers each class has at most 4BL members. At each target
discard its largest supplier group from a single such class at
total cost ≤ 4BL Q_J. The remaining small-source edges cost at
most √(2n_J) Q_J by the independent pair estimate in
[Width6](Width6.md#faster-growth-unless-one-algebraic-class-dominates-per-recipient).
For large vertices group by class inside W_J. Every nonempty
group has size ≥ L. The [cross-class estimate](Classes6.md#the-cost-of-crossing-between-two-classes)
gives total first copies between different groups at most
2 n_J Q_J/L, by summing a_A(λ_A+λ_F) for groups A,F of sizes
a_A,a_F and using Σ a_A λ_A ≤ Q_J.

The cost of failing the order rule is already included in Y_J.

Finally let S count the first copies between high vertices of
W_J. Both the supplier and the recipient base sums are at most
R = R_J. By the [pair summation in Growth6](Growth6.md#a-local-estimate-that-pays-for-excessive-height)
and Cauchy–Schwarz,

    S² ≤ R (S + 8 n_J T_J^{2/3} R^{1/3}),
    S ≤ R + ε T_J + O_ε(n_J^{3/4} R).

The error n_J^{3/4} R is bounded by
(n_J/L²)^{3/4} L^{3/2} R_J, hence by Y_J.
This proves (3). The constants may also depend on the fixed
hypotheses and δ.

## Accounting for payments from distant levels

Write T_i for T on the singleton level i. Consider any subinterval
[a,b] of J with a−2 and b+1 also in J. The total full weight T
of its large vertices satisfies

    T ≤ (h+1)(T_a + T_{b+1}) + (h+1)(ε T_J + O_{ε,B}(Y_J)).        (4)

Indeed the incoming weight of any finite set is its full weight,
and total outputs at a vertex are at most its full weight. Take
the cut consisting of the whole ball through a−2 and the large
vertices of D_{a−1}. The incoming cut is at most T_a plus
the small-source payments from D_a or D_{a−1} into the cut.
The latter can land in D_{a−2}, which is included in J.
They cost at most the small-source bound in
(3), which is O_B(Y_J) without an ε term. Outgoing weight from
the cut is at most its incoming weight. This covers all inputs
from distant earlier levels. The remaining outside inputs are
from small vertices in levels a−1 through b+1, or large vertices
in D_{b+1}. Their weight is at most O_B(Y_J)+T_{b+1}.

Inside the large vertices of [a,b] discard the edges in (3).
The remaining graph has no walk of length h+1. If F_uv is its
retained weight, put P_uv=F_uv/H_u and let r_v be the incoming
weight at v from outside or discarded edges. In row-vector
notation H = r + H P, with P substochastic and P^{h+1}=0.
Summing H = Σ_{j=0}^h r P^j proves (4). This treats
arbitrary jumps towards distant earlier levels in the backwards walk.

There is also a lower bound for each level i with i−2,i−1,i in J,

    c ≤ T_i + O_B(Y_J).                                            (5)

Use the same cut with a=i. Its incoming weight is at least c
because it contains the terminal.

## Summing over blocks

Partition consecutive levels from ceil(L/2) onwards into disjoint
blocks of length B, retaining only whole blocks ending by L−1.
Write S_j for T on block j. For an interior block take J to be
the union of that block and its two neighbours. Choose a from the
previous block, excluding its first two levels, with
T_a ≤ S_{j−1}/(B−2). Choose b+1 in the next block with
T_{b+1} ≤ S_{j+1}/B. Then [a,b] contains the entire middle block
and the additional requirement on a−2 holds. From (4),

    S_j ≤ θ (S_{j−1}+S_j+S_{j+1}) + O_{ε,B,h}(Y_J),
    θ = (h+1)(1/(B−2)+ε).

Choose B large and then ε small so that 3 θ^{1/4}<1.
The mean of Y_J^{1/2} tends to zero over the interior blocks.
Indeed n_J/L² has bounded mean by M_L ≤ A L³ and bounded
overlap. The mean of L Q_J tends to zero by the vanishing tail
of Σ b_v. The mean of L^{3/2} R_J is O_B(L^{−δ}) by failure of
(2) at P_k. The mean contribution of the l_v tends to zero by
the order calculation. Apply Cauchy–Schwarz.

Raise the block inequality to power 1/4, use subadditivity
and sum over interior blocks. The two boundary terms are
O(L^{3/4}) by the ball bound and H_u ≤ 2C. Absorbing the
coefficient 3 θ^{1/4} gives mean S_j^{1/4} tending to zero.
But (5) at the first level of each middle block gives
c ≤ S_j + O_B(Y_J). This contradiction proves (2) and hence (1).

The argument leaves open a divergent cyclotomic degree moment
at every exponent above one third. It does not exclude the
unrestricted high-order internal chains.
