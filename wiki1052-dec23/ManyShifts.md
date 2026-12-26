# A polynomial count for seed divisors with several nearby shifts

Use binary logs, F=2^a+1 and L=⌈log a⌉. Select at most one power
P of each odd prime p dividing F, with P dividing F. Consider

    P w = M ∏_{i=1}^k (B_i 2^t_i−1) − 1,
    t_i=c_i u+b_i,       0≤b_i≤H,       Z=M w ∏ B_i.                (1)

Here M≥2, w,B_i,u are positive integers and the c_i are fixed
positive integer slopes. Take one representation per selected row.
By translating u one can assume at least one b_i<c_i.
More precisely, increase u by min_i floor(b_i/c_i), reducing the
offsets. The slopes can vary within any fixed finite list.

**Uniform power saving.** For H≥1, Z≤z and H+log z≤a^(1/3),

    Σ log P ≪ z H^(k−1) [a(H+log z)]^(4/5) a^o(1).             (2)

The constant and o(1) may depend on the slopes. For example, with
two children and bounded coefficients, gaps up to a^(1/9−ε)
account for o(a) bits for every a, including powers of two.
This extends [PatternSpacing](PatternSpacing.md) and gives an
every-exponent complement to the average in [SeedBoxes](SeedBoxes.md).

**With unitary perfection.** Let a=ν₂(n). Assign each nonseed odd
prime to any one odd supplier of a copy. For a seed p use its full
power P in F and Pw in n. The children q of p have q=B_i 2^t_i−1,
t_i=ν₂(q^ν_q(n)+1). Absorb all unassigned copies and the binary
factor of the successor of Pw into M. For any fixed δ>0, if
rows of the shape (1) with H≤L² carry Σ log P≥δa, then

    log n ≥ 3a + Ω(√a L / √(H+L)).                              (3)

Here Z is unrestricted. In particular the one-child case costs
Ω(√(a log a)), as do boundedly many children within O(log a)
of fixed multiples of a row-dependent index. If log n≤3a+O(√a),
any fixed number of children with such errors o(log² a) accounts
for o(a) seed bits. These claims allow any number of rows and
unrestricted shapes elsewhere. They leave gaps between indices
of order √a and general branching open.

## A determinant for a varying divisor of one fixed integer

The main step is independent of primality of the children. Let
G be an integral polynomial of fixed degree d≥1 with nonzero
constant term. Suppose its coefficients have absolute values
at most 2^J with J≥1. For a fixed G consider distinct u in a
band U≤u<2U such that

    P divides both G(2^u) and F,      log P≥U/2,

where the prime powers P have distinct bases. Uniformly as
J=o(U), U=o(a), the count is

    ≪_d (1+aJ/U²)² a^o(1).                                       (4)

This reverses the roles of the moving and fixed quantities in
[OrderGap](OrderGap.md#counting-long-shifts-at-fixed-b).
An algebraic root permits an arbitrary fixed degree in place
of an affine divisor.

### Choosing a root for each row

Let l be the leading coefficient. For each p fix an embedding of
the splitting field in an algebraic closure of the p-adics, with
valuation normalised by ν_p(p)=1. Factorising G(2^u) there gives
a root α such that

    ν_p(2^u−α) log p ≥ (log P−J)/d ≥ U/(3d).

In particular α is a p-adic unit at this embedding. Partition the
rows by this choice among at most d roots. In each part work over
K=ℚ(α), whose degree is at most d. Put

    k=floor(a/u),     j=a−ku,     X=2^u/α,     Y=−2^j α^k.

The values X−1 and Y−1 have valuation at least U/(3d log p):
for the second use 2^a+1≡0 modulo P and factor the difference
of kth powers. The same holds for X^t Y^v−1 for t,v≥0.

### A low-degree polynomial relation

Let V be a sufficiently large integer depending on d, and take

    D=ceil(V²(1+aJ/U²)),      n₀=(D+1)(V+1)−1.

Both D and n₀ are O_d(a) for large a. In the application U is a
positive power of a. For the general statement, if U≤a^(1/4)
then (4) follows by counting integers, so take U>a^(1/4).
Take a small fixed ε>0 depending on d. Split the rows into boxes
of widths

    εU/D in u,        εU/V in j,        εU/(VJ) in k.

There are O_d(D) occupied boxes, since k is monotone and has
range at most a/U. In particular the joint partition in u and
k uses the sum of their interval counts. The j partition costs
only a constant.

In one box take any n₀ rows. Form the square matrix of columns
X^t Y^v−1 for 0≤t≤D, 0≤v≤V, (t,v)≠(0,0). For each raw monomial
including 1, write

    X^t Y^v = (−1)^v 2^r α^s,      r=tu+vj,     s=vk−t.

For each monomial take the minima r_i,s_i across these rows.
Normalise the determinant by multiplying by 2^(−R) α^(−S), with

    R=Σ r_i−max r_i,       S=Σ s_i−max s_i.

Indeed every nonzero determinant in the column expansion uses
all but one of the raw monomials, since repeated columns vanish.
After this normalisation each surviving permutation term has
nonnegative exponents of 2 and α, bounded respectively by

    E₂=2εn₀ U+2(D+V)U,
    Eα=ceil(εn₀ U/J + D + Va/U).

This uses the variation within the box and the range of the
omitted minimum. Multiply further by l^Eα, obtaining an algebraic
integer Z₀, since lα is integral. At each row prime the normalising
powers of 2 and α are units for the chosen embedding, and l is
integral. Thus if Z₀≠0 the absolute norm to ℚ has log at least

    n₀ U/(3d).

Indeed the p-adic valuations of all other conjugates of the
algebraic integer are nonnegative, and these row primes are distinct.

Every complex conjugate of α has modulus ≤1+2^J. Hence the same
log norm is at most

    d (E₂ + 3J Eα + log(n₀!) + n₀).

Choose V large and ε small depending only on d. Dividing the
parenthesis by n₀U gives at most

    5ε + 2/V + 2/D + 3J/(VU) + 3aJ/(DU²) + o(1)
      ≤ 5ε + 2/V + 5/V² + o(1),

which contradicts the lower bound. Thus every such minor vanishes.
If fewer than n₀ rows occur we already have O_d(D) in this box.
Otherwise the columns give a nonzero polynomial relation in X,Y
over K valid on the whole box. It is formally nonzero because
the nonconstant raw monomials are distinct.

### Counting indices on the relation

Fix one embedding over 2. Write λ=ν₂(α), so |λ|≤J from the
leading and constant coefficients (both lα and G(0)/α are
integral). Put x=u−λ. At a row, ν₂(X)=x and ν₂(Y)=a−kx.
If C_tv is the nonzero coefficient of a term of the relation,
its valuation after evaluation is

    ν₂(C_tv) + t x + v(a−kx).

At least two different terms must attain the minimum.
For each fixed v the candidate terms minimise the affine
functions ν₂(C_tv)+tx. The lower envelope changes at most D
times, as its active slopes decrease strictly at a change.
Set aside the O_d(D) values of u where any layer has a tie.
The resulting O_d(D) intervals each have at most V+1 possible
terms, one for each nonempty layer. This saves one factor D
over counting all pairs of terms.

For a competing pair from distinct layers we obtain

    (Δt−kΔv) (u−λ) = −aΔv−Δν₂(C).

Here k>D eventually, since D U/a≪_d U/a+J/U=o(1).
Also u−λ>0. The right side is a fixed nonzero rational for
each realised pair. Multiply by a common denominator e≤d for
the valuation group of K at this embedding (the ramification
index). Then eu−eλ divides a fixed nonzero integer of size
O_d(a), by the left side and k≤a/U. The divisor bound gives
a^o(1) indices per pair. Thus each box has O_d(D) a^o(1)
indices. Summing over boxes and roots proves (4).

## Summing the polynomial count

For fixed coefficients and offsets in (1), use

    G(x)=M ∏ (B_i 2^b_i x^c_i−1) − 1.

Its degree d=Σ c_i is fixed and its constant term is nonzero
since M≥2. The coefficient log bound J can be taken to be
C_d(H+log z) with C_d large. We have

    du−O_d(J) ≤ log P ≤ du+O_d(J),
    u ≪_d J+√(aJ).

For the second inequality use [AggregateSpacing (3)](AggregateSpacing.md#one-row-with-arbitrary-arity)
with x=u. For fixed w and G the index determines P. Summing
log P over u≤(aJ)^(2/5) costs O_d((aJ)^(4/5)) by the first
inequality and J≪_d a^(1/3). Above this cutoff, J=o(U)
and U=o(a) uniformly in all relevant dyadic bands. By (4)
their individual costs are at most

    O_d(U (aJ/U²)²) a^o(1),

since U≪_d√(aJ). These sum to at most (aJ)^(4/5) a^o(1).
There are O_d(H^(k−1)) normalised offset tuples. The number
of tuples of M,w,B_i with product ≤z is O_d(z(1+log z)^(k+1))
by summing reciprocals. For z≤a this proves (2). For z>a,
use Σ log P≤log F instead.

## Unrestricted coefficients in the unitary case

Suppose (3) fails on a sequence, with S=√a L/√(H+L).
Here √a ≪ S ≤ √(aL). By [InternalPayments](InternalPayments.md)
the possible negative error is O(√(a/L)), so on a subsequence
log n=3a+o(S). In its notation the number of odd rows and
log(W V H_T) are o(S), where H_T is the product of odd outputs
on rows of binary cost at least three. This follows exactly as
in [OrderGap](OrderGap.md#applying-the-count-to-unitary-perfect-numbers),
with S replacing R.

The sum of log Z over all the selected rows is o(S). Indeed
all seed primes have binary cost at most two and are in the
low-cost set J of InternalPayments. The w divide the excess
inputs to those rows, of total log ≤log(WV). All copies sent
to J are covered by W. Unassigned copies sent to high-cost
targets q are bounded in product by ∏ q^(ν_q(n)−1) over that
set, with total log O(log H_T) by odd-exponent lifting.
The assigned B_i for those targets are bounded by their odd
outputs, and those for targets in J are bounded by q and
hence covered by W. The binary factors in M cost at most
two bits per row. Assignment ensures each target is used once.

* For Z≤a^(1/10), (2) costs at most a^(9/10+o(1)) bits since
  H≤L².
* For Z>a^(1/10) there are m=o(S/L) rows. Apply
  AggregateSpacing (3) to each with its own log Z in J.
  Cauchy–Schwarz bounds the sum of log P by

      O_d(Σ log Z + m√(aH) + √(a m Σ log Z)) = o(a),

  as S√(aH)/L≤a and S√(a/L)≤a.

If deviations from positive integer multiples of an integer
index are two-sided, translate that index down by ⌈H⌉ and
increase the offset bound to O_d(H+1). Rows where this leaves
a nonpositive index have all t_i=O_d(H+1), contributing only
O_d((H+1)S)+o(S)=o(a). The proof works unchanged for any fixed
multiple of L² as the upper limit on H.

This contradicts the assumed δa bits. The proof of (3) is
uniform over the assignment. All asymptotic arguments here
are written mathematics and have not been formally checked.

## Local controls

An integer replay expanded G for k=1,2,3, slopes in {1,2},
normalised offsets in {0,1,2}, M in {2,4,6}, all B_i=w=1
and u=1,…,6. All 3,942 evaluations agreed with the product.
Among them 1,373 gave an odd prime power greater than one with
even order of 2. In the 1,369 cases with a equal to half this
order and a>u, substituting α≡2^u modulo P gave Y≡1 as required.
Separately, for a in {21,47,105}, (D,V) in {(1,1),(2,1)} and
n₀ consecutive rows starting at u=4, all 4,464 checks of the
two lower exponents R,S over ordered selections of n₀ raw
monomials passed. These checks cover arithmetic steps only.
