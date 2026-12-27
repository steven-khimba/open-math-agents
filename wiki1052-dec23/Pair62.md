# A fixed fraction of growth outside every pair of rows

Use [Cluster62](Cluster62.md) with its coefficient budget R=o(H),
H=log X_1→∞, log D_1∼H and log X_k∼2H. The length k can grow.
Put u_j=log(X_j/D_j)/H for j≥2. Then Σ u_j=1+o(1), and uniformly
over distinct i,j≥2,

    u_i ≤ 1/2+o(1),       u_i+u_j ≤ 15/16+o(1).

At least 1/16 of growth must occur outside the two largest increases.
This concerns a single cycle with one unrestricted closing output.

## Varying length

In [Weighted62](Weighted62.md) take all degree pairs (1,1) except
at most two bounded choices whose positions may vary. Use the actual
heights x_j=log X_j/H instead of limits. Then

    1 ≤ Σ max(0,−w_j) + max(0, all suffix sums of w) + o(1).

Indeed the root and leading-coefficient recursions hold at each
finite size. Each coefficient log is charged at most a bounded
multiple, since all partial degree products are bounded. The sum
of absolute errors in replacing log D_j/H by x_{j−1} is ≤R/H
by the row identities. Hence Σ u_j=1+o(1) by telescoping.
Replace x_j by 1+Σ_{2≤l≤j} u_l at the exceptional positions,
and use u_j for the unweighted difference at ordinary positions.
The total absolute error is O(R/H). The negative-part sum and
maximum suffix sum each change by at most this error.

## Single position

Pass to subsequences so the chosen masses and block sums converge,
and use their limits below. Take (2,1) at a position of mass u
with preceding mass p. The weights before this position are
nonnegative with sum 2p, the chosen weight is u−1−p≤0, and
the remaining nonnegative weights sum to 1−p−u. Total weight is
zero. Thus the estimate gives 1≤2−2u, as required.

## Two positions

Choose i<j of masses u,v and put p,q,r for the mass before,
between and after them. Write α=1/2−u, β=1/2−v, so

    δ=α+β=p+q+r,       α,β,p,q,r≥0.

Take (3,2) and (4,3) respectively. The three intervening blocks
contain only nonnegative weights, so for the maximum suffix sum
they can be replaced by their sums. The five weights are

    12p,  −8α−4p,  8q,  −8β+2r,  6r.

They sum to zero. The negative-part sum is at most 8δ+4p.
The largest suffix sum is the negative of the smallest prefix,
hence max(0,8α−8p,6r). Consequently

    1 ≤ 8δ+4p+max(0,8α−8p,6r) ≤ 16δ.

For the last inequality, the middle alternative contributes at
most 16δ after addition, and the final one at most 14δ since
p+r≤δ. A violating sequence would give a violating subsequence.

## Consequence for the entropy problem

Suppose the cycle is physical, with distinct rows, each selected
D_j the entire payment from its predecessor. Let the global peak
log height A∼2H and assume E/A→2 in [Entropy](Entropy.md). Then
the third largest extra has size at least (2^(-17)−o(1))H in logs.
Thus in this case the residual growth cannot all go into vanishing
individual increases.

Indeed, group the receipts of each row j≥2 into its predecessor
and all other suppliers. Grouping decreases entropy. Write
f(z)=z log₂ z with f(0)=0, d_j=log D_j/H, x_j=log X_j/H.
The combined lower bound at these rows is

    E/H ≥ Σ_{j≥2} ( f(x_j)−f(d_j)−f(u_j) )
        = 2 − Σ_{j≥2} f(u_j) + o(1).

The replacement of d_j by x_{j−1} costs o(1) in total since f
is Lipschitz on [1/2,3], which contains all these heights eventually
by the coefficient budget and telescoping. Thus −Σ f(u_j)≤2+o(1).
Let z be the third largest mass, and δ the sum after removing the
two largest. The latter two have mass at most 1/2+o(1) each, so

    2+o(1) ≥ (1−δ) + δ log₂(1/z) + o(1).

Since δ≥1/16−o(1), the conclusion follows. The use of whole
payments matters here. Artificially splitting a single supplier
into two would increase its entropy contribution.

## One exact quarter of the global peak

Assume in addition A/a→∞. Under the same physical-cycle hypotheses,
one individual extra payment has log weight (1/2+o(1))H, and there
cannot be a second one of this size. Here we use only the unconditional
equality analysis in section 1 of [EntropyGap](EntropyGap.md).

Indeed all extra payments enter rows of height ≥(1−o(1))H.
Their total in H units tends to one and each is at most 1/2+o(1).
Any with positive limiting weight must be upward and fill its source
up to o(H), since a downward one would have to fill its target.
The binary source is negligible. At good cuts tending to H/2 from
below, chosen diagonally, the total entering weight in H units tends
to 1/2 by the staircase formula (these cuts approach A/4 from below).
At least 1/2−o(1) of the extra weight therefore starts above the cut.
By item 3 of section 1 this includes an individual payment bounded
away from zero. On extraction it has limiting weight at least 1/2,
hence exactly 1/2. Two such payments in one row violate the single
bound and in different rows violate the pair bound. This proves
uniqueness in the limit. The conclusion depends on the existence
of the specified cycle, which is not established by the staircase.

## Exactly four rows

The pair bound makes each of u_2,u_3,u_4 at least 1/16.
In fact u_2≥1/12. Select positions 3 and 4 above, so p=δ=u_2
and q=r=0. The maximum suffix sum is zero and the negative-part
sum is 12δ. This strengthens the elementary margins in
[Four62](Four62.md), whose identity (7) concerns the integer
Z_j=T R+P S of [CycleBalance61](CycleBalance61.md).
