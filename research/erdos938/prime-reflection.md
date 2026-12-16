# Reflection and exclusion in prime degree

**Conditional result for the 23 family.** In the minimal parametrisation
over the actual conic x²−23y²=2, no infinite algebraic intruder branch
has prime degree p≥13 with p≠23. This uses the homogeneous binary
radical inequality in [the cover reduction](covers.md). The argument
here is algebraic once the factorisation and gaps are given.
The reflection proof uses no enumeration.

## The finite-field problem

By [the prime-degree reduction](prime-covers.md), work over the
algebraic closure of the residue field in characteristic p. Write
h=(p−1)/2. The quartic H is monic with four distinct nonzero roots,
and

    L=H^h=A+z^p B,      deg A, deg B ≤ p−2,
    R=4z^(p−1)B/L has residue 1 at each root of H.

We prove that a map z↦λ/z exchanges the roots in two pairs.

The Wronskian A′B−AB′ is a nonzero constant times H^(h−1) by the
degree count in [the reduction](prime-covers.md). Thus for a nonzero k

    (B/L)′ = k L/H^p,      H B′ + H′ B/2 = k.

Equivalently the second identity follows by inserting the split of
L into H L′+H′L/2=0: the low and high parts overlap only in a constant
after shifting by p, since their possible degree p+1 cancels.
In particular B is nonzero at all four roots.

Let I,V be the primitives of A,B of degree ≤p−1 with zero constant.
Set J=I+z^p V. Its derivative is L and its coefficients in degrees
0,p,2p vanish. For each root r,

    J(r)=−H′(r)^p/(4k).

Indeed the principal part of B/L at r equals

    k (I(z)+r^p V(z)−J(r)) / (H′(r)^p (z−r)^p).

Differentiation recovers the principal part of kL/H^p since H^p
is (z−r)^p H′(r)^p modulo (z−r)^(2p). Both principal parts before
differentiation have orders less than p, so equality of derivatives
suffices. Multiply by 4z^(p−1). In the residue only the constant
−J(r) in the numerator contributes, since the coefficient of
(z−r)^(p−1) in z^(p−1+j) is zero for 1≤j≤p−1 in characteristic p.
Now use the prescribed residue 1.

## Moving the four roots

Among polynomials J of degree ≤2p the conditions J′=H^h and
J(r)=c H′(r)^p at the four roots, with c unspecified, give uniqueness.
Two choices differ by a quadratic in z^p, which cannot agree with a
nonzero multiple of the cubic H′(z)^p at four distinct values of z^p.
This also forces the quadratic to vanish when the multiple is zero.

Write z=(a w+b)/(c w+d), with determinant Δ=ad−bc nonzero. We use
new letters here independent of the preceding proportionality constant.
If N(w)=q(cw+d)^4 H(z) for a nonzero q, the transformed primitive is

    J_N(w)=q^h Δ^(-1)(cw+d)^(2p) J(z).

Its derivative is N^h and its values at the roots are proportional to
N′(w)^p since N′(w)=q Δ(cw+d)² H′(z) there. We choose coordinates so
no root is at infinity.

Put N(w)=w⁴+αw²+1. Such a choice exists: the double transpositions
of four points preserve their cross ratio and give a Klein four group
of projective transformations. Conjugate one involution to w↦−w.
A second commutes with it and must interchange 0 and infinity (the
only nontrivial diagonal involution is already taken). A scaling makes
that second involution w↦1/w. The roots form a free orbit, giving the
claimed normal form with α²≠4. In what follows write z for this new
coordinate.

Since J_N′=N^h, the coefficient at index p−1 of N^h vanishes.
Split N^h=A+z^p B anew and put V=∫B with zero constant as before.
By evenness and reciprocity, B is odd and

    J_N(z)=z^p (V(z)−V(1/z)).

In fact the right side is a polynomial with the correct derivative
by reversing the coefficients of N^h. It is odd and changes by the
factor −z^(−2p) under inversion. On the four roots, N′(z)^p has
exactly the same transformation rules, so the ratio is constant.
Uniqueness proves the formula. Its values at the roots are nonzero
by the original residue identity and covariance.

## Separating the orbits

Let u,v denote the two distinct images of the original 0 and infinity
in the new coordinates. They are zeros of the binary form J_N of degree
2p. Its coefficient of X^p Y^p in the basis formed by these two
points is zero as well, by the original three missing coefficients.
The statements are independent of rescaling either basis vector.

For finite u,v the middle coefficient of the substitution
J_N(uX+vY,X+Y) in homogeneous notation is

    (u^p−v^p)(V(v)−V(u)).

Indeed write J_N=I+z^p V as above, homogenising I,V separately to
degree p, and use I(u)=−u^p V(u), I(v)=−v^p V(v). If one point is
infinite, the middle coefficient is V of the finite point since
both I and V have degree less than p. Thus in either case the two
points have equal V-values, assigning zero to infinity.

Here is the separation identity. For every finite nonzero zero z
of J_N put s=z²+z^(−2), t=s+α and v₀=V(z)=V(1/z). Then

    8 k v₀ = (α²−4)^p / (s+α)^p,

where k is the nonzero constant for the new quartic. To verify this,
N B′+N′B/2=k as before, with k nonzero since otherwise B/N^h
has zero derivative but has poles of orders less than p and is
proper and nonzero. Thus (N B²)′=2kB. The leading coefficient of B
is 1, and B is odd, so parity, degree and the constant term give

    N B²=2kV+z^(2p).

Put Y=zB(z), Z=z^(−1)B(1/z). The split of N^h gives Y+Z=t^h.
We have t≠0 since no root of N is a zero of J_N. Also

    tY²=2kv₀+z^(2p),    tZ²=2kv₀+z^(−2p).

Subtracting and squaring gives t(Y−Z)²=(s²−4)^p/t^p. Adding
t(Y+Z)²=t^p now proves the identity.

Consequently nonzero finite zeros have nonzero V-value and this
value determines s by injectivity of Frobenius. The fibre of s consists
of z,−z,1/z,−1/z with possible coincidences. The remaining pair
0 and infinity is also exchanged by inversion. Thus some nonidentity
member of the Klein group exchanges u and v. Back in the original
coordinate it must be z↦λ/z, and on the quartic roots it is a
double transposition. In particular H(0)=λ².

## Lifting reflection without a rank computation

Return to the unramified local field of the prime-degree reduction.
Write W=F²D³ monic, with f=deg F=2p−6 and deg D=4. Its two gaps
are at indices 1 through p−1 and 3p+1 through 4p−1.
Since the four residue centres have one D root apiece, we have

    F=D^(h−1)+(p/2)C,   deg C<f,
    W=D^p+pD^(h+2) C+(p²/4)D³ C².

The reduction of C is determined by H. Indeed D^p modulo p² depends
only on H, so two choices give a difference H^(h+2)δC supported at
index 0 and indices p through 3p. Its derivative is a multiple of z^p
and H^(h+1) and has degree at most 3p−1. It must vanish, and the
original difference is then a polynomial in z^p of degree ≤3p
vanishing at four distinct roots, hence zero.

Moreover C modulo p is coprime to H. The reduction of W′/(pW) is R,
as seen by expanding the weighted partial fractions about the lifted
centres in [the residue argument](prime-covers.md#a-second-necessary-condition-on-the-quartic).
Explicitly the coefficient of (z−β)^(−j−1) in a group is its
j-th centred moment divided by p. Only j<h survive. Alternatively
the reduced expression has denominator H^h and the two defining
expansions at zero and infinity, giving the same uniqueness argument.
Its numerator over H^h is

    H^(h−1)H′+H C′+(3/2)C H′.

The full pole order h at each root proves the coprimality.

Fix D(0) as well as H. If two different pairs (D,C) lift the
same reduction with these data, divide their difference by the
highest common power p^j, j≥1, and reduce. The corresponding change
in W divided by p^(j+1) reduces to

    E=H^(h+1)((H^(h−1)+(3/2)C)δD+HδC).

Here and in this expression C represents its reduction. Higher terms
vanish by the binomial theorem, including for j=1. The support of E
is confined to 0 and p through 3p. The infinitesimal substitution
z↦az followed by making the polynomials monic gives another such
variation, from (zD′−4D,zC′−fC). Its E is the reduction of
(zW′−4pW)/p and has nonzero constant −4H(0)^p.
Subtract a multiple to remove the constant of E. The remainder is
divisible by z^p H^(h+1) of degree 3p+2, hence is zero. The map
from variations to E is injective by coprimality and deg δD<4.
Thus the only variation is dilation. But dilation changes D(0)
by −4H(0), so even that variation is zero. This proves uniqueness.

In a finite unramified extension choose a scaling ρ reducing to a
square root of λ and satisfying ρ⁴=D(0), by Hensel. Replace z by
ρz and make the factors monic. Now D(0)=1 and its reduction is
reciprocal. Reversing the factors and making them monic preserves
the gaps, D(0) and both reductions. Uniqueness forces exact reciprocity
of D. This is an algebraic identity since ρ is algebraic over K.
Thus in the original coordinate the four odd roots are paired by a
common product in characteristic zero.

## Consequence for the 23 family

By [the four-root argument](reflection.md#it-suffices-to-reflect-the-four-odd-roots)
the reflection on D gives reflection of Q with the positive sign
since the scaled D has constant 1. In detail the five overlapping
inverse-series coefficients force the scaled F to reverse up to
sign. The resulting reflection parameter μ satisfies

    μ^(2p)=η^(−2m₀),    μ^e∈K,

where e is the gcd of the exponents of the Laurent polynomial Q.
Here gcd(e,p)=1 by minimality, and e divides 4 because the four
nonzero odd roots occur in orbits under multiplication by e-th roots
of unity. Hence e=1 or 2. Comparing units gives p|m₀. If e=2,
μ² is positive in the chosen real embedding since p is odd and
(μ²)^p is positive. In either case μ=±η^(−m₀/p).

The [positive and negative projections](reflection.md#reduction-of-the-reflection)
apply with n=p and q=m₀/p, an odd integer. They use just the odd
degree and the parametrisation x=P_p(P_(m/p)(5)), not divisibility
of p by 23. The [shifted-centre test](shifted.md) and
[integer test](centred.md) allow only degrees 7 and 15. Neither is
a prime ≥13. This contradicts the existence of the branch.

For p=23 an infinite degree-23 branch over the actual conic pulls
back to degree one on the seed conic after choosing a component.
Indeed v^23=η^((m−m₀)/2) gives v=η^(k−k₀) on the hits, hence Q is
a fixed Laurent function of the seed unit. This is the separate
[degree-23 exclusion](torus-finish.md), with its own finite checks.

This result concerns a fixed algebraic relation's components. It
does not exclude arbitrary composite degrees or intervening numbers
depending on the index without a fixed relation.

## Verification

[OrbitIdentity.lean](OrbitIdentity.lean) checks the elimination giving
the separation identity, the polar coefficient algebra after substitution,
and cancellation of a shared nonzero value. [Axiom audit](OrbitIdentity.log).
It does not formalise the curve or lifting arguments.

Two finite tests predate the general separation identity. In the normal
form, write J_N=z^p(z²−z^(−2)) T(s) and U(s)=V(z)+V(1/z). For all
roots α of the missing coefficient the tests compute in the quotient
by (s²−4)T(s). Independence of U through U^(h+1) implies nonzero
distinct values on distinct roots. The tests explicitly find h distinct
parameters in the quadratic field, exhausting the degree-h polynomial.
[Python](orbit_probe.py) checked through p=73 and [C++](orbit_direct.cpp)
through p=251, 3,012 parameters at 52 primes. The logs are
[here](orbit_probe.log) and [here](orbit_direct.log). These finite
tests concern the auxiliary finite-field problem only.

~~~sh
bash check.sh OrbitIdentity
python3 orbit_probe.py > orbit_probe.log
clang++ -O3 -std=c++17 -Wall -Wextra orbit_direct.cpp -o /tmp/e938_orbits
/tmp/e938_orbits > orbit_direct.log
~~~
