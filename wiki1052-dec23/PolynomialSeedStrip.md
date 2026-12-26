# A fixed polynomial of a seed divisor

**Proposed theorem.** Use binary logarithms. Let a tend to infinity,
Z a positive integer dividing V(2^a+1) with log V=o(a), and
log Z/a→z. Let G be a fixed nonconstant integral polynomial with
G(0) nonzero and no positive real zero. For any fixed number of
distinct primes q_i=b_i·2^t_i−1 dividing G(Z), with b_i odd positive,
t_i positive and log b_i=o(a), we claim

    Σ t_i ≤ (deg G) z(1−z) a + o(a).                          (1)

There is no restriction on a or the prime factorisation of Z.
This draft builds on [DigitStripBound](DigitStripBound.md) and
[ReciprocalStripCase](ReciprocalStripCase.md). It does not use a
conjectural height bound. The new steps are to impose all conjugate
roots of G in the jets and descend through a reflection in the
two-child case. The latter case cannot be dismissed by comparing
the height of Z with the total child height when deg G>1.

## Application to extra seed inputs

For a unitary perfect n let a=ν₂(n) and p divide F=2^a+1. Write
e=ν_p(n). Suppose e stays bounded, allowing arbitrary other suppliers
to p, and write x=(log p)/a. For every fixed k the sum of the k
largest t_q=ν₂(q+1) among primes q dividing p^e+1 with log of the
odd part of q+1 negligible compared with a is at most

    e x(1−x) a + o(a).                                         (2)

The asymptotic statement means any sequences of at most k such q.
The same is true with ν₂(q^ν_q(n)+1) since it is no larger.
More precisely on the factor Φ_(2d)(p), d|e and e/d odd, replace
e by φ(2d). For any divisor f of e with f≤ν_p(F) one may instead
apply (1) to Z=p^f and G(W)=W^(e/f)+1, obtaining

    e x(1−f x) a + o(a).

These follow by taking subsequences fixing e,f and extracting a
limit of x. In particular a prime with two copies in n and one
copy in F can send at most a/2+o(a) bits to any fixed number of
the indicated primes. In fact for even e each odd q dividing p^e+1 is 1 modulo 4, so t_q=1. A simple seed has the earlier quarter bound.
The size of n is unrestricted. General odd parts, unbounded e and
unbounded lists of individually small returns are outside (2).

## Strip with several centres in the same fibre

It suffices to prove (1) for one irreducible factor of G at a time,
assigning each large prime to one such factor. Write G monic over
the rationals after dividing by its leading coefficient, h=deg G.
Fixed denominators do not affect the large primes. Extract positive
limiting rates τ_i=t_i/a for the retained terms, discarding zero
rates. Assume S=Σ τ_i > h z(1−z), necessarily z>0 by size.

Use the small rational sequence field K, Laurent ring and width D
of DigitStripBound. For the seed impose order k in (X+1,W) with
X=2^a and W evaluated at Z. For each child impose order l in

    (Y_i−1,G(W)),       Y_i=q_i+1.

The normalised cost is at most k(k+1)/2+h S l(l+1)/2. Indeed
over algebraic constants there are h distinct centres in W.
In the Laurent direction the coset count is unchanged. Extension
of scalars computes the rank of these linear equations over K.
The gain is kz+lS since a retained prime cannot divide Z by
G(0)≠0 and distinct primes give coprime divisibility. With
B=z²+S/h take k just above Dz/B and l just above D/(hB).
The cost D²/(2B)+O(D) is below the available D²/(2z)+O(D).
This gives a primitive relation P of degree m in W.

Normalise least Laurent weight to zero and let D₀ be the maximum
upper weight. In the quotient jet comparison for one child let ν
be the average, over Laurent components of Y_i=1, of the **sum**
of orders of P over the h centres. The h jet spaces are a direct
sum after scalar extension. At each centre the image dimension
is bounded by its order times l plus O(1), by multiplication by
the first nonzero homogeneous part. The transverse box argument
of DigitStripBound is unchanged since these are finitely many
fixed centres. Thus D₀/z≤ν. Primitivity prevents P from vanishing
identically in W on any Laurent component, so the sum of orders
is at most m on each. Since D₀≥mz, equality holds everywhere.
P is monic after scaling and at each fibre all its roots belong
to the roots of G, with local orders equal to their multiplicities.

The first ideal comparison of DigitStripBound is unchanged. It
forces P₀=P(T,0) to be a scalar times a fixed nonconstant monic
polynomial in the rational generator T of weight 1/d, with roots
among those of 1+uT^d, X=uT^d. Its degree is N=dmz. Each local
order at W=0 equals its constant-term multiplicity. For irrational
τ_i the first variable varies on a child component, impossible
since P₀ there is a product of m fixed nonzero algebraic constants
up to sign. Thus all rates are rational. Use d least and write

    T=2^floor(a/d),     Y_i=v_i T^h_i,      τ_i=h_i/d,

with u fixed by extraction. The triangle bound is
deg_T [W^j]P ≤ (m−j)N/m.

## Fixed and moving fibres

Write P₀=c f with f monic rational, after fixing multiplicities.
At the roots λ of v_i T^h_i=1 the values c f(λ) are drawn from a
fixed finite set of nonzero algebraic numbers. If one λ is constant
algebraic then all v_i are fixed rational constants by these equations
and relative algebraic closure of the rationals in K. The initial
strict count works over the rationals. The fixed-curve argument of
DigitStripBound using Siegel gives T=C L^r, Z=g(L), with C>0 and
g a fixed rational polynomial positive on the positive axis because
it divides 1+u(C L^r)^d and takes positive sampled values. Division
with remainder gives v_i(C L^r)^h_i−1 dividing G(g(L)) as polynomials.
Its positive root contradicts the hypothesis on G.

Otherwise every λ moves. For each h_i-th root of unity ζ the quotient
f(ζλ)/f(λ) is constant algebraic. Since λ is transcendental over the
algebraic constants the same holds identically, and f(0)≠0 makes the
quotient one. Thus H=lcm(h_i) divides d by invariance of the nonempty
root set. Write f(T)=g(T^H). At the positive λ_i the value
g(v_i^(−H/h_i)) is rational in K. Thus c f(λ_i) lies in K and is algebraic over
the rationals, hence rational. For general G these rational products
need not a priori coincide for different i. To see why they coincide, take
the norm over a fixed splitting field of G over ℚ, treating the
product of the signed roots as an algebraic number there. Each
signed root has the same norm by irreducibility. The absolute value
of any rational product of m such roots is therefore |G(0)|^(m/h).
As f has no positive real zero, all c f(λ_i) have the same sign,
and hence the same value.

Consequently the equal-values argument in ReciprocalStripCase
applies to the monic g, whose roots lie among those of R^(d/H)+1/u
and whose coefficients have denominators supported at two. For
two or more children it gives H=1 and f invariant under reflection
T↦r−T with r>0 rational. Its roots are on two circles with centres
zero and r and the same radius. Thus there are precisely two roots,
a conjugate pair with equal multiplicity j (a single real intersection
would be positive). The positive child arguments are distinct by
primality as in that proof. Since f is a power of a positive quadratic,
there are exactly two of them and they sum to r. With one child,
h₁|d already gives h₁=1 by minimality. In either case the positive
arguments are now in K. At each of them P specialises to G^(m/h)
by irreducibility over K, so h divides m and each local order is m/h.
Indeed any monic factor over K would have algebraic coefficients,
which in this field of rational sequences must be rational constants.

## Reflection descent with two children

Here N=2j. The monic polynomials P(T,W) and P(r−T,W) coincide.
Otherwise they are coprime by irreducibility. Their resultant in W
has degree at most mN by the triangle bounds. Indeed the resultant is weighted
homogeneous of weight m² when coefficients of W^j on both sides
have weight m−j, and their T degrees are at most (m−j)N/m. At the two roots of f both curves
have multiplicity j at W=0. At both positive child arguments the
curves have multiplicity m/h at each of the h roots of G, since
reflection interchanges the two arguments. Local intersection
multiplicity is at least the product of multiplicities. Its sum
over each fibre equals the order of the resultant by monicity.
This would imply

    mN ≥ 2j² + 2m²/h.

But 2/d>h z(1−z) gives 2m²/h>mN−N²/d, while 2j²≥N²/d
since d≥2 (f has two distinct roots). This is impossible.

Thus P descends to U=(T−r/2)². The new relation is monic and
geometrically irreducible, since a factorisation would pull back.
The triangle now has constant degree j and W-degree m. The
constant coefficient has just one root, negative, of multiplicity
j. There is one positive child argument in U, strictly positive
because the original two arguments were distinct. All marked
multiplicities persist because the change of variable is unramified
at those points. The sampled U exceeds the child argument. The
strict inequality gives

    j² + m²/h − mj > 0.

Indeed m²/h > mj−2j²/d. This is the single-fibre situation below.

## One fibre and the real obstruction

Use T again for the base coordinate, including after descent.
Write N for the current constant degree and r_α for the multiplicities
of the constant-term roots. In both cases

    Δ=Σ r_α² + m²/h − mN > 0.

For an original single child this follows from Σ r_α²≥N²/d and
1/d>h z(1−z). The discriminant in W has degree at most N(m−1).
As in ReciprocalStripCase, its order at a fibre covers ramification
plus s(s−1) for each marked point of multiplicity s on that fibre.
At the child fibre one can first Hensel-factor into the h coprime
local blocks of degree m/h and order m/h, since cross-block
differences are units. Subtract these terms at the constant roots and the h points of
multiplicity m/h in the one child fibre. Finite ramification is at most

    N(m−1) − Σ r_α(r_α−1) − h(m/h)(m/h−1) = m−Δ.

Geometric integrality follows from the same rational root test
and characteristic-zero regularity as in ReciprocalStripCase.
By Riemann–Hurwitz finite ramification is at least m−1. Since Δ
is a positive integer it equals one. The curve has genus zero and
one point above infinity, hence is parametrised by polynomials
T=A(x), W=B(x) of degrees m,N over K. The second degree follows
by taking the norm of W. If m,N were both even then Δ would be
even, since Σ r_α²≡N modulo two and m²/h=m(m/h).

In a real closure containing the sample, start at A(x₀)>λ>0,
B(x₀)>0, where λ is the single positive marked argument. If m
is odd A takes the value λ. If N is odd B has a real zero, where
A must be nonpositive since the constant coefficient has no
positive root. Thus in either case A reaches λ. At its first
such point along the segment B must be a real root of G, hence
negative if it exists. This forces an intervening zero of B
with A>0, impossible. This proves (1) subject to the cited strip
and curve arguments.

The proof does not give a single degree-free bound when different
cyclotomic factors are used, since reflection needs identical
multiplicities at both fibres. The preliminary bound (2) sums the
individual factor bounds with their degrees.
