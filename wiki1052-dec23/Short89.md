# A single candidate below three thirty-seconds

Under entropy equality the draft gives, in original units,

    x<3/32  implies  w=0 and x=5/64.

In particular x≥5/64. This is a restriction on the entropy
equality problem, not a proof of finiteness.

By Complement88 and Long89 it remains to consider a short
quarter with w=0. Use the notation of Complement88 in units
of 1/16, with 1<x<3/2 and e=x−1. We justify the changes
needed when the lower bound p≥w ceases to be strict.

## The two marked jumps

By Floor75, b≥f−x>2 and j≤x. The quadratic comparison at
the end of Quarter77 still forces j≥1 and u≤2j. Indeed
the comparison has denominator height at most 2j+t and
is nonzero by parity. The short error is strictly smaller
than the separation threshold since f−j−x−t≥2−j>0.
Also 2j+t≤x+2<4, d−q≤2x−8<−5 and x−8<−6.
Thus the common tail must reach that threshold.

The positions at 8 and the seventh-power bound (1) of
Complement88 hold as there. At 4 the marked return is in
U since x>1. The jump g contains a physical payment ≥2
since otherwise it and the short prefix exceed the cut
below 2. That payment must be the departure G since a
second payment ≥2 would leave no room for the short prefix.
These arguments need only j≥1, not p+j>1. As before

    0≤s=j−1≤e,    D=4−b−j≥f−4,    δ=g−2≥d₄,
    2≤7d₈+8r−8a',    a≤a'≤min(2s,r),    e+r+t=1.

## The complementary congruence

The derivation of (2) in Complement88 uses no strict lower
bound on p. For exact equality there we would need

    x≤n+d₄+a≤(e−s)+(1−s−p)+2s=x−p.

Thus p=0, n=e−s, d₄=1−s and a=2s. These identities force
f=4 and b=4−j, hence d₈=0. Also g≤j+x by applying Floor75
to the two prefixes, since f>p+x. Therefore

    1−s=d₄≤g−2≤s+e,      2s=a≤r≤1−e.

This forces r=a=a', contradicting the seventh-power bound.
Consequently (3) of Complement88 still holds:

    p+D+δ+s≤e+a.

In particular p+t≤1. Equality would require D=δ=s=0 and
r=a=0, impossible again by the seventh-power bound since
d₈≤D. So p+t<1.

## If the departure misses both prefixes

The departure W at the cut below 2 has height z≥1. It
cannot be in the long prefix since p<1. If it is outside
the short prefix, p+j≤1, so p=s=0 and z=1. We show this
case impossible by a signed affine reduction.

Remove the two marked payments at 8 and 4 from the
selected output list. The remaining mass is 2−d₈−d₄.
Every remaining constituent is below 2. Indeed the
residues of f and g have masses at most e/2 and e
respectively (use g≤j+x), the short prefix has mass
one, and everything outside f,g and that prefix has
total at most one. These payments therefore cross the
cut below 2. Their total exceeds one since d₈+d₄≤3e/2.
Hence W belongs to this list. It cannot be part of f
or g by the same residual bounds, and is outside the
short prefix by assumption. Consequently it exhausts
all mass outside f,g and that prefix, forcing f=4 and
g=2. The short output outside f and its prefix,
and the common output, together have mass at most e by
b≥4−x. Thus W is long and occurs before g in forward order.
We have b=3, f=4, g=2, u=2. The only substantial long
multipliers are W and G.

Let Z be the complementary output at 2. The short prefix
m₀ is proportional to Z by a positive small rational.
The return R at 2 belongs to P since x>1. By Layers64

    m₂ R=i₂ W+B₂,      T₂' R=i₂ T₂+B₂ Z.

Here m₂ is small since z=1, and i₂,B₂ have height ht R−1.
Consequently

    P=c W+d=c' Z+d'

with positive rational coefficients of height e and small
denominators, by multiplying by P/R. At 4 both path excesses
vanish. The complementary output is proportional to W Z
by a positive small rational. Equation (1) of Long89 thus
gives W Z ≡ k modulo G with k a small rational of either
sign, possibly zero.

The initial long offset ρ through g of Complement88 is
α W+β with α,β positive small rationals. Indeed the terms
through the W row have only small preceding multipliers,
the later terms through g have W up to small factors and
all extras before and through g are negligible. Absorbing
the positive small factor T' m₀/Z into both coefficients,
the original congruence for N becomes

    N ≡ Z P (α W+β)
      ≡ (α k c'+β d) Z + k(α d'+β c)    modulo G.

Here we used P=c W+d in the β term and P=c' Z+d' in
the α term. The expression on the right has upper height
1+e<2 and small denominator, while N is positive of height
e. Hence this is an exact equality. The coefficient of Z
must vanish, since otherwise it has at least height zero
and its product with Z dominates both N and the constant.
But vanishing requires k<0, making the constant strictly
negative. This contradiction proves W belongs to the short
prefix even in the exceptional case.

## Equality in the final estimates

We may now use (4) of Complement88 since p+t<1≤z. Thus
r+δ≤j−z≤s≤e<1/2. The smaller input cut still gives
t≥1/2: the return at 2 belongs to P since x>1, and the
groups P/R, i₂ and the common prefix have total height
e+t=1−r>1/2. The first two groups each have height below
1/2. Therefore r≤1/2−e. The last two estimates there read

    2 ≤ 7e/2+9r/2 ≤ 9/4−e,
    2 ≤ 7e+r ≤ 1/2+6e.

These force e=r=1/4 and t=1/2. Equality requires
s=r, δ=0, z=1, d₈=f−4=0, a'=a=0, and D=p=0
by the complementary inequality. The seventh-power
residue then forces b₁=b'=r and h=k=0. These conditions
leave x=5/64 in original units as the sole candidate here.
