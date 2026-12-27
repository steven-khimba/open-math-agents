# Two affine expressions exclude the last case below 3/32

Under entropy equality the draft now forces x≥3/32.
In particular the common input satisfies q≤13/32.

By [Short89](Short89.md) it suffices to exclude w=0 and
x=5/64. Use units of 1/16. Thus x=1+e with e=1/4.
We keep e visible to show which inequalities are strict.

## The same outputs at two cuts

The equality data of Short89 give j=1+e, p=0, b=3−e,
f=4, g=2, d=0. The departure W below 2 has height one
and belongs to the reverse short prefix m₀. Write Z for
the complementary output at that cut. The departure G
below 4 has height two and belongs to g. Write Z₄ for
its complementary output.

The short prefix and the long multipliers outside g have
masses 1+e and 1−e. Every substantial constituent fills
a target below 2, so the two groups exhaust the output
below 2 and also exhaust Z₄. In particular

    Z₄ = μ W Z,     C = Z₄/m₀,

where μ is positive small and C has height 1−e and small
denominator. These are comparisons of actual labelled
products, allowing the negligible factors of Distance66.
Both path excesses at 4 are zero (d₄=a=0). By the local
path equations in [Layers64](Layers64.md),

    G = η (W Z−k)                                           (1)

for η positive small and k a small rational of either sign,
possibly zero. Indeed m₄ B₄ Z₄ equals T₄' i₄ G plus
T₄' B₄−m₄ i₄ T₄, with all coefficients small.

## An exact lift

Use N and ρ of [Complement88](Complement88.md). Here
N is positive small since b+x−f=0. The rational ρ
has small denominator and height exactly 1−e. The term
at g in its initial offset contains all earlier multipliers
of mass b−p−g=1−e, and all extras through g are negligible.
The original congruence and (1) yield

    N ≡ T' m₀ P ρ         modulo G,
    N C ≡ T' μ k P ρ     modulo G.

The second line multiplies by C and uses Z₄=μ W Z.
All multiples of G here have small denominator. If k=0
the positive left side has height 1−e<2, impossible.
Otherwise P ρ has height exactly two. Dividing by the
nonzero small coefficient and using (1) gives

    P ρ = A (W Z−k) + B C,                                 (2)

where B is nonzero small and A positive small. Indeed
the quotient of P ρ−B C by G has small denominator and
height zero, and P ρ dominates B C.

## The lower path fixes the coefficient ratio

The return R at 2 belongs to P since 1<x<2. Write U=P/R.
The lower equations give

    m₂ R=i₂ W+B₂,      T₂' R=i₂ T₂+B₂ Z.

Hence

    P=c W+d=c' Z+d',
    c=U i₂/m₂,       d=U B₂/m₂,
    c'=U B₂/T₂',     d'=U i₂ T₂/T₂'.

All four coefficients have small denominator and height e:
m₂ is small, and i₂ and B₂ have height ht R−1. Crucially

    c'/d = m₂/T₂'

is a small rational, even though neither coefficient is small.

Set H=c ρ−A Z. This has small denominator. By (2),

    H W = B C−A k−d ρ.

The right side has upper height one. Since W has height
one, H is small, allowing zero. Multiply this equation
by c, substitute c W=P−d and c ρ=H+A Z, and cancel H d.
Using the second affine expression for P gives

    (A d+H c') Z = B c C−A k c−H d'.                       (3)

The right side has height exactly one: the first term has
height e+(1−e)=1 and the other terms have upper height
e<1. The left coefficient is d times the small rational
A+H m₂/T₂'. It is therefore either zero or of height e.
The left side is zero or has height 1+e, contradicting (3).

This excludes the candidate. Returning to original units
gives x≥3/32 and q=1/2−x−w≤13/32. The proof assumes
the preceding limiting arguments and does not settle the
remaining placements or general finiteness.
