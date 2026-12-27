# Excluding x=1/16 when 0<w≤1/32

Assume entropy equality as in [Quarter77](Quarter77.md).
First keep s=1/8, 0<w<x<s, h=max(x,2w), X₀=x+w.
Use the short jump f≥2s, reverse preceding mass j,
and the first common extra u≥s with preceding mass t.
Then

    s ≤ u ≤ 2j+h−x < 2s.                                  (1)

Indeed the final quadratic comparison in Quarter77 has
denominator height at most D=2j+h−x. We have j≤s−w
by the long parity bound and the combined cut, so D<2s
since h<x+2w. The combined denominator including the
common prefix has height at most D+t. The common tail
after the peak has upper height d−q. To check it is negligible,
use d≤s−j−w from the two jumps and the long parity bound.
Then d+D≤s+j−w+h−x<3s, while q−t≥3s.
Also D+t<3s, and

    f−j−h−w−t ≥ 2s−(s−w)−h−w−(s−X₀)=X₀−h>0.

Thus the only possible separation term is the common tail
at u itself, giving (1).

## The endpoint budgets

Now measure heights in units of 1/16, so s=2, x=h=1,
0<w≤1/2, and the total budget is 8. Here w is rescaled too.
By Quarter77, j≥1 and the opposite long mass b≥f−1≥3.
Consequently

    j=1,   b=3,   f=4,   c=5,   d=0,   u=2.

There is one long multiplier jump g≥2, with preceding
mass p≥w in reverse order. Write m₀ for the short reverse
prefix product before f and S₀ for its offset. Set

    N=T' m₀ R−T I λ a S₀,      λ=D/r².

This is positive small. Indeed (1) of Floor75 approximates
T' R/a by T I λ S/m with error of upper height 1−8=−7.
The omitted scaled short tail has height 1−1−4=−4 and
positive sign. Multiplying by a m₀ adds four. The denominator
of λ is small since 1−2w≥0.

In forward long order take the segment through the row at g.
Write A for its multiplier product, P₀ for its extra product
and R₀ for its offset. The extra product P₀ is small since
the marked row is on the descent. Composition gives

    N ≡ T' m₀ P ρ    modulo A,     ρ=R₀/P₀.                (2)

Congruences allow small denominators. Here A has height 3−p
and ρ is positive with small denominator and upper height
3−p−g, since the offset omits the last multiplier. If g>2
the right side has height at least 2 and strictly below
3−p. It cannot equal N or differ by a nonzero multiple of A
up to small denominators. Thus g=2. In particular ρ has
upper height 1−p<1.

## Two exact matches

Use simultaneous cuts just below 2 and 4 as in Layers64.
A small factor or small rational here always has numerator
and denominator of log o(H) in the original scale.

The short prefix m₀ and all long multipliers outside the
jump g each have mass one. Their substantial payments cross
the cut below 2 and exhaust its output. Thus g consists of a
single physical payment G of height 2 up to small factors,
since no positive constituent below 2 is possible. The
common extra at u=2 likewise contains one payment of height
2: otherwise its constituents together with P and I would
exceed the input allowance below 2. And P itself contains
one physical payment of height 1, since I already contributes
w>0 below 1. This last assertion uses the cut on physical
payments, even if the row extra products are split.

At the cut below 2 the exterior departure has height ≥1 and
therefore accounts for one of the two mass-one groups. The
return is the payment in P: the other inputs have remaining
mass one, including w>0 in smaller payments to the short leg.
The path has small multipliers and extras by Layers64. With
Y=P as variable, both outgoing groups are therefore affine
with nonzero slopes over small rationals. Explicitly, with
physical departure W, complementary output L and return R*,

    m* R*=i* W+B*,     T₁ R*=i* T₀+B* L.

Here T₀ is the positive core difference and T₁ the expanded
difference. R* is proportional to Y by a small rational.
Thus m₀ is affine in Y. The exact core output V=W L is
quadratic and V(0)=T₀>0 by the two displayed equations
(or the core identity). The zero z of m₀ satisfies V(z)=0.

At the cut below 4 the preceding two groups and G exhaust
the output. Hence the exterior departure is G. The return
is the physical payment at u, since it crosses this cut
and the additional inputs P,I together exclude a disjoint
payment of height ≥2. Again this is a match with small
coefficients. The complementary output is proportional to V
by a positive small rational since the same two labelled
groups cross both cuts. Applying the same two equations to
this match gives

    G(Y)=α V(Y)+β,      α>0,

with small coefficients. In particular G(0)≠G(z). These
group comparisons use endpoint filling and negligible total
vanishing payments as in Distance66.

## An inverse modulo the quadratic

Since G divides A, (2) also holds modulo G. The polynomial
G(Y) cannot vanish at 0 or z. Otherwise Y or m₀(Y) divides
G(Y) over small rationals, and (2) would make the nonzero
small N divisible up to small denominators by a number of
height one. Thus T' m₀(Y) Y is invertible modulo G(Y).
Its inverse has degree ≤1 with small rational coefficients,
by the fixed-degree Euclidean algorithm.

Multiplying (2) by that inverse and reducing gives
ρ ≡ L₁(Y) modulo G(Y), where L₁ has degree ≤1 and small
coefficients. Both sides have upper height at most one,
whereas G has height two. They are equal at the physical Y.
As ρ has upper height strictly below one, the linear term
must vanish and ρ is small.

Finally (2) implies the polynomial T' ρ m₀(Y) Y−N is a
constant multiple of G(Y). Indeed the remainder of polynomial
division has degree at most one and small coefficients,
and vanishes at the physical Y by the same separation. It
therefore vanishes formally. The multiple is nonzero by
degree. Evaluating at 0 and z now forces G(0)=G(z), a
contradiction.

This eliminates the endpoint for 0<w≤1/32 in the original
units. The cases w=0 and 1/32<w<1/16 at that endpoint
are separate.
