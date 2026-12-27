# The lower endpoint cannot have zero short input

Assume x=1/16 and w=0 in the entropy equality draft.
Use units of 1/16 throughout. Then x=h=1, q=7, d≤1.
The merge ratio λ=D/r² is an integer of height one, and
λ² divides D since D and r are powers of the same prime.
Here D has height 17 and r has height 8.

## Three cut levels

There is a multiplier jump f≥4 on one leg. By (2) of
[Floor75](Floor75.md) the other leg has mass ≥f−1≥3.
In all uses of that inequality equality of the two scaled
prefix values is impossible: (3) there would give x=2w.
The reverse mass before f is therefore ≤1. On the other
leg take the first reverse jump g≥2, with preceding mass
at most 2. Applying (2) again forces g≤1 plus the mass
preceding f, since f>2+1 and the total budget is 8.
Thus f=4, g=2, the mass preceding f is one, the other leg
has mass three, and d=0. The product outside g on its leg
has height one. Denote the mass preceding g by j≤1.

The two mass-one groups exhaust the output at the cut just
below 2. Thus g contains a physical payment G of height 2.
The groups together with G exhaust the output below 4.
Use simultaneous cuts as in [Layers64](Layers64.md).

At the cut below 2 the exterior departure W accounts for
one of the two mass-one groups. The return has height one:
P already crosses the cut with height one and the return
either belongs to P or is disjoint. Thus P is proportional
by a positive small rational to the return or the complementary
input. Write Y=P. The two groups are affine polynomials
with positive slopes in Y by the match equations

    m* R*=i* W+B*,     T₁ W=m* T₀+B* N*,
    T₁ R*=i* T₀+B* L*,

where R*,N* are the return and complementary input, W,L*
the departure and complementary output. All other coefficients
are positive small. The output V=W L* satisfies V(0)=T₀.
If P is the complementary input, W and L* both have positive
constant term (use T₁=m* L*−i* N*). The comparison of
labelled products up to small factors is as in Endpoint78.

At the cut below 4 the departure is G. We show that the
return has height 2. Let t≤1 be the common input mass
before its first jump u≥2. If t=1, then P and this prefix
cross the cut and use two units, all in payments smaller
than 2. Otherwise u=2, as follows.

* For f short, use the quadratic comparison at the end of
  Quarter77. The combined denominator has height ≤2+t.
  The approximation error apart from the common tail has
  upper height −4, and the common tail has height −t−u.
  Parity thus forces u≤2.
* For f long, the product comparison in Quarter77 has
  combined denominator height ≤1+j+t. The three errors
  other than the common tail have upper heights −4, −j−2
  and −7, strictly below −1−j−t when t<1. Hence u≤1+j≤2.

These comparisons use the exact identities and parity only,
not the strict hypothesis w>0 of that note. When u=2 its
row contains a payment of height two since P also crosses
the lower cut. Thus at the cut below 4 the return must be
this payment, as a disjoint return would exceed the budget.

Consequently G(Y)=α V(Y)+β with α positive small and β
small, by the second match as in Endpoint78. In addition
G(0)>0: the upper complementary input contains P up to
small factors, and is affine in G. More explicitly it is
(m' V'−T₁')/i' with V' proportional to V. Its polynomial
constant vanishes by reduction modulo P, so the equation
T₁' G=m' T₀'+B' N' gives the assertion.

## A single long input is impossible

At least one affine mass-one group divides a up to small
factors. If P has just one positive row jump, the entering
payment there has height 16 and shares its prime. Composing
as in Cube66 yields

    D=c Y^17+e

with c,e positive small rationals. Since T' r=I T+M a S
and I is small, reduction modulo the affine group gives
λ congruent to a small rational up to small denominators:
reduce D at the root of that affine polynomial and use
T'² D≡λ I² T². As λ has height one it is itself affine
in Y with small coefficients. Now λ² divides D. Polynomial
division over small rationals gives divisibility formally,
since the remainder has degree ≤1 and the divisor height
two. This contradicts the simple roots of c Y^17+e.

In particular P must be the complementary input at the
first match, so both affine groups have positive constants.

## A short quarter

Suppose f is short. Use [Endpoint78](Endpoint78.md) from
the definition of N through its congruence (2). Here m₀
is the short mass-one group, N is positive small and

    N ≡ T' m₀ P ρ    modulo A,

where A is the long multiplier product through g in forward
order. It contains G, and ρ is positive with small denominator
and upper height 1−j. The inverse argument there works with
this weak upper bound: G(0) differs from its value at the
root of m₀, and a common root with m₀ P would contradict
the congruence. Therefore ρ is affine or constant in Y.
For j>0 the constant case contradicts the differing evaluations
as in Endpoint78. The same applies whenever ρ is constant.

For j=0, A is proportional to the full a, itself proportional
to G times the long affine group. Thus T' m₀ Y ρ−N is a
constant multiple of a as a polynomial, by division modulo
the degree-three product. The multiple is positive by leading
coefficients. At zero the left side is negative whereas a(0)
is positive, a contradiction.

## A long quarter

Suppose f is long. Write a=F a₀ with a₀ the reverse group
before f. Composition gives R=F R₀+δ P with δ positive
small, since the initial segment ends in its only substantial
multiplier. The other product m is proportional to G times
the short affine group. By the positive long tail of height
1−1−4=−4 and (1) of Floor75 with error of upper height −7,

    N=T I λ a₀ S−T' m R₀

is positive small. Hence

    M F N=M T' m δ P−I² T² λ+T' J.                         (1)

Since M F a₀ m−T'=P Q I and a₀(0)m(0)>0, F is congruent
to a small rational modulo P. Thus T' J−I² T² λ is affine
in P: it has upper height one and small denominator, and
(1) determines its residue up to small denominators.

Compose the short segment through g in forward order. Modulo
G its offset S reduces to a positive rational σ with small
denominator and height 1−j: the term at g contains all
preceding multipliers and all short extras are small. Hence

    N ≡ T I a₀ λ σ    modulo G.

If j>0, the affine a₀ is invertible modulo the quadratic G
(otherwise a common height-one divisor would divide N up
to small factors). Thus λ σ is affine in P by reduction
and separation, since it has height 2−j<2. This forces j=1,
and σ is small. Therefore λ and then J are affine in P.

If j=0, then S/m=ε+O(2^{(−2+o(1))H_unit}) with ε positive
small from the reverse prefix before g. By Floor75,

    J=−T I λ ε+O(2^{o(H_unit)}),

using J+T' R/a of upper height zero and the reverse
comparison. The error is a small rational since its denominator
is small. Substitution into the affine expression T' J−I² T² λ
gives λ affine, as the coefficient −T' T I ε−I² T² is
strictly negative. Again J is affine. Here H_unit is the
original height unit divided by 16.

In both cases R/(a P) differs from a small rational by a
quantity of upper height −1 since J+T' R/a has upper height
zero. The two positive series of [Sum71](Sum71.md) therefore
force the first long extra jump to have size at least one.
For clarity, that argument only needs the approximation to a
small rational, the nested series, and the dyadic cuts: if
both lists lack first jumps, the two-prefix residue argument
there at arbitrarily small cuts gives a contradiction. If
only one lacks a first jump, it would itself be exponentially
close to a small rational, also impossible. The two initial
prefixes then sum to the comparison value exactly, so both
tails have upper height −1. The entire long extra mass is one.
This is the single-input case excluded above.

Thus x=1/16,w=0 is impossible under the draft hypotheses.
