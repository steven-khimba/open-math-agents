# Every fixed odd shift of a power of two

Write a=ν₂(n) for a unitary perfect n and L=log₂ a. Fix θ>0 and
coprime positive odd B,D with B≠D. Suppose there is an odd G|a
with G≥a^θ and

    2^v D ≡ ±B modulo G                                           (1)

for some integer v, with no bound on v. Under the inputs for
[Neighbours23 (1)](Neighbours23.md) there are fixed η,c>0 for
which all sufficiently large such a satisfy

    Σ_{p∈𝓑, d_p>a^η} log₂ X_p ≥ c a.                               (2)

Here X_p=p^ν_p(n), d_p is the odd part of X_p+1 and 𝓑 consists
of odd rows branching to two or more odd primes or sending at
least nine copies to 2. The constants can depend on θ,B,D.

In particular this gives the conditional fixed-power conclusion
for **a=2^m±b for every fixed positive odd b**. When b=1 use
[Audit22](Audit22.md) directly, since the period divides 2m.
More generally any fixed nonzero integer shift works by taking
out its two-part. No divisibility by 15 is needed. The argument
extends [Audit24](Audit24.md) for fixed coefficients. That note
retains a much wider size range for its special coefficients.

The point is that translations that coincide at the same run
length must also coincide modulo many primitive-root primes.
A Kummer field estimate rules this out uniformly in the exponent
of 2. This only bounds one kind of path, not n.

## A uniform order test

Let R=B/D as above, and let S be any fixed finite set of primes
including those dividing 2BD. For x sufficiently large, every
integer w satisfies

    lcm_{q≤x, q∉S, ord_q(2)=q−1} ord_q(2^w / R) > x³.             (3)

All ratios in orders denote units in the prime field. We use the
[Dedekind zeta ERH input](DenseDivisibility.md) and the
[primitive-root density input](ArtinForest.md#inputs-and-provenance).

Suppose the lcm is N≤x³. Fix an odd prime p with ν_p(R)≠0.
Choose ρ=1/20 and a fixed M with 1/ln M<1/4. Use the primes
ℓ in [x^(ρ/M), x^ρ] not dividing N. As in the second moment
calculation of [DenseDivisibility](DenseDivisibility.md),
the fraction by log weight of primes q≤x for which q−1 has
no such divisor is at most 1/ln M+o(1). Indeed exclusion of
divisors of N costs O(x^(−ρ/M) log x) in the reciprocal sum,
the mean divisor count is ln M+o(1) and the variance ln M+o(1).
The density input gives more than one third by log weight with
2 primitive, by partial summation. A positive fraction of the
primes by weight must therefore have 2 primitive and an eligible ℓ.

For each such q, the unit 2^w/R has order dividing N. It is an
ℓ-th power because ℓ is coprime to N. Take r=w mod ℓ in
[0,ℓ−1], and put

    b=2^r D B^(ℓ−1),       K=ℚ(ζ_ℓ,b^(1/ℓ)).

Then b is an ℓ-th power modulo q. The field has degree ℓ(ℓ−1)
**even when r=0**. At a prime over p in the cyclotomic field,
unramified for large ℓ, the valuation of b is −ν_p(R) modulo ℓ,
nonzero for large ℓ. Thus the relative ramification index
is divisible by ℓ. All q considered are prime to 2BDℓ, so
they split completely, by the distinct roots of the two defining
polynomials modulo q and the discriminant of the product basis.

The same product basis gives log |disc K| ≪ ℓ³ log(2BDℓ).
The prime ideal estimate (2) of DenseDivisibility therefore
bounds the combined log weight of these q by

    x Σ_ℓ 1/(ℓ(ℓ−1)) + O_{B,D}(x^(1/2+4ρ) (log x)²) = o(x).

Indeed each split q contributes ℓ(ℓ−1) log q to ψ_K(x). This
contradicts the positive fraction. All bounds are independent
of w since only its remainder r enters. This proves (3).

## Insert the order test in a translation count

Square (1) if necessary, changing B,D,v accordingly. Assume a
failure of (2) for sufficiently small η,c. Use the reductions in
[Packing22](Packing22.md) with W=ηL. We have disjoint whole-seed
paths with one fixed pair of bounded words, of total top log ≫a,
with the implied lower constant uniform for small η,c. They have

    P=2^T d−C,   C+1=α2^h−γ,   T=t+h+b₀,    γ>0,
    j=ν₂(γ)=ν₂(C+1),    u=T−j,     A_h=(C+1)/2^j,
    2^u d ≡ A_h mod g_u,    g_u|a odd,      a/g_u≤L^13,
    0<u,log₂ P≤Y=C₃√(aηL),      h≤C₁ηL,      d≤a^η.

The symbols b₀,α,γ,j are fixed for the pair. Distinct u have
spacing ≫L. For fixed h there is at most one entry per u. All
constants can be taken uniformly over the finitely many pairs.
By [Audit23 (2)](Audit23.md) we may assume an odd G₀|a with
a/G₀≤L^27 and ord_{G₀}(2)≤L^(C₄ log* a). We only need this
existence, not the particular subfamily used to obtain it.

Put F=gcd(G,G₀), so F≥a^θ/L^27. Reduce v modulo ord_F(2)
to obtain 0≤w≤L^(C₄ log* a)=a^o(1). Then 2^w D≡B modulo F.
The reduction is important because we count actual integer
positions, without winding around a circle.

Take H₀ sufficiently large in terms of B,D and the finite word
list. Lengths h<H₀ contribute O(H₀ηa)+o(a) by spacing. Those
with h>L^(1/4) contribute O(ηa)+o(a) since at each u there is
at most one such length by the exponential gap in Binary19.
Fix H₀≤h≤L^(1/4). Use all translates

    u+i w,       0≤i≤h²,       with labels (A_h/d) R^i.

These positions are in [0,2Y] and have separation ≥θL/4.
To prove this, suppose the second exceeds the first by
0≤z<θL/4. The congruences give

    2^z A_h B^i d' D^i' ≡ A_h B^i' d D^i   mod gcd(F,g_u,g_u').

Both integers have log at most z+ηL+h+O(1)+2h² log₂(BD),
less than θL/2 for small η and large a. The modulus is at
least a^θ/L^53. Equality follows and oddness gives z=0. Thus

    u'−u=(i−i')w,       d'/d=R^(i'−i).

Now use the long run itself. Its input has form 2^(t+f)d−C₂
where f,C₂ are fixed by the prefix. For each q≤h/2 with 2
primitive, this is 1 modulo q, since otherwise the run would
hit two multiples of q on distinct prime bases. Exclude from
(3) the primes dividing 2BD(C₂+1). Both d and d' are units at
the remaining q, and comparison at equal h gives

    1 ≡ 2^(t'−t) d'/d = (2^w/R)^(i−i')  mod q.

By (3) at x=h/2 the lcm exceeds h² for H₀ sufficiently large.
Thus i=i', forcing u=u' and the very same entry. This proves
separation. Consequently the number of entries at h is
O_θ(Y/(L h²)). Multiplication by Y and summation over h gives
O_θ(ηa). Including the discarded lengths contradicts retention
by choosing η,c sufficiently small. This proves (2).

## Variable shifts on a fixed set of primes

In fact fix any finite set S₀ of odd primes, any δ>0 and any
integer M₀≥1. Allow varying R=B/D≠1 supported on S₀, with

    log₂(BD) ≤ L^(1−δ),
    ω(gcd_{p∈S₀} |ν_p(R)|) ≤ M₀,

where ω counts distinct prime factors. Then (2) holds uniformly
under (1). For example this treats shifts 3^k with k a prime
≤m^(1−δ)/2 in 2^m±3^k (decreasing δ if needed), and shifts
3^k 5^(k+1) with k≤m^(1−δ), all without assumed factors of a.

To verify (3) uniformly, include S₀ in S and omit the at most
M₀ primes ℓ dividing every valuation of R. For each remaining
ℓ replace b by the positive integer

    b=2^r ∏_{p∈S₀} p^((−ν_p(R)) mod ℓ),

using least nonnegative residues. This represents the same class
modulo ℓ-th powers as 2^w/R. Some prime in S₀ has exponent
between 1 and ℓ−1 and is unramified in the cyclotomic field.
The degree argument remains valid. Now log b=O_{S₀}(ℓ), so the
same discriminant estimate holds independently of R. Squaring
for a negative sign adds at most one excluded prime ℓ and
doubles the log height. Take 0<δ<1, decreasing it if needed.
In the translation count replace L^(1/4) by L^(δ/4).
Above this cutoff the same cluster gap gives at most one entry
per position for large L. Below it 2h² log₂(BD)=O(L^(1−δ/2)).
This proves the assertion.

The analytic input for the splitting count is the prime ideal
estimate of [Grenié and Molteni](https://arxiv.org/pdf/1312.4463#page=2)
under the ERH hypothesis specified in DenseDivisibility. No
pair-correlation or conjecture about prime values of shifted
exponentials is used.

## Exact finite test for arbitrary ratios

For any positive reduced odd ratio R and finite set Q of primes
where 2 is primitive and R is a unit, let b_q be the unique
exponent modulo m_q=q−1 with 2^b_q≡R modulo q. Then

    min_w lcm_{q∈Q} ord_q(2^w/R)
      = lcm_{q,r∈Q} g_qr / gcd(g_qr,b_q−b_r),    g_qr=gcd(m_q,m_r).

Indeed the orders divide a given N simultaneously precisely when
w≡b_q modulo m_q/gcd(N,m_q) for every q. The generalised Chinese
remainder theorem gives pairwise compatibility precisely when
g_qr/gcd(N,g_qr) divides b_q−b_r. Equivalently every term on
the right divides N. This proves both attainment and minimality.

For example, even allowing R to vary arbitrarily with a, the proof
of (2) works if log₂(BD)≤L^(1−δ) and this test exceeds h² for
all H₀≤h≤L^(δ/4), using the primes ≤h/2 outside the exclusions
for each possible prefix. Use the positive ratio after squaring
for a negative sign. This is a sufficient test, not a necessity
at each h.

[Reproducible checks](check_shift24.py) verified the formula against
all w in a full period in 254 small examples, computed eight order
minima using primes up to 2000, and tested 70,208 translation
congruences ([output](shift24.log)). These are finite checks only.

## Larger exponents on the fixed support

For each fixed positive integer k one may also replace L^(1−δ)
in the fixed-support result by L/log₂^(k) L, where the denominator
means k iterated binary logs. Take the new upper cutoff for h
to be (log₂^(k) L)^(1/4). The translated labels still cost o(L)
extra bits. Above the cutoff only O_k(1) lengths fit at one u.
Indeed two successive gaps give h_{i+2}≥2^h_i at large lengths,
and two more binary exponentiations than k already take the
cutoff above L for sufficiently large L. Thus the deleted cost
is O_k(ηa)+o(a), which can still be absorbed.
