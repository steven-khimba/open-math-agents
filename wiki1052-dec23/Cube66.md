# The short leg cannot take a quarter while the long leg takes less

Under [Distance66](Distance66.md), if w=1/4 then x=1/4.
In particular w>x implies w≤1/8.

Write t=1/4. Suppose w=t>x. Then t/2≤x<t, b=2t,
c=d=0, q=t−x and k=q by (2) of Distance66. Thus A has
height zero. Below, a small rational has numerator and
denominator of log o(H). Positive small rationals can be
inverted, and boundedly many field operations preserve smallness.
A congruence modulo V for rationals means the difference is V
times a rational with small denominator. In particular a difference
of size at most 2^((t−δ)H) for fixed δ>0 must be zero if ht V=t.
There is no assumption of invertibility of small integers modulo V.

## The short path gives a cubic

By Distance66 there is just one extra factor U of height t on
the short leg. The product of all other extras is small, as is m.
The selected payment B into the row with U has height 2t by
composition up to that row. B and U are powers of the same
prime, so B/U² is small. This row cannot be the first, since
the initial descending payment from Z fills its target and the
first extra is negligible. Compose up to B and then from B
through the marked row to obtain

    m₀ B=I₀ z+S₀,      m₁ r=U I₁ B+S₁,

where m=m₀m₁, I=I₀ U I₁, and mᵢ,Iᵢ,Sᵢ are positive small
integers. In particular S₁ is small because the initial U of
this suffix never enters its additive sum. Thus, for positive
small rationals ζ, σ=S₀/I₀ and ε=m₀S₁,

    z=ζ I²−σ,     S=σ I+ε,      m r=ζ I³+ε.

Put V=P Q of height t. The defects give

    V(σ I+ε)=T' ζ I²−T' σ−m T.

Divide the right side by σ I+ε as polynomials in I. The quotient
is γ(I−h), with γ=T' ζ/σ and h=ε/σ positive small. The remainder
is small, so V−γ(I−h) has small denominator and exponentially
small absolute value. It vanishes. Consequently

    r=f(V),    f(v)=(ζ(h+v/γ)³+ε)/m,

with small positive coefficients f₀,...,f₃.

## Two powers of the merge prime

Set F=D/r and E=r/F. These are integers since they are powers
of the merge prime of heights t+x and 2t−x respectively.
The definitions of A,j in Distance66 give

    T T' F=A l C m+V j.

Hence F ≡ β=A l C m/(T T') modulo V, with β positive small.
As FE=f(V), also E ≡ η=f₀/β modulo V. Now G=F/E has small
denominator since it is a prime power ratio of limiting log
2x−t≥0. Multiplying the last congruence by G gives

    β ≡ η G  modulo V.

Since 2x−t<t, this forces G=β/η exactly. Thus x=t/2.

At equality write E=η+V e. Then e has small denominator and
height t/2. Substitute in G E²=f(V), cancel G η²=f₀ and divide
by V. This gives

    2 G η e − f₁ = V (f₂+f₃ V−G e²).

The same separation forces 2 G η e=f₁, impossible since e has
positive height. This excludes the endpoint too.

The proof leaves x=w=1/4, where F/E has height t and the
common multiplier can have positive height. It is a restriction
on entropy equality, with no assertion of finiteness.

## Restrictions when both legs take a quarter

Now suppose x=w=t. Then q=0 and (2) forces c=0, k=d,
and A small. In fact b+k≥2t, k≤d and b+c+d=2t.
Write M=l C. Set E=r²/D as before, now of height t, and
λ=F/E². The latter is a small positive rational by the common
prime property. Thus

    r=λ E³,    D=λ² E⁵.

At least one of I,P contains a single row extra of height t,
since otherwise all the inputs would be below t and have total
at most t. If I does, the preceding cubic argument gives

    λ E³=f(V).

If P does, we instead have

    λ² E⁵=g(V)=α V⁵+δ

for positive small α,δ. Indeed, the marked row is on the
ascent from the long band and the payment B into it has height
1=4t. To see the location, the descent to the band and the
band itself have negligible extra inputs by Top64 and Layers64.
The ascent has negligible total multipliers. With U the marked
extra, B/U⁴ is small by the same prime property. Composing
from that row to the end gives D as a small positive multiple
of U⁵ plus a positive small constant, since all subsequent
extras are small. Finally V/U is small since Q is small.

Both alternatives cannot hold at once. Otherwise λ f(V)⁵=g(V)³.
The polynomial difference has positive linear coefficient from
f and none from g. A nonzero polynomial of bounded degree with
small rational coefficients cannot vanish at an argument of
positive height, by the elementary root bound after clearing
denominators.

In either alternative we also have b,d>0. Indeed if d=0,
the relation T T' F=A M m+V j gives F congruent to a positive
small rational modulo V. If b=0 use a T F=A+V R instead.
Thus E² is congruent to a positive small rational. Either odd
power equation then gives E congruent to a positive small
rational θ, by writing E to the odd power as E times powers of
E². So E=θ+ν V with ν small, since it has small denominator
and absolute value at most 2^o(H). The odd power equation must
now be a polynomial identity by the same root bound. This is
impossible since each of the two polynomials f,g has only simple
roots (a nonconstant affine power plus a nonzero constant)
whereas the corresponding power of θ+ν V has a repeated root.

Hence the remaining quarter endpoint requires positive output
on both the common segment and the long leg, and exactly one
of the two legs has its entire extra mass at a single row.

There is a quantitative version. Let n=3 if I has the single
jump and n=5 if P does. Since Eⁿ is congruent to a positive
small rational, so is Fⁿ. Raising the two congruences for F
above to the nth power shows that both aⁿ and Mⁿ are congruent
to positive small rationals. Since both have positive height,
separation gives

    min(b,d) ≥ t/n.

This is 1/12 in the cubic case and 1/20 in the fifth-power case.
