# A first variation test for fractional payments

This is a written extension of [Fraction3](Fraction3.md), conditional
on its strip reduction and the earlier fixed-curve argument. No abc
or Vojta input is used. **The exact unrounded bound holds if every
positive limiting share lies in [1/2,15/16] or is 1.** In particular
the local obstruction at 2/3 in that note causes no global exception.
The test below also excludes intervals of smaller shares. It leaves
open some shares near 1 and some below 1/2.

## The necessary polynomial

In a strict failure Fraction3 reduces us to one linear binomial
of rate 1/d with positive root λ. Write b for the limiting share.
With F=1+uT^d and f=F/F(λ), its monic irreducible relation is

    P(T,Z) = Σ P_i(T) Z^i,    P_m=1,   P_0=f^j,   z=j/m,
    deg P_i ≤ A(m−i),        f^max(j−i,0) divides P_i,
    A=dj/m,    B=d−A,        b>AB/d.

At T=λ the polynomial equals (Z+1)^m. Its Taylor coefficient at
order h in T−λ is divisible by

    (Z+1)^max(0,m−floor(h/b)).                              (1)

These statements follow from the first-ideal orders and the weighted
jet conclusion. One may increase rational test shares to b from below
in the latter conclusion, keeping the same minimal relation. The
evaluation has T>λ and Z>0. If j=m then Z is a small multiple of F
by the original factorisation and rates, so m=1, impossible by sign.
Also m=1 alone is impossible by sign.

We may assume j≤m/2. Indeed replace Z by f/Z and use
Z^m P(T,f/Z)/f^j as the new polynomial. This interchanges j and m−j,
and preserves the coefficient conditions, positivity and irreducibility.
It preserves (1) because f/Z+1 has weight at least b at (λ,−1)
with weights 1,b, and f(λ)=1. Only the original evaluation is needed
for the sign.

The parameter λ is transcendental over the rationals. Otherwise it
is fixed rational along the ultrafilter. Apply the original strict
weighted jet count over the rationals with a rational test share
strictly below b. The binomial up to small scalar is now T−λ.
The fixed-curve argument of [DigitStripBound](DigitStripBound.md#the-remaining-fixed-curve)
gives T=Cx^e and Z=G(x) for fixed C>0 and a rational polynomial G
dividing 1+u(Cx^e)^d. Hence G is positive on the positive axis.
A positive fraction of the root power still divides both Cx^e−λ
and G(x)+1 up to small denominators. A fixed nonzero resultant
would preclude this. To force a common positive root, observe
that the odd part of Cx^e−λ is supported on the single moving prime up to o(a) bits, since
T−λ is a small rational multiple of its full power. Every irreducible
factor over the rationals has positive log rate at x and constant
term nonzero, so its evaluation has positive odd log rate too. Two
distinct factors would have common divisor of positive rate, again
impossible by their resultant. The polynomial is squarefree, hence
irreducible. Thus it divides G+1, contradicting positivity.

## Uniqueness and extraction of a root

Two polynomials with the displayed coefficient conditions and (1)
must coincide. At their first different Taylor coefficient h≥1
the difference has Z-exponents only in

    L ≤ i ≤ m−R,     L=ceil(h/B),   R=ceil(h/A).                (2)

Indeed after removing f^max(j−i,0) the allowed degree is
D_i=min(Bi,A(m−i)) rounded down. If D_i<h the earlier coefficients
determine this one since f(λ)=1. But L+R≥h/B+h/A>h/b, so a
nonzero polynomial supported in (2) cannot have the required order
at Z=−1.

In fact gcd(m,j)=1. Otherwise write m=gM, j=gJ with g>1. Construct
H of degree M with the same coefficient conditions for M,J instead
of m,j, starting with H(λ,Z)=(Z+1)^M. Its unassigned coefficients
can always be set to zero in the Taylor expansions of the quotients
by the required powers of f. Suppose H^g agrees with P below order
h, where 1≤h<bM. The order-h difference has support (2), because
H^g satisfies the original coefficient degree and factor conditions
by multiplication. The coefficients of H below h already satisfy
(1) with M in place of m. This follows inductively by comparing
H^g with P at each earlier order, isolating the term containing
the newest coefficient, and using the floor inequality in the
form Σ floor(h_i/b)≤floor(Σ h_i/b).

At h, both P and H^g have coefficient divisible by (Z+1)^(m−M).
For H^g the term of order h arising from a single factor has that
divisor, while all other terms obey (1). Divide the difference
P−H^g at this order by g(Z+1)^(m−M). Its support lies in
[L,M−R] since dividing preserves the least exponent and reduces
the greatest by m−M. This is precisely an allowed adjustment of H
at order h by (2) for the smaller triangle. After adjustment H
obeys its own (1) at h by the same comparison. This finishes the
induction. No more orders of H are required. Now H^g satisfies (1)
at every order by multiplication, so uniqueness gives P=H^g,
a contradiction.

If gcd(m,dj)=1 the only terms on the upper edge of the original
triangle are Z^m and the leading term of f^j. Both are positive
on evaluation, and all lower terms are exponentially smaller.
Thus gcd(m,d)>1 and in particular d≥2.

We can also exclude j=1. Here P_0=f, and for h=1,…,d−1 the Taylor
coefficient in Z has degree at most m−ceil(h/A). Its constant term
is positive. Since h≤d−1≤B whenever m≥d, one has
h/b<h/A+h/B≤h/A+1, so (1) forces the coefficient to be a positive
multiple of (Z+1)^(m−ceil(h/A)). To check m≥d, observe that
d(m−1)<m² by b≤1, giving d≤m+1 for m≥3. The possible d=m+1
is excluded by gcd(m,d)>1. For m=2 the strict inequality gives
d≤3, hence d=2. At h=d only the positive constant term remains.
Thus P is positive for T>λ,Z>0, impossible.

## First variation at a moving centre

Put X=T/λ−1 and t=uλ^d/(1+uλ^d). Then

    f=1+t((1+X)^d−1).

The polynomial exists over the rational function field in t and
is regular at t=0. Indeed at each h solve for the allowed unknown
coefficients (2) using (1). This is a fixed rational linear system
with trivial kernel by uniqueness at that order. Its right hand
side is polynomial in t by induction, since f(0)=1 in X. At h=0
all coefficients are prescribed. The unused equations hold
identically since the sampled t is transcendental. At t=0 the
unique polynomial is (Z+1)^m.

Take 1≤h≤d with h≤ABm/d, so L≤j and R≤m−j. At X^h in the
coefficient of t, divide the coefficient of Z^i by
binom(m,i) binom(d,h). Outside the interval (2) the resulting
values are

    j−i   for 0≤i<L,              0   for m−R<i≤m.              (3)

Indeed at t=0 the quotients by the prescribed factors of f are
constant in X, and outside (2) they have no free coefficient
of order h. By (1) the full list of normalised values comes from
a polynomial in i of degree at most floor(h/b) if that number is
below m. To see this, expand a polynomial divisible by
(Z+1)^(m−r) in the basis Z^k(Z+1)^(m−k), 0≤k≤r, and divide
its coefficients by binom(m,i).

Write x=L−1 and y=R−1. For x+y>0 the top divided difference
on the x+y+2 nodes of (3) is nonzero unless

    j(x+y)=mx.

Indeed up to a nonzero factor its value is
Σ_{i=0}^x (−1)^i binom(x,i)(j−i)(m−y−1−i)!/(m−i)!.
Represent the factorial ratio as the integral from 0 to 1 of
v^(m−y−1−i)(1−v)^y/y!. Summing gives a nonzero common factor
times j−mx/(x+y), using the beta integral, also when x=0.
The exceptional equality is impossible since gcd(m,j)=1
and 0<x+y≤m−2. Consequently a necessary test is

    x+y < floor(h/b)       whenever x+y>0.                      (4)

## Consequences

For b>1/2, use h=1 in (4). It forces A≥1. Equality A=1 would
give j=1 by coprimality. Thus A>1, d≥3, and b>AB/d>1−1/d.
At h=d−1 we have x≥1. If A<(d−1)/(d−2) then y≥d−2,
contradicting (4) since floor((d−1)/b)=d−1. Both tests are
allowed since j≥2 and j≤m/2 give ABm/d≥d. Hence

    A≥(d−1)/(d−2),    d≥4,
    b > 1−1/[d(d−2)^2] ≥ 15/16.

For b<1/2 let r=floor(1/b)≥2. The h=1 test forces A≥1/r,
so b>1/r−1/(dr²). If b>d/(dr+1), the h=d test gives
x≥1 and y≤dr−2, hence A≥d/(dr−1). In this alternative

    b > 1/r−1/[r(dr−1)^2].

Thus for each d≥2 only two narrow ranges remain in this band.
In particular b≤1/r−1/(2r²) is impossible for every d.
The exact reciprocal endpoints are already covered by Fraction3.

This does not prove the unrounded estimate for every share.
I checked the divided difference against its rational factorial sum
in 10,557 cases with 2≤m≤30, 1≤j≤m/2 coprime to m, 0≤x<j
and 0≤y<m−j, omitting x=y=0. The arguments here are on paper
and have not been formally checked.
