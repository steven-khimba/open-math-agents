# A positive lower bound for the long input

In the entropy equality setup of [Top64](Top64.md), write
x,w,q,b,c,d,K as in [Distance66](Distance66.md). We claim

    h=max(x,2w) ≥ 1/16.

Consequently x>1/32 by [Lift70](Lift70.md). If w<1/32
then x≥1/16. This also excludes q>7/16 since x>w implies
x+w≥h. This argument does not require the x=1/2 exclusion.

## A comparison of the two reverse sums

Suppose h<1/16. By [Summary65](Summary65.md), d≤h.
In particular q=1/2−x−w>d and K has upper height q.
Write M=l C, λ=D/r², and use [Theta64](Theta64.md) with
the unequal weights as in Top64. Put

    J=T I λ r−M m R,     r J=I P K−M S R.

Then J has upper absolute height x, and its denominator divides
the denominator of λ, of height h−x since D,r are powers of
the same merge prime. There is an exact comparison

    T' R/a−T I λ S/m = (I² T² λ−T' J)/(M a m).              (1)

The error on the right has upper height x−1/2. Each side
being compared on the left has height x. Indeed the initial
descending rows have negligible extras and the terminal rows
negligible multipliers. Alternatively use the split into descent
and ascent and a term at the minimum band.

Read each sum backwards through its multipliers. A prefix with
preceding multiplier mass p has denominator dividing the actual
prefix multiplier product, before the external factors T' or
T I λ. Before a positive jump f the omitted scaled tail has
height exactly x−p−f on either side. All substantial extras
lie after the marked row in forward order and hence occur in
its numerator. Later reverse terms have no greater numerator
height, with subexponential term count.

Let the two prefix masses be p,j and the next jumps f,g,
respectively, allowing a full sum with the corresponding
next size infinite. If the two scaled prefixes are unequal,
clearing denominators and applying (1) gives

    min(p+f,j+g,1/2) ≤ p+j+h.                               (2)

## A quarter jump forces equality

By the quarter cut there is a jump f≥1/4 on one leg since
d<1/4. Use this leg first in (2), interchanging the lists
if necessary. Let p be its preceding mass, and C the other
leg's total. Compare to the full other sum. If the prefixes
agree, keep this pair. Otherwise p+f≤1/2 gives C≥f−h.
Consequently C>1/8 and p≤1/4−C≤h.

In this latter case the other leg has a jump ≥1/8 by the cut
at 1/8. Choose its first such jump g, with preceding mass
j≤1/8. Now f>j+h and g>p+h, while p+j+h<1/2. Thus (2)
fails and the two prefixes agree. In both cases each list
is full or truncated before a jump of size at least 1/8.

## What equality implies

Return to long and short order. The unscaled prefixes are
R₀/a₀ and S₀/m₀ for actual terminal intervals of rows,
including the entire leg in the full-sum case. They are
nonempty because the terminal suppliers have negligible
multipliers. Their scaled equality is

    T' m₀ R₀ = T I λ a₀ S₀.                                (3)

Neither offset is divisible by the merge prime. Indeed each
suffix ends in D or r and its entering payment and all row
extras use other bases. Any merge-prime factors in the
multipliers are internal and divide the small defect.
Taking valuations at the merge prime gives x=2w and λ small.

The gcd estimates of Top64 apply to these suffixes. A common
factor of a₀ and R₀ divides the suffix extras times its
entering payment, whose bases belong to selected rows.
Any such multiplier factors are internal and small. The same
holds for m₀ and S₀. Also gcd(a₀,m₀) and gcd(a₀,I) are
small, the latter by internality. Equation (3) therefore
forces both a₀ and m₀ small. Both preceding masses vanish.

Thus w>0 since x>0.

## The common offset is too small

A second exact identity, using T' r=I T+M a S, is

    J+T' R/a=(I P K+I T R/a)/r.                            (4)

The right side is strictly positive and of upper height −w,
since x+w+q=1/2 and x+w<1/2. The long prefix R₀/a₀
differs from R/a by zero or a quantity of height ≤x−1/8.
Thus J+T' R₀/a₀ has strictly negative upper height. It has
small denominator by (3) and the definition of J, so vanishes.
If the long sum is full this already contradicts (4).

Otherwise compose up to and including the omitted jump
and then through the retained suffix. This gives

    R=a R₀/a₀+δ P

where δ is the offset of the omitted initial segment divided
by that segment's extra product. Only its denominator needs
to be small, which holds since the jump is on the descent.

Substituting J=−T' R₀/a₀ into its definition and using
M a m−T'=P Q I gives

    T I λ r = P (Q I R₀/a₀+M m δ).

The bracket has small denominator. But P is coprime to I r
since the long, short and merge bases are disjoint. Since
T and both parts of λ are small, P has height zero.
This contradicts x>0 and proves the claim.

## A restriction outside the small-input range

There is a useful version of the last step without any matching.
Let k=ht K and suppose w>0. For every reverse long multiplier
jump f>h with preceding mass p,

    p ≥ 1/2−h−k.                                            (5)

In particular if d≤q then p≥min(w,x−w)>0. Also the full
long mass satisfies b≥1/2−h−k.

Indeed the right side of (4) has height x+k−1/2.
The denominator of J+T' R₀/a₀ has upper height h−x+p.
If p<1/2−h−k and f>h, both (4) and the omitted tail are
strictly smaller than the reciprocal of that denominator.
Thus J+T' R₀/a₀=0. As above, this gives

    T I λ r = P (Q I R₀/a₀+M m δ).

Clear denominators by the denominator of λ, a₀ and the
omitted extra product. The numerator of λ is a power of
the merge prime, coprime to P. The gcd of a₀ and P is
small by internality. This is again impossible. Taking the
whole long sum uses positivity in (4) directly.
