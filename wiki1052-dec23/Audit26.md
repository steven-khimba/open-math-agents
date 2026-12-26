# Growing polynomial degrees and signed trinomials

Use the hypotheses and fixed-power conclusion (2) of
[CrossLengths25](CrossLengths25.md). Write L=log₂ a and J=log* a.
For every fixed ε>0 there is a constant c₀>0 such that the
conclusion holds uniformly for all sufficiently large

    a = |2^(dm+b) ± 2^(rm+c) ± 1|,                                 (1)
    1 ≤ r < d ≤ L^(c₀/J^ε),       gcd(d,r)=1,      m≥1,
    0 ≤ b,c ≤ √L.

The two signs are independent and all parameters in (1) are
integers. In particular with b=c=0 it suffices that the two
positive exponents divided by their gcd be at most L^(c₀/J^ε).
The threshold η and the constant in the row bound are fixed
before d grows. This extends [Audit25](Audit25.md) beyond
bounded degree. General unstructured exponents remain open.

## A relation of growing degree

Fix θ>0 and ε>0. Suppose an odd G|a with G≥a^θ satisfies

    f(2^v) ≡ 0 mod G,          v≥0 arbitrary,
    1≤deg f=d≤L^(c₀/J^ε),     log₂ ‖f‖₂≤2√L,                     (2)

where f is an integer polynomial of coefficient Euclidean norm
‖f‖₂ and f(0)≠0. Suppose no complex root of f has a positive
integer power in ℚ. For sufficiently small c₀ depending on θ,ε
this implies the fixed-power conclusion uniformly.

Assume failure with sufficiently small η and row lower bound.
Use the retained positions of [Audit23](Audit23.md) as in
[Audit25](Audit25.md). There are N≫a/(JY) distinct positions
0<u≤Y=C₃√(aηL) carrying ratios b_u=A_u/d_u with

    1≤A_u≤L,        1≤d_u≤a^η,        A_u,d_u odd,
    2^u d_u ≡ A_u mod g_u,      g_u|a odd,       a/g_u≤L^13.

Their prime valuation vectors have rank s≤C_ε J^ε by
[Packing22](Packing22.md#arbitrarily-small-powers-of-j-in-both-repetition-bounds).
As in [Neighbours23](Neighbours23.md), work on their real
span with norm Σ_p |z_p| log₂ p. The vectors lie in a ball
of radius 2L. Cover it by at most (C_θ d)^s balls of radius
θL/(64d), by comparing volumes of balls of half that radius
around a maximal separated set. Keep a ball with at least
N/(C_θ d)^s positions. For any two of these positions,

    b_u'/b_u=B/D in lowest terms,        log₂(BD)≤θL/(32d).

The small ratio permits a resultant of degree d. In detail let
G₀|a be the odd divisor from Audit23 of index ≤L^27 and order
at most L^(C J). Put F=gcd(G,G₀) and reduce v modulo ord_F(2)
to w≥0 in the least residue range. For each kept u form all

    u+iw,          0≤i≤K=⌊L^(1/3)⌋.

These integers lie in [0,2Y] since w=a^o(1). If the directed
gap z=u'+i'w−u−iw satisfies 0≤z<θL/(16d), then

    2^z A_u d_u' (2^w)^i ≡ A_u' d_u (2^w)^i' mod M,
    M=gcd(F,g_u,g_u')≥a^θ/L^53.

Reducing the two coefficients by their gcd k leaves modulus
M'=M/gcd(M,k)≥a^θ/L^55. Indeed gcd(M,k)≤A_u A_u' since
gcd(M,d_u')=gcd(M,A_u'). Thus 2^w is a common root modulo M'
of f and

    Q(X)=2^z D X^i−B X^i'.

For i=i' the unit power cancels and the coefficients agree by
size, forcing z=0 by oddness, so u=u'. Otherwise the resultant
is nonzero since a shared root would have a rational power.
The adjugate argument of Audit25 gives M'|Res(f,Q). Yet

    log₂ |Res(f,Q)| ≤ 2K√L + d(z+log₂(BD)+1) < θL/2

for large a. This proves separation for all distinct pairs.

Counting translates yields

    K N/(C_θ d)^s ≪_θ d Y/L,      K ≪_θ J d (C_θ d)^s.

This is impossible. Indeed the log₂ of the right side is at
most (1+C_ε)c₀ log₂ L + O_{θ,ε}(J^ε+log₂ J), so choose
(1+C_ε)c₀<1/4. The proof uses the earlier rank estimate,
without requiring any bounded prime support for the ratios.

## Removing the roots with rational powers

For (1) use f(X)=2^b X^d ± 2^c X^r ± 1. We show uniformly
that the factor consisting of all roots with rational powers
has degree at most 96, including multiplicity.

On each circle centred at zero the two nonconstant terms have
fixed absolute values and fixed nonzero sum at a root. Hence
there are at most two ordered pairs of term values, by the
intersection of two circles with distinct centres. Each pair
determines the root by gcd(d,r)=1. If ξ^k is rational for
positive k, all conjugates of ξ lie on this circle. Thus ξ
has degree at most two. If nonreal, its conjugate is its
complex conjugate and ξ/conj(ξ) is a root of unity in a
quadratic field. Its order is among 1,2,3,4,6, since its
sum with its inverse is a rational algebraic integer in
[−2,2]. Therefore ξ lies on one of the 24 rays of arguments
jπ/12, which include both real rays.

On each ray the real part of f is a real polynomial in the
radius with nonzero constant term and at most two further
monomials. Its derivative has at most one positive zero unless
the polynomial is constant. Thus each ray contains at most
two distinct roots. Every nonzero root has multiplicity at
most two because the nonzero roots of f' are simple. This
proves the degree bound.

In fact every such ξ satisfies ξ^24=2^t for an integer t with
|t|≤24b. Its primitive irreducible polynomial has leading
coefficient dividing 2^b and constant coefficient ±1 by Gauss's
lemma. Thus for real rational ξ the claim follows directly.
For a nonreal quadratic ξ its squared modulus is the absolute
norm, a reciprocal power of two, and its argument lies on the
indicated rays. A real quadratic root with rational power has
its distinct real conjugate of the same absolute value, hence
opposite, and the same norm argument applies.

Factor f=h g over ℤ with h the product of those primitive
irreducible factors, counted with multiplicity, and g the rest.
The content of f is one. If |h(2^m)|≥a^(1/4), some irreducible
factor H of h has |H(2^m)|≥a^(1/384). This is an odd divisor
of a. Since H divides the primitive binomial obtained by
clearing denominators in X^24−2^t, the order at this divisor
divides 24m−t. Here t≤0 by the norm argument, and m=O(L) since
2^(dm+b)≤a+2^(rm+c)+1 and c≤√L. More explicitly if m>√L+2,
the second term is at most one quarter of the first, forcing
m≤L+1. Thus [Audit22](Audit22.md) applies with uniform constants.

Otherwise |g(2^m)|≥a^(3/4). Its degree is positive and the
coefficient height bound in (2) holds for g. To check this
without a factor-height estimate, all roots of h have modulus
at most one and |h(0)|=1. The reciprocal expansion at infinity
of each monic linear factor X−ξ has coefficients ξ^j of modulus
at most one after extracting X^(−1). Multiplying at most 96
such series gives coefficients through index d bounded by
(d+1)^96, and the reciprocal leading coefficient of h has
absolute value at most one. Since f has only three terms,
division gives ‖g‖₂≤3√(d+1)(d+1)^96 2^√L. Its logarithm is
at most 2√L for large L. Apply (2) to this g with θ=3/4,
v=m and G=|g(2^m)|. This proves (1).

As a finite check I factored the 972 signed polynomials with
2≤d≤9, 1≤r<d coprime to d, and b,c in {0,1,2}. I selected
all linear factors and all quadratic factors AX²+BX+C with
B² in {0,AC,2AC,3AC}, the possibilities for conjugate ratio
of order 2,3,4,6. All 140 selected factors divided the predicted
binomial 2^(−t)X^24−1. The maximum selected degree with
multiplicity for any polynomial was three.

## Audit of CrossLengths25

I found no error in the Stepanov or witness arguments. On the
least occupied block the exponents are distinct and below q,
so the falling-factorial determinant is a unit. The number of
linear conditions is bounded by t b²+t(t−1)/2<b⁴. In (3)
two distinct eligible candidates at the same m would each
supply the other's missing witness, so the count of failures
uses at most one q per m. The Kummer estimate applies to T
after removing its sign and two-part. In (4) the possible zero
of λ_r does not affect determination of h modulo r−1 because
the coefficient T remains a unit. The exponent reduction at
the end keeps every required residue modulo the valuation gcd.
I reran [check_cross_lengths25.py](check_cross_lengths25.py)
and matched [the recorded output](cross_lengths25.log).

The new trinomial argument uses the path and rank estimates and
the geometric reduction already stated in the earlier notes.
It does not rely on the two-prime test of CrossLengths25.
