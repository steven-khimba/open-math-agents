# Polynomial values at powers of two

Under the conditional hypotheses of [Shift24](Shift24.md), its
fixed-power conclusion holds for **every fixed nonconstant**
integer polynomial f and all sufficiently large

    a = |f(2^m)|,          m a positive integer.                     (1)

Thus for some η,c>0 depending on f the odd branching or high
rows 𝓑 of Shift24 obey

    Σ_{p∈𝓑, d_p>a^η} log₂ X_p ≥ c a.

For example this covers a=2^(2m)+2^m−1. It also covers some
families with growing coefficients, as detailed below.

## A bounded-degree relation at an arbitrary exponent

Write L=log₂ a and J=log* a. Fix θ>0 and an integer d≥1.
Suppose an odd G|a with G≥a^θ satisfies

    f(2^v) ≡ 0 mod G,             v≥0 arbitrary,
    1≤deg f≤d,                   log₂ ‖f‖₂ ≤ θ L/(16J),            (2)

where the norm is the Euclidean norm of the integer coefficients.
Suppose f has no nonzero complex root ξ with ξ^k rational for
any positive integer k. Then the conclusion holds uniformly in
this family with constants depending on θ,d. We may divide out
any factor X since G is odd. The resulting polynomial still has
positive degree for large a, since a nonzero constant of the
allowed height cannot be divisible by G.

Assume a failure with sufficiently small η,c. Use the reductions
of [Packing22](Packing22.md) and [Audit23](Audit23.md). For one
fixed pair of bounded words there are N distinct positions u with

    0<u,log₂ P≤Y=C₃√(aηL),         N ≫ a/(JY),
    2^u d_u ≡ A_u mod g_u,         g_u|a,   a/g_u≤L^13,

where d_u,A_u are positive odd integers with d_u≤a^η and
A_u≤L. We take one shortest representative at each position
supporting at least three lengths, as in Audit23. The lower
constant is uniform for sufficiently small η,c. That note also
gives G₀|a of index ≤L^27 with ord_{G₀}(2)≤L^(C J). Put
F=gcd(G,G₀). Reduce v to w modulo ord_F(2), so that
0≤w≤L^(C J)=a^o(1) and f(2^w)≡0 modulo F.

Consider all translates u+iw for 0≤i≤J. They lie in [0,2Y].
I claim distinct pairs have separation at least θ L/(8d).
Indeed suppose

    z=u'+i'w−u−iw,             0≤z<θ L/(8d).

The integer 2^w is a common root modulo M=gcd(F,g_u,g_u') of
f and

    Q(X)=2^z A_u d_u' X^i − A_u' d_u X^i'.

No cancellation of denominators was used. We have M≥a^θ/L^53.
If i=i', cancel only the unit (2^w)^i modulo M. The remaining
two coefficients agree by size, forcing z=0 by oddness, so
u=u' as claimed.

If i≠i', the polynomials have no common complex root. Indeed
zero is excluded by f(0)≠0 and a nonzero common root would
have a rational power with exponent |i−i'|. Thus their Sylvester
determinant is nonzero. It is divisible by M, since multiplying
the matrix of shifted coefficient rows by the vector of powers
of 2^w gives zero modulo M, and one coordinate is 1. Applying
the adjugate proves divisibility even for composite M. But
Hadamard's inequality gives

    log₂ |Res(f,Q)|
      ≤ (deg Q) log₂ ‖f‖₂ + (deg f) log₂ ‖Q‖₂
      ≤ θ L/16 + d(z+ηL+log₂ L+1) < θ L/2

for small η and large a. This contradicts the lower bound on M.

Consequently (J+1)N≪_{θ,d}Y/L. Substituting N≫a/(JY)
gives a≪_{θ,d}Y²/L=C₃²ηa. Choosing
η sufficiently small proves the assertion. This case uses the
earlier path and rank inputs but does not require the Kummer
order estimate of Shift24.

## Fixed polynomials including roots with rational powers

More generally, let f be fixed and assume G≥a^θ as before,
G|f(2^v), v=O(L), and f(2^v)≠0. Factor f over the integers
into its content, a power of X and primitive nonconstant
irreducible factors, repeated according to multiplicity.
Since G is odd, the content accounts for only a bounded factor.
The product of the gcds of G with the evaluated irreducible
factors, times the absolute content, is at least G by valuations.
Thus some such factor g with g(0)≠0 has

    G₁=gcd(G,g(2^v)) ≥ a^θ'

for some fixed θ'>0. If g has no root with a rational power,
apply (2). Otherwise choose a root with ξ^k=P/Q nonzero rational
in lowest terms. By irreducibility and Gauss's lemma, g divides
QX^k−P in ℤ[X]. Write P/Q=±2^t B/D for positive coprime odd
B,D and an integer t. Modulo G₁ we obtain

    2^(kv−t) D ≡ ±B.

If B≠D, [Shift24](Shift24.md) applies, including for a negative
exponent by inversion. If B=D then B=D=1. For sufficiently
large a we have kv−t>0 since f(2^v) is a nonzero multiple of
G and f is fixed. Now ord_{G₁}(2)≤2(kv−t)=O(L), covered by
[Audit22](Audit22.md). All choices are from fixed finite lists.

In (1), v=m and L=(deg f)m+O_f(1). The odd part of f(2^m)
has logarithm (deg f−ord_X f)m+O_f(1), by factoring out the
power of X and using the fixed valuation of the remaining
constant term for large m. This gives G of power size unless f
is a monomial. In the monomial case the odd part is bounded
and the sufficient condition in [Binary19](Binary19.md#a-fixed-power-outside-a-sparse-set-of-binary-exponents)
applies vacuously. This proves (1).

## A moving middle exponent

For sufficiently small absolute c₀>0 the conclusion holds
uniformly for

    a=2^(2m)+2^(m+r)+1,        |r|≤c₀ m/J,         r integral.

Take G=a and clear the denominator of X²+2^r X+1 by a power
of two. The resulting integer polynomial satisfies the height
bound in (2) as L∼2m. When r≥2 its roots are real, negative
and of distinct absolute values. They are irrational since
2^(2r)−4 lies strictly between (2^r−1)² and (2^r)². Hence no
positive powers of the conjugate roots agree. When r<0 its
two conjugate roots have modulus one. A rational power would
have to be ±1, making both roots algebraic integers. Their
sum −2^r is a nonintegral rational, a contradiction. The
remaining cases r=0,1 are fixed polynomials already covered by
(1).

## Audit of Shift24

The field-degree test works even at remainder zero because an
odd prime with nontrivial valuation modulo ℓ supplies the full
relative ramification. The exceptional ℓ and the excluded q
are controlled as stated for fixed support. The comparison of
translated positions gives d'/d=R^(i'−i) and the equal-length
run then gives the claimed order divisibility with the inverse
sign on the two powers. The CRT compatibility follows prime
by prime after reducing each order by its gcd with N. I reran
[check_shift24.py](check_shift24.py) and matched the full
[recorded output](shift24.log), including 254 CRT comparisons
and 70,208 translation congruences.

I also checked the new resultant step on f equal to X²+X−1,
X²+4X+1, 2X²+X+2 or X³−X−1 and Q=2^z r X^i−s X^j with
1≤w≤8, distinct i,j in [0,3], 0≤z≤4 and r,s in {1,3,7}.
In all 5,060 cases where M=gcd(f(2^w),Q(2^w)) exceeded one,
the resultant was nonzero and divisible by M, including 480
cases with gcd(rs,M)>1.

The polynomial result leaves arbitrary large-degree relations
and general exponents unresolved. All conclusions retain the
conditional reduction from the row bound to whole-seed paths.
