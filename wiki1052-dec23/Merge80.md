# The merge power cuts off the upper end of the sixteenth case

Under entropy equality suppose x=1/16. Then

    15/476 ≤ w ≤ 9/152.

The lower bound follows from Zero79 and Neighbourhood78. For
the upper bound use units of 1/16 below, so x=1 and 1/2<w<1.
The assertion in these units is w≤18/19.

## A square factor at the merge

By the input cut below 1 a single physical payment accounts
for P up to a small factor: otherwise P and I would together
consume 1+w below 1. Thus the same-prime argument in Zero79
gives

    D=F(P),     F(Y)=α Y^17+β,

with positive small rational coefficients. Put Λ=r²/D,
an integer power of the merge prime l of height 2w−1.
Here height is the limiting log in the new units. In
particular D has height 17 entirely on that prime.

At the cut below 2 the exterior return in Layers64 must be
the payment in P. Indeed it has size ≥1 and a disjoint
payment of this size cannot coexist with P and I. Write
the outgoing products as W,Z (departure and complement)
and the incoming products as R*,N* (return and complement).
Thus R* is proportional to P by a positive small rational.
Put C=N*/I, a positive rational of height 1−w with small
denominator, since the substantial constituents of I cross
the cut. The match equations are

    m* R*=i* W+B*,      T₁ R*=i* T₀+B* Z,
    T₁ W=m* T₀+B* N*,  T₁=m* Z−i* N*.

Here i*,T₀,T₁ are positive small integers. The height of
m* and of B* is ht W−1. Use congruences allowing small
denominators as in Cube66.

## An obstruction for any divisor on the long leg

Suppose an integer A of height p>0 divides a up to small
factors, and modulo A we have

    P ≡ c,      N* ≡ n

for nonzero small rationals c,n with F(c)≠0. We claim

    2w−1 ≤ 17(1−p).                                      (1)

Indeed T' r=I T+M a S gives r C ≡ n T/T'. Squaring and
using r²=Λ F(P) gives

    H=Λ C² ≡ b=(n T/T')²/F(c)    modulo A.

Both P and H have height one and small denominators.
Write P=c+A U, H=b+A V. Then U,V have height 1−p and
small denominators. In particular p≤1. Set L=c V−b U,
so V P=L+U H. At the merge prime H has valuation of
normalised size at least 2w−1, up to negligible factors.
Consequently

    α L^17+β V^17 ≡ 0    modulo Λ.

This uses V^17 F(P)=V^17 D and Λ dividing D. The left
side has small denominator and upper absolute height
17(1−p). If (1) fails it vanishes. Then L/V is a
rational root of F, necessarily a nonzero small rational
by the rational root theorem. Write this root as z.

For precision, measure a rational's l-adic valuation by
multiplying it by log₂(l) and dividing by the height unit.
All nonzero small rationals have negligible such valuation.
Since P−z=U H/V and the valuations of U,V are between
zero and 1−p up to negligible terms, P−z has strictly
positive limiting valuation if (1) fails. Its valuation
is at most (1−p)+1 since H has height one and small
denominator. But F(P)/(P−z) then has negligible valuation
by expansion about z and F'(z)≠0 small. Thus D would have
valuation at most 2, contradicting 17. This proves (1).

## Which outgoing payment can lead to P?

Use the short quarter f≥4 and first reverse long g≥2 as
in Quarter77. Their preceding reverse masses j and p satisfy

    p≥w,     j≥3/2−w,     p+j≤2.

All their preceding physical outputs of substantial size
cross the cut below 2. Thus W, of size ≥1, belongs to one
of the two prefixes, since the complementary budget is at
most 1/2.

If W is long and has height >1, the multiplier containing
it has preceding reverse mass ≥w by TwoSided76. This would
give p>1+w, contradicting p≤1/2+w. Hence a long W has
height exactly one. Now m*,B* are small. The match equations
modulo W give nonzero small residues for P and N*, the
former positive. Apply (1) with A=W to obtain a contradiction.

Thus W is short, j≥1 and p≤1. Take A to be the long
prefix multiplier product of height p, which divides Z
up to small factors. Reduction modulo A gives

    R* ≡ i* T₀/T₁,     N* ≡ −T₁/i*.

In particular P has positive small residue, regardless of
the size of m*,B*. Applying (1) gives

    w ≤ p ≤ 1−(2w−1)/17,

so 19w≤18 as claimed. The argument leaves a nonempty
interval and does not resolve the general problem.

## The first long drop is determined

In fact (1) applies to all of a outside the multiplier at g.
That product has height b−g≤1 by j≥1 and the total output
budget. Thus its substantial constituents all cross the cut
below 2 and belong to Z, since W is short. This gives
b−g≤1−(2w−1)/17 as well.

Let ℓ be the height of the merge extra and k the height of
K. Then k=q−ℓ by the first term of the common series and
the upper bound in TwoSided76 (there k>d). The first long
multiplier jump in reverse order exists and has size

    w+ℓ.

To see this retain the reverse prefix before g, with product
A of height p and offset R₀. Write E₀=J+T' R₀/A as in
Quarter77. By (4) of Floor75 the full expression is positive
of height −w−ℓ. The omitted tail has height 1−p−g<−p
and p≥w+ℓ by the parity bound. Thus E₀ is positive of
height −w−ℓ.

All substantial long extras occur in the single marked row
after g in forward order. Split the retained interval just
before that row. Composition gives

    R₀/A=δ+P B,

where δ is the terminal offset divided by the terminal
multiplier product, small since the marked extra is first
in that segment and all its multipliers are negligible.
The sum B is the reverse series through the preceding part
of the retained interval, with small positive coefficients,
up to small scaling: its denominator divides A times a
small factor. It has upper height zero and total jump mass p.

By the reduction P≡c modulo A with c positive small,

    E₀−T' c B = J+T' δ+T'(P−c) B

has small denominator. Its left side has upper height zero,
so it is a small rational. Thus B differs from a small
rational by a positive quantity of height −w−ℓ. If the
positive jumps have no first one, truncate before a jump
whose preceding mass plus size is less than w+ℓ. The
positive tail would put that prefix strictly closer to
the small rational than its denominator allows. Therefore
a first jump exists. Its preceding prefix is small and must
equal the comparison value exactly, forcing the stated size.

The same merge extra also strengthens (1). Since ℓ≤1/2 by
TwoSided76, the substantial payments forming that extra all
cross the cut below 2. They are powers of the merge prime
and disjoint from I and the return in P. Consequently C
has normalised merge-prime valuation at least ℓ. In the
elimination proof use the valuation of H, at least
2w−1+2ℓ, in place of that of Λ. The same proof applies
since D has valuation 17 and H has height one. Taking the
product outside g gives

    2w−1+2ℓ ≤ 17(1−b+g) ≤ 17(1−w−ℓ).

Thus in original units w plus the merge extra height is
at most 9/152.
