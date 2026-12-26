# A growing number of binary terms and of nearby children

All logarithms are binary. Write a=ν₂(n) for a unitary perfect n,
F=2^a+1, L=⌈log a⌉ and R=√(aL). The following two estimates allow
growing counts in different places.

1. In [GrowingSparse](GrowingSparse.md), the allowed number of
   binary terms per sum can grow to a small multiple of L/log L.
   For ordinary sums of powers of two the gain above 3a improves
   to Ω(R/√k). At the top of this range it is Ω(√(a log L)).
2. For seed rows with children near multiples of one index,
   even an unbounded number of children per row costs Ω(√(a log L))
   if the mean absolute deviation is O(log L) and these rows
   carry a positive fraction of the bits. This uses a separate
   extension of [ManyShifts](ManyShifts.md).

Neither result assumes a path bound. Arbitrary dense binary
representations and widely scattered children remain open.

## 1. Binary representations of seed powers

Fix δ,H>0, 0<ε<1/2. For sufficiently large a take

    1 ≤ k ≤ ε L/(100 log L),       S=R/√k.

Select at most a^(1/2−ε) distinct primes p dividing F such that
their exact powers P in F have Σ log P≥δa. Suppose each P is a
ratio of two positive sums each of at most k terms c·2^j,
with integral 0≤j≤Ha and positive integer c. Then

    log c ≤ H S  throughout   implies   log n ≥ 3a + Ω(S),         (1)
    log c ≤ H R  throughout   implies   log n ≥ 3a + Ω(R/k).       (2)

The constants may depend on δ,H,ε. There is no restriction on
the number of prime divisors of the successor of any such power.

### The count for one integer

Let N=Σ c_i 2^A_i have h≤2k positive terms with exponents ≤Ha
and coefficient logs ≤(H+1)R. For fixed odd 1≤B≤a and a band
U≤u<2U with U≥√(a/L), count the indices satisfying

    B·2^u−1 divides N.

The count is at most

    2^((2+o(1))h log L + O(h)) a^o(1) ≤ a^(ε/8).                 (3)

For h=o(L/log L) it is a^o(1). The idea is to select separated
sums of the A_i directly. This avoids repeated changes of
coordinates in [OrderGap](OrderGap.md#counting-long-shifts-at-fixed-b).

### A set with few extra translates at a finer scale

Use m=2000h and ρ=10^6. Begin with C₀={0}. Set

    D_j = L^8 ρ^(m−j),        r_j=10 D_j U.

Starting with C_j, greedily add points from C_j+{A₁,…,A_h}
whose distance to all points already present exceeds r_{j+1}.
Call the resulting set C_{j+1}. It contains C_j, has separations
>r_{j+1}, and every translate lies within r_{j+1} of a point
in it. All its elements are sums of at most j+1 of the A_i.

For some 0≤j<m we have |C_{j+1}|≤1.01 |C_j|. Otherwise

    1.01^m < |C_m| ≤ binomial(m+h,h) ≤ (e·2001)^h,

which is false. Write C=C_j, E=C_{j+1}, D=D_j, r=r_j,
s=r_{j+1}. These sets have size 2^O(h), D=L^8 2^O(h)
or smaller with D≥L^8, and s=10^(−5) D U.

Mark an old centre y in C as bad if within 4DU of a new point
in E∖C. Each new point marks at most one old centre because
the old separations exceed 10DU. Consequently at least 99%
of C is good. We use long strings of monomials only at the
good centres. This prevents accidental equalities of exponents
between old and new centres.

### Columns and boxes

For each y in E choose once and for all a representation
y=Σ v_i(y) A_i with v_i≥0 integral and Σ v_i≤m. At each u put

    k_i=floor(A_i/u),    j_i=A_i−uk_i,
    K_y=Σ v_i(y) k_i,    J_y=Σ v_i(y) j_i,
    X=B·2^u,             Y_y=2^J_y B^(−K_y).

Modulo q=B·2^u−1 we have X≡1 and Y_y≡2^y. Use the raw monomials

    Y_y for y in E,       X^t Y_y for good y and 1≤t≤D.

Use the following columns, each zero modulo q:

* (X^t−1)Y_y for each good y and 1≤t≤D.
* For every x in C choose z_i in E with |x+A_i−z_i|≤s,
  and use the column

      Σ_i c_i 2^(⌈s⌉+x+A_i−z_i) Y_{z_i}.

  Its reduction is 2^(⌈s⌉+x) N.

These columns are independent as formal linear combinations of
the raw symbols. After comparing positive powers of X, in the
second group the largest z_i used for x lies within s of
x+max A_i. These pivots increase strictly with x and have
positive coefficients. Thus if g is the number of good centres,
there are n₀=Dg+|C| columns and only l=|E|−|C|≤0.01 |C|
more raw monomials.

Each raw entry is 2^α B^β with α=tu+J_y, β=t−K_y. Uniformly

    0≤α≤3DU,       |β| log B ≤ (D+mHa/U)L = o(DU).

Split u into intervals of width U/(200D), each j_i and k_i log B
into intervals of width U/(200m). The latter h coordinates
k_i log B are all monotone, so their joint partition has at
most O_H(1+h m L²) intervals, using aL/U≤UL². When B=1 use
one interval. The total number of boxes is at most

    O_H(D(1+h m L²)) · (401m)^h.

Within a box each α and β log B varies by at most U/100.

### Vanishing and counting

For n₀ rows in one box clear denominators by scaling by B^K,
K=m⌈Ha/U⌉. For each raw monomial take the minima α_i and β_i
on those rows, and set Z=Σ_i(α_i+(K+β_i)log B). A nonzero
determinant has log absolute value at least

    Z − (3+o(1)) l D U + n₀(U−1).

Indeed every row is divisible by its q. In a nonzero term of
the column expansion distinct raw columns are used so at most
l minima are missed. More explicitly every surviving determinant
is divisible by 2 to at least Σ α_i−3lDU and B to at least
Σ(K+β_i)−l(K+D), rounding down or using zero when necessary.
These factors are coprime to every q.

Conversely, using the variations in the box gives an upper bound

    Z + n₀ U/50 + |C| (2⌈s⌉+(H+1)R) + o(n₀U).

The permutation and expansion cost is at most n₀ log(n₀(h+2)),
which is o(n₀U). Since lD≤0.01 n₀/0.99 and R/U≤L, the bounds
contradict one another. Thus if there are at least n₀ rows
in the box, a nonzero rational relation on the raw symbols
holds throughout it.

At each row two distinct terms attain the minimum 2-adic
valuation. For that pair, with c the difference of valuations
of their nonzero coefficients,

    0 = c + Δy + (Δt−ΔK_y)u.

The multiplier of u cannot vanish. If y is the same, then
Δt≠0. If both centres have only t=0, equality of K_y would
give |Δy|≤2mU<s, impossible. In every other case with distinct
centres one is good, and equality would give
|Δy|≤2(D+m)U<4DU, again impossible. Thus u divides the fixed
nonzero integer c+Δy of size O(DU+mHa) whenever realised.
We may suppose U≤2Ha+2(H+1)R+2log(2h) by the size of N.
The divisor bound now gives a^o(1) indices per pair.
The raw symbol count is a^o(1), so summing over boxes proves
(3), with room in the exponent.

### Total weight of many divisors of one or more successors

Suppose (1) or (2) fails along a sequence. Write T=S for (1)
and T=R/k for (2). In either case √(a/L)=o(T). As in
[GrowingSparse](GrowingSparse.md#the-total-weight), using
[InternalPayments](InternalPayments.md), on a subsequence
log n=3a+o(T), the number of odd rows is o(T), and the
selected rows send ≥δa−o(a) bits to distinct simple targets
q=B·2^u−1 with Σ log B=o(T). For each source writing P=A/C
as assumed, its full power in n is P w with log w=o(T),
so every such q divides N=wA+C.

Put W=S for (1), W=R for (2). By the circular-gap argument of
GrowingSparse, each such index satisfies

    u ≪_H kW + √(ka log B).

Those with u<√(a/L) contribute o(a) by row count. Those with
B>a^(ε/4) have count M=o(T/L), so their total is

    O_H(kWM + √(kaM Σ log B)) = o(a),

using kWT≤aL and kT²≤aL. For the others (3) and O_H(L) bands
give at most a^(1/2−ε+ε/4+ε/8+o(1)) targets. Each has
u≤a^(1/2+o(1)), contradicting Σ u≥δa−o(a). This proves both
claims.

## 2. Arbitrarily many children near multiples of an index

Let ℓ=log L. Assign each odd nonseed prime q to one supplier of
one copy. As in [ManyShifts](ManyShifts.md), write for a seed p

    P w = M ∏_{i=1}^k (B_i 2^t_i−1) − 1,
    Z=M w ∏ B_i,         A=k+1+log Z.

Here P is the exact power of p in F and Pw its full power in n.
The children q_i=B_i 2^t_i−1 are distinct, with
t_i=ν₂(X_{q_i}+1) and X_q=q^ν_q(n). The integer M includes the binary part
and all odd factors not assigned here.

Fix a positive integer C and δ>0, take 1≤H≤ℓ². Suppose selected
rows with k≥1 have Σ log P≥δa. On each selected row suppose
there is a real x≥0 and integers 1≤c_i≤C with

    Σ_i |t_i−c_i x| ≤ kH.

There is **no bound on k**. Then

    log n ≥ 3a + Ω_{δ,C}(√a ℓ/√(H+ℓ)).                             (5)

In particular mean deviations o(ℓ²) on each row carrying such
a combined share force (log n−3a)/√a to tend to infinity.

### Cost per child or a short polynomial

Put T=√a ℓ/√(H+ℓ), so √a≪T≤√(aℓ). Suppose (5) fails.
The accounting in [ManyShifts](ManyShifts.md#unrestricted-coefficients-in-the-unitary-case)
then gives Σ A=o(T) along a subsequence. By
[AggregateSpacing (3)](AggregateSpacing.md#one-row-with-arbitrary-arity),

    log P ≪_C A + √(a k (A+kH)).                                  (6)

Indeed the sum of the slopes is ≤Ck, log(Ck)≪_C k, and
log P≤Σ t_i+log Z.

For k≥√L at least half the children satisfy |t_i−c_i x|≤2H.
These have at most C(4H+2) possible t_i. Since the pairs
(t_i,B_i) are distinct, at least k/4 of all children have

    B_i ≥ k/(4C(4H+2)).

Consequently A≫_C kℓ. The same bound holds for k<√L
if log Z>L/10. On all these rows (6) gives in total

    ≪_C (1+√a √(H+ℓ)/ℓ) Σ A = o(a).

It remains to consider 1≤k<√L, log Z≤L/10. Write
u=floor(x)−⌈kH⌉, so b_i=t_i−c_i u satisfies
0≤b_i≪_C k(H+1). If u≤0 or u≤a^(2/5), then
log P≪_C √L a^(2/5)+L(H+1) and the total over all such
rows is o(a), using the row count o(T).

For the remaining rows fix the coefficients, offsets and slopes.
There are at most a^(1/10+o(1)) choices. Indeed with
z=a^(1/10) there are at most z(1+ln z)^(k+1) tuples of
M,w,B_i by summing reciprocals, and at most
(O_C(k(H+1)))^k slope and offset tuples. The associated polynomial

    G(X)=M ∏ (B_i 2^b_i X^c_i−1) − 1

has degree d≤C√L, nonzero constant term and coefficient log
bound J=O_C(L(1+ℓ²)). For u>a^(2/5) we have log P≥u/2,
and (6) gives log P≤a^(1/2+o(1)), hence u≤a^(1/2+o(1)).
In each dyadic band U≤u<2U the following uniform extension
of [ManyShifts (4)](ManyShifts.md#a-determinant-for-a-varying-divisor-of-one-fixed-integer)
bounds the number of indices by

    (1+aJ/U²)² a^o(1).

Since log P≤du+O_C(J), summing over the bands gives at most
a^(4/5+o(1)) bits per tuple. For each fixed tuple u determines
P. Summing over tuples costs at most a^(9/10+o(1)), proving (5).

### Uniformity in the polynomial degree

For completeness the parameters in the algebraic determinant
of ManyShifts may be taken as

    V=1000(d+1)³,   ε₀=1/V,   D=ceil(V²(1+aJ/U²)).

Use ε₀ in the widths of its boxes. The norm lower bound divided
by n₀U is 1/(3d), where n₀=(D+1)(V+1)−1. The upper bound
after this division is at most

    d(5/V + 2/V + 5/V² + O(J/U + log(n₀)/U)),

which is smaller throughout the stated bands. Indeed J and d
are bounded by powers of L and U≥a^(2/5)/2. The number of
boxes is at most a power of L times D by monotonicity of the
quotient coordinate. At most d roots are used. In counting
the possible minimum valuations, the V+1 envelopes have at
most D changes each, hence there are O((1+VD)(V+1)²)
candidate pairs and exceptional indices per box. The condition
floor(a/u)>D holds uniformly as DU/a≪V²(U/a+J/U)=o(1).
The integers in the final divisor test have size at most
a times a power of L, including the ramification index ≤d.
This gives the claimed uniform estimate.

Both sections are written arguments. They use no conjectural
input. The uniformity of the two determinants and the passage
to unrestricted arity merit independent review.

### Finite checks

A deterministic Python replay (random seed 1052) tested 585
greedy extensions with h=1,…,6, five or fewer scales of ratio
10^6 and synthetic exponents at several decimal scales. All
23,994 translated points were covered, the largest assigned
centres in each extension were distinct, and the bound on bad
centres held with 1,454 such marks in total. Another 4,776
synthetic lists with k≤199 checked the elementary cofactor
threshold. These checks do not certify the determinant estimates.
