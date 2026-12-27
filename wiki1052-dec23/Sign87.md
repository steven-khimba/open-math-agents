# Excluding the short-input boundary by a signed residue

Under entropy equality the draft now gives

    x<1/8  implies  w<1/32.
    x<3/32 implies  x+w≤3/32.

Use units of 1/16 below. The first claim only needs the
case w=1/2 by [Half85](Half85.md). Write e=x−1.
In that case [Boundary86](Boundary86.md) gives

    0<e≤1/4,    1≤j=z≤x,    f=4,    d=0,
    e+2(j−1)≤1/4,    t+e≤1/4.

Here j≤x follows from b=4−j≥f−x. The departure W at
the cut below 2 exhausts the short reverse prefix before f.
Let u be the first common extra of size ≥2, with preceding
mass t. We have 2≤u≤2j by [Endpoint78](Endpoint78.md).

## One more cut

First consider any 1<x<3/2 and 0<w≤1/2. As in Opposite82
there is a return R in P of height y≥1 at the cut below 2.
Use the exterior path at that cut, with extra product i₂ of
height y−1. Count the following three disjoint groups:

    I,     P/R,     i₂.

Their heights are w, x−y and y−1. The first two groups
enter the two different legs, the third enters the exterior
path outside the core. All targets are at height at least
one in the limit. Every substantial constituent smaller
than 1/2 fills its source and crosses a good cut just below
1/2. Vanishing constituents are negligible in total by
the small-input estimate for targets bounded away from zero.
Thus if all three groups have individual payments strictly
below 1/2, their sum w+x−1 is at most 1/2. This applies
when w<1/2, proving the second claim once the first is
established (w=0 is immediate).

When w=1/2 the sum exceeds 1/2. Both x−y and y−1 are
less than 1/2. Hence I has a single physical payment of
height 1/2, exhausting I up to small factors. This step
counts the exterior extras even if R exhausts P.

## The short prefix

Return to w=1/2. Write B=S/m and let B₀ be its reverse
prefix before f. It has the exact form

    B₀ = β + α I + γ I/W,

with β,γ positive small rationals and α nonnegative small.
Indeed the multiplier product of the prefix is W times a
small factor. The row containing W is on the descent and
precedes the unique substantial input row in forward order.
In the offset formula of Theta64 the terms through the W
row therefore have the full I up to small factors over W
up to small factors. The intervening terms have I up to
small factors with small denominators. From the input
row onwards the terms have small numerators and denominators.
Within each group the small factors come from common residual
products, so summation preserves small denominators.

Use λ=D/r_merge² of height e, an integer since both payments
are powers of the same prime. Define

    E* = J + T I λ B₀ = A + T γ I² λ/W,
    A  = J + T I λ (β+α I).

Here J is the integer of Floor75 and A has small denominator.
By (1) of Floor75 and the omitted tail of B, E* differs
from E=J+T' R_long/a by upper height max(x−8,x−j−4).
Thus E* has upper height −1/2. The positive last term of
E* has height x−j≥0, so A is strictly negative of height
x−j in absolute value.

## Opposite signs modulo I

Write Y=F/Q₀ for the common prefix before u, with actual
extra product Q₀ of height t. Here F≥0 has upper height t
since d=0. By Quarter77 equation (1),

    B₀ E* − T' Y = T'(K/Q−Y) + error,

where the error has upper height max(x+w−8,x+w−j−4).
This is at most −13/4. The positive common tail has height
−t−u by the first omitted term and d−q<−t−u. Since
t+u≤t+2j≤5/2, the displayed difference is positive.
Consequently

    L = Q₀ (β W+α I W+γ I)(A W+T γ I² λ) − T' F W²

is positive of height 2j−u≤2(j−1), with small denominator.

The lower departure relation of Layers64 is

    T₂' W = m₂ T₂ + B₂ N₂.

I divides N₂ up to small factors by Opposite82. Hence W
is congruent modulo I to W₀=m₂ T₂/T₂', positive of height
j−1 with small denominator. Reducing the expression for L
while keeping A intact gives

    L ≡ W₀² (Q₀ β A − T' F)    modulo I.

The right side is strictly negative. Its absolute upper
height is at most

    2(j−1)+t+x−j = j−1+t+e ≤ 1/8+1/4 < 1/2.

Also 2(j−1)≤1/4. The difference is therefore positive,
has small denominator, and is a multiple of I up to small
denominators despite having height strictly below 1/2.
This contradiction proves the claims. The argument still
assumes the earlier limiting lemmas and leaves other mixed
placements and the finiteness problem unresolved.

## A uniform numerical improvement

In original units, whenever x<1/8 the draft gives

    w ≤ 15/488.

Return to units of 1/16 and assume w>0. If x<3/2, then
x+w≤3/2 by the smaller cut above. Neighbourhood78 and
2w<x give x≥1+w/60. Hence w≤30/61.

For 3/2≤x<2 we give the details extending the residue
bound beyond the boundary. Quarter77 and Endpoint78 still
give j≥1 and 2≤u≤2j<4. The mass r=2−x−w−t is below
1/2. Since b≥f−x and b+j+f≤8, we have

    f−4≤(x−j)/2≤(x−1)/2<1/2.

The two marked common inputs U,V in Consecutive83 still
exist. Indeed the input cut below 4 forces a jump ≥4,
and it follows u. All other inputs apart from U,V have
total mass x+w+t+h+k≤2. The cut below 2 forces a payment
≥2 in U since x+w>1, and the cut below 4 forces a payment
≥4 in V since the other inputs have positive mass.
All inputs are below 8 individually and exhaust the cut
there. On the output side only f can contain a departure
≥4, since 8−f≤4 and the remaining mass is split between
the long leg and the positive short prefix. Hence d₈≤f−4.

The composition and congruence in Seventh84 now apply
unchanged. In its nonvanishing test 2+a'−d₈>1 and
4+b₁+d₈<5<26−r. Thus

    2 ≤ 7d₈+8r ≤ 7(x−1)/2+8(2−x−w),
    9x+16w ≤ 21.

This gives w≤15/32<30/61 in the present units. Dividing
the larger bound by 16 gives the claimed result.
