# A divisor in the affine comparison

Under entropy equality the draft gives, in original units,

    x > 11/112,      q < 45/112.

There is also a dichotomy below x=1/8 for positive w.
Either 5x≥1/2+4w or the common remainder is concentrated
on the first marked row as specified below.

## Range and notation

Use units of 1/16. By Affine90 we may take 3/2≤x<2.
Write e=x−1 and use the notation of Variable90. For w=0
we need only e<2/3, since larger e already gives the
claimed lower bound. We explain the extension to this range.

For w>0 use Complement88 and Variable90 directly. For w=0
use Long89 and Short89 through the sentence proving that W
belongs to the short prefix. None of those steps needs
e<1/2 except for bounds that hold here as follows. In the
quadratic comparison 2j+t≤x+2<4 and d−q≤2x−8<−4.
The complementary equality argument still forces r=a=a'
and d₈=0 if there is exact equality. In the missed-prefix
case d₈+d₄≤3e/2<1 still forces W into the remaining list,
and the signed affine contradiction only needs e<1.
Thus p+t<1 and W is short, so (4) of Complement88 and
the variable-size proof apply. We do not use the subsequent
smaller-cut estimate of Short89.

In particular, writing v=z−1 and n=e−s−D−(f−4), we have

    r+δ+v≤s,    s≤n+d₄+2a,    d₄≤δ,    d₈≤f−4≤D,
    r+t+e+w=1,    0≤a≤a'≤r.

Retain the full a' coefficient in the first inequality of
Complement88 (1). Since b'+k+h=r−a' and b₁≤r−a',

    2 ≤ 7d₈+8r−9a' ≤ 7e/2+r−7δ/2−7v−2a.                  (1)

Here 2d₈≤e−2s+d₄+2a≤e−2r−δ−2v+2a.

## The defects at adjacent cuts

Let N₄ be the complementary input at 4 and X₂ the entire
input at 2. In addition to m₄ Z₄=μ W Z from Variable90,

    i₄ N₄=ν X₂

with ν positive small. Indeed N₄ has height 2−a and
contains the retained crossing payments of P up to small
factors. All its constituents are below 2. The extras i₄
have total a≤r<1 and enter the path at heights at least 2
in the limit. These disjoint inputs cross the cut below 2
up to negligible factors by endpoint filling and simultaneous
cuts as in Layers64. Together they exhaust that cut. Thus

    T₄'=μ W Z−ν X₂=(μ−ν) X₂+μ T₂.

Since X₂ has height two and both defects are small, μ=ν
exactly by separation, and T₄'=μ T₂.

## The new divisor

Keep K,L,H,A,Ψ,C from Variable90. Cancel U=P/R in (3)
of that note, using c=U i₂ and d=U B₂. This gives

    B₂ (A+H/T₂') Z = i₂ (Ψ C−J),
    J=L K+H T₂/T₂'.                                       (2)

The ratio Z/C=m₄(m₀/W)/μ has small denominator. Also
gcd(i₂,Z) is small since m₂ Z−i₂ N₂=T₂' with N₂ the
complementary input at 2. Therefore J/C has small
denominator. Explicitly, i₂ J/C has small denominator by
(2), while C has small denominator and its numerator divides
Z up to small factors. The numerator of C is thus coprime
to i₂ up to small factors, which justifies cancellation.

### Nonzero J

If J is nonzero, its height is at least 1−s−d₄. By the
upper bounds for L,K,H in Variable90 its height is at most

    max(n−s,e−p−D−δ−s)+d₄+2a ≤ e−D−s+2δ+2a−d₄.

Thus 1≤e−D+2δ+2a. Substituting this lower bound for
2a in (1), and separately using d₈≤D and r≤1−e−w,
gives

    2 ≤ 7e/2−w−D−3δ/2,
    2 ≤ 7/2−7e/2−8w+5D/2+9δ.

Adding gives 1/2+9w≤3D/2+15δ/2≤5(D+3δ/2).
Consequently e≥3/5+4w/5, which proves the first side
of the dichotomy after rescaling.

### Zero J

If J=0, then

    A+H/T₂'=L(μ B₄−K/T₂)=L m₄ i₄ T₄/T₂.

Use Ψ=T₄' i₄ N m₄ B₄ in (2) and cancel the displayed
common factors exactly. We obtain

    B₂ L (Z/C) = (T₂ T₄'/T₄) i₂ N B₄.                     (3)

Here m₀/W divides Z/C up to small factors, so it divides
i₂ N B₄ up to small factors. Its gcd with i₂ is small
since it divides Z up to small factors. Its gcd with N
is also small. Indeed

    N=T' m₀ R_long−T I λ a_long S₀,

and m₀ has negligible overlap with I and the merge power
λ by internality, with a_long by Top64, and with S₀ by
the suffix argument in Floor75. All these statements are
about integer products before cancelling small denominators.
Thus the height of m₀/W cannot exceed that of B₄:

    r+δ ≤ s−v ≤ a+d₄ ≤ r+δ.

In particular r=a=a', d₄=δ, s−v=r+δ, and all of
b',b₁,h,k vanish. Also B₄ is proportional to m₀/W by a
positive small rational. This is the second side of the
dichotomy.

Equation (1) now gives 2≤7e/2−r−7δ/2−7v. Hence e≥4/7.
At equality r=δ=v=0, so s=0 and (1) together with the
bound on 2d₈ forces d₈=2/7. These are precisely the local
hypotheses of the degree-six contradiction of Seventh84,
as detailed at the end of Complement88. That calculation
only uses the two common inputs and their physical returns,
so it also applies for w=0. Thus e>4/7 in all cases.

Rescaling gives x>11/112 and q=1/2−x−w<45/112.
The proof remains conditional on the earlier limiting
arguments and leaves the full finiteness question open.
