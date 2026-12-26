# An elementary bound for marked returns at an augmented seed

Let n be unitary perfect, a=ν₂(n)>0 and p an odd prime dividing
2^a+1. Use binary logs. Put

    d=ord_p(2)/2,     h=log p,      H=log X_p=e_p h,

where X_v is the full power of v in n. Choose any finite rooted
tree of distinct odd rows with root p and an actual payment on
each edge. There is no bound on its size. Use entire payments.
Write I_v for the extra input at each nonroot after removing the
parent payment. Let O_v be the odd output left at v after removing
its child payments. Include all unused payments, even within the
tree. Mark k≥1 arbitrary vertices. Put

    t_v=ν₂(X_v+1),      W=∏_{v≠p} I_v,
    B=log W + Σ_v log O_v + Σ_unmarked t_v,
    A=4+k+2B+2^k log(2+H).

There is **no charge for extra input at p**. The elementary estimate is

    8 A ceil(16 k d/h)^k > h.                                       (1)

This combines the positive-root test in [TreeObstruction](TreeObstruction.md)
with the Euler derivative of [SparseSeed](SparseSeed.md) and
[SelectedTrees](SelectedTrees.md). The bound uses neither abc nor
the strip and cover comparisons. No restriction is made on e_p or
the size of n. The price is the logarithmic term in H and the use
of h rather than H.

## Proof

Suppose (1) fails. Put L=ceil(16 k d/h). Since h≤d+1≤2d,
L≥8k. Simultaneous approximation of the k marked t_v/d gives
integers 1≤Δ≤L^k, m_v≥0 with |Δt_v−dm_v|≤d/L at the marks.
Set m_v=0 elsewhere and D=d/Δ. Then

    AΔ≤h/8,       D≥4A,       kD/L≤D/8.

Use the polynomials

    F_v=2^t_v O_v x^m_v ∏_{w child} (F_w/I_w) − 1,
    G=W F_p,            U=1+2^d x^Δ.

The denominators in each expansion divide W, so G is integral
and G(1)=W p^e_p. Its degree N is Σ m_v since every leading
coefficient is positive, including at a constant subtree.
Multiplying row equations and bounding the abundance product by 2
gives

    DN−kD/L−1 ≤ log G(1) ≤ DN+kD/L+B,
    DN ≤ H+log W+1+kD/L.

In particular N≥1, since kD/L≤h/16 and B≤h/16. Also N≤H+2.
The tree polynomial has a positive root in (0,1).
A vertex with m_v>0 has value −1 at zero and is positive at 1.
At its positive root the parent takes value −1, so a root
propagates upwards. No root of U is positive.

Take an irreducible integral factor R of U with p dividing R(1),
normalising R(0)=1. It exists since p divides 2^d+1. Write
G=R^j Q with maximal j≥0, g=deg R. The positive root gives
N−jg≥1. All R-roots have modulus 2^(−D), whence

    j log|R(1)| ≤ jgD+2N 2^(−D) ≤ jgD+1.

Here D≥4A and N≤H+2. Therefore

    log|Q(1)| ≥ D−kD/L−2 > log W,

so p divides Q(1). This works even if no bound is known for
the difference of the exponents of p in n and 2^a+1.

Put Θ=x d/dx and V=Θ^j G (the identity for j=0).
Then p divides V(1) by the product rule. Each term leaves either
Q or one of the j factors R undifferentiated. Also V is nonzero
at every R-root, by exact multiplicity in characteristic zero.
The number of possible powers in G is at most 2^k, since only
marked vertices contribute degrees. The Vandermonde matrix on
the distinct powers at a nonzero root gives j<2^k.

For a root α=2^(−D)ζ with ζ^Δ=−1 the expansion of G selects a
subset of vertices where the product term is used. Each subset
occurs at most once. Its coefficient, before the binary powers,
has magnitude at most W∏ O_v. The Euler derivative multiplies
by at most N^j. Summing absolute values over all subsets gives

    log|V(α)| ≤ log W+Σ log O_v+j log N+k+kD/L+2Σ_unmarked t_v
              ≤ A+kD/L.

Indeed each unmarked vertex costs at most log(1+2^t_v)≤2t_v,
and each marked vertex at most 1+D/L. At finite places every
term is integral away from 2 and its 2-order is at least −kD/L.

The product of V over the g roots of R is nonzero and rational.
Multiplying by 2^ceil(gkD/L) gives an integer by the preceding
valuation bound. This integer is divisible by p since the
resultant is divisible by p and the leading coefficient of R
is a signed power of two. Consequently

    h ≤ gA+2gkD/L+1 ≤ h/8+h/8+1 < h,

a contradiction. The last strict inequality follows from h≥8A.

## Growing number of marks

For instance suppose h≥δd with δ>0 fixed, H≤h^C and B≤h^(1−η)
for fixed C and 0<η≤1. Then

    k ≥ (η−o(1)) log h / log log h.

Indeed below this scale k=O(log h/log log h), the term
2^k log(2+H) is h^o(1) and the ceiling in (1) is O_δ(k).
Taking logs gives the assertion. This permits any number of rows
with small binary payments. It still allows a seed to have a
large omitted output or to spread its weight over many marks.

## Joint lower bound with arbitrary sharing

For any nonempty set S of seed primes choose one such tree per seed
and at most k marks in each. We may add a mark if a tree has none.
The trees need not be disjoint. Let B_* sum their costs, counting
all occurrences. Put s=|S|, R=Σ_S log p and D_*=Σ_S d_p. Then

    R^(k+1) / (8 (18k D_*)^k)
      ≤ (2+2^k) B_* + s (4+k+2^k log(a+3)).                         (2)

Indeed ceil(16 k d/h)≤18 k d/h. Use H≤a+1+B from cancellation,
so log(2+H)≤log(a+3)+B. Sum (1) with these relaxations and
use convexity of x^(k+1) weighted by d. If a tree has fewer
marks its relaxed factor (18 k d/h)^k only increases.

For example, suppose R≥δa, each half-order occurs at most r times
in S and Σ_{u|a, u odd} 1/u≤C, with δ,r,C fixed. Then D_*≤rCa.
For every fixed k the total cost is Ω(a), since s≤r τ(a)=a^o(1).
More generally for fixed 0<η≤1 the hypothesis B_*≤a^(1−η)
forces k≥(η−o(1))log a/log log a by (2). The assumption on R
concerns first copies only. No smallness of the additional inputs
at the roots is needed. This allows unboundedly many seed trees.

[Exact checks](check_marked4.py) on the five known examples covered
1,281 choices of rooted tree, marks and polynomial subdivision
([counts](marked4.log)). They test integrality, degree, support,
the factor left after division and the Euler derivative implication.
They do not give examples near the asymptotic threshold.
