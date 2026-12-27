# The affine comparison with variable cut sizes

For 0<w and x<1/8 the draft now also gives

    5x−2w ≥ 7/16.

In particular x=3/32 would require w≤1/64.

Work in units of 1/16 with the notation of Complement88.
Write v=z−1≥0, so r+δ+v≤s. We prove

    s ≤ n+d₄+2a,                                          (1)

where n=b+x−f=e−s−D−(f−4)≥0. This generalises the
obstruction in Affine90.

## Two equations without inverting large denominators

At cuts below 2 and 4 denote the complementary outputs by
Z and Z₄ respectively. Put C=Z₄/m₀, of height 1−s−d₄
with small denominator. We have

    m₄ Z₄ = μ W Z

for a positive small rational μ. Indeed the short prefix
of mass j<2 crosses the upper cut outside G. Since Z₄
has height at most 2, no other constituent can have size ≥2.
Also d₄≤δ≤1−s−p<1. Hence all substantial payments of
Z₄ and the path side multipliers m₄ fill targets strictly
below 2. Their sources are in the core at the lower cut,
including the band by the simultaneous choices in Layers64.
They exhaust the lower output since their total height is
two. We use the same vanishing estimates as in Opposite82.

Let K=T₄' B₄−m₄ i₄ T₄, of upper height d₄+a. By
Complement88 (2) and the upper path identity,

    T' K P ρ = N m₄ B₄ C + L G,
    T₄' i₄ G = μ B₄ W Z − K.

L has small denominator and upper height
E=e+a−p−D−δ−s≥0 by the bounds there. Multiply the
first equation by T₄' i₄. We get

    F P ρ = Ψ C + A W Z − L K,                             (2)

where F=T₄' i₄ T' K, Ψ=T₄' i₄ N m₄ B₄, A=L μ B₄.
These have small denominators and respective upper heights
d₄+2a, n+2d₄+2a and E+d₄+a, exact for Ψ.

Let U=P/R for the lower return R. The lower path gives

    m₂ P=c W+d,     P=c' Z+d',
    c=U i₂,         d=U B₂,
    c'=d/T₂',       d'=c T₂/T₂'.

Here c,d,c',d' have heights e,e+v,e+v,e respectively.
In particular the height of c is e, since ht i₂=ht R−1.
All denominators are small.

## Elimination

Put H=c F ρ−m₂ A Z. Then

    H W = m₂ Ψ C−m₂ L K−d F ρ,
    (A d+H c') Z = c Ψ C−c L K−H d'.                      (3)

The second equality follows on multiplying the first by c,
using c W=m₂ P−d and cancelling m₂ exactly. In particular
there is no denominator cost from m₂.

Since ht W=1+v and ht ρ≤1−s−D−p−δ, the first equation
gives H upper height

    max(n−s, E−a−1, E−a) + d₄+2a
    = max(n−s, e−p−D−δ−s) + d₄+2a.

On the right of (3) the first term has exact height

    e+n+1−s+d₄+2a.

The second and third terms have upper heights at most

    e+max(n−s, e−p−D−δ−s)+d₄+2a,

strictly smaller since e<1 and n≥0. Thus the left side
is nonzero. Its coefficient is d(A+H/T₂'), with the
bracket of small denominator, so its height is at least
e+v. As Z has height 1−v this gives

    1+e ≤ e+n+1−s+d₄+2a.

This proves (1).

## Consequences

Using d₈≤f−4≤D and (1),

    2d₈ ≤ e−2s+d₄+2a ≤ e−2r−δ−2v+2a.

By Complement88 (1) and a≤a',

    2 ≤ 7e/2+r−7δ/2−7v−a ≤ 5e/2+1−w.

Since x=1+e this is 5x−2w≥7 in the present units.
Rescaling proves the claims. Other placements remain open.
