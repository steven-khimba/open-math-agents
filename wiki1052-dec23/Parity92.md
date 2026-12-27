# A parity obstruction on the long multipliers before g

In original units the entropy equality draft now gives

    x ≥ 1/10,       q ≤ 2/5.

When 0<w and x<1/8, either 5x≥1/2+4w or x≥5/46.
In particular w≤3/184 throughout that range.

## The concentrated case

Use units of 1/16 and the notation of Divisor91, including
e=x−1 and v=z−1. Assume x<2 and either w>0 or e<2/3.
These are exactly the ranges needed from that proof. The
nonzero J case there gives e≥3/5+4w/5. We prove that J=0
requires e≥7/10.

In this case r=a=a', d₄=δ, s=r+δ+v. Write u=f−4 here,
so D≥u≥d₈ and 7u≥2+r by the seventh-power residue.
From Variable90 and Divisor91,

    n=e−s−D−u≥0,      ht L≤E=e+r−p−D−δ−s,
    m₀/W=γ B₄,         Z/C=m₄ γ B₄/μ,       μ=T₄'/T₂,

where γ,μ are positive small rationals. Substituting these
relations in (3) of Divisor91 gives the exact equality

    B₂ L m₄ γ T₄ = (T₄')² i₂ N.                             (1)

Thus L is nonzero. We have ht B₂≤n. Indeed B₂ has negligible
gcd with i₂ since m₂ R=i₂ W+B₂, the return R and i₂
have disjoint target bases, and gcd(m₂,i₂) divides the small
path defect T₂'. Equation (1) now gives the bound since
L has small denominator. If ht R=y, this says y−1+v≤n.

## A modulus outside the marked row

Let V be the product of the long multipliers strictly before
the g row in forward order. Its height is

    b−p−g=1−s−D−p−δ.

In particular it is below one since s+D≥u>0. Its substantial
payments fill targets below the cut at 2. Hence V divides Z
up to small factors, since W is short. At 4 these same
payments are disjoint from G and the short prefix m₀, so
V also divides C=Z₄/m₀ up to small factors. This uses
labelled products, with the negligible parts treated as
in Variable90.

Congruences below allow multiples of V with small denominator.
By the original segment composition in Opposite82,

    N ≡ T' m₀ P ρ    modulo V.

Indeed the initial multiplier product through g contains
V, so the reduction used for G in Complement88 works here
as well. The two upper equations of Variable90 give

    T' K P ρ ≡ L G,       T₄' i₄ G ≡ −K    modulo V,
    K=T₄' B₄−m₄ i₄ T₄.

It follows without cancelling K that

    K (T₄' i₄ N+m₀ L) ≡ 0    modulo V.                       (2)

The lower path gives

    T₂' i₂ W ≡ m₂ i₂ T₂−T₂' B₂    modulo V,

using T₂' R=i₂ T₂+B₂ Z. Multiply (2) by T₂' i₂ T₄'.
Substitute (1) and m₀=γ W B₄. After removing only the
nonzero small factor γ we obtain

    K L [T₂' i₄ B₂ m₄ T₄
         + T₄' B₄ (m₂ i₂ T₂−T₂' B₂)] ≡ 0    modulo V.        (3)

Both K and the bracket are odd. Indeed both exterior paths
are nonempty with odd row extras and even multipliers, so
their offsets B₂,B₄ are odd and their products m₂,m₄ even.
All four defects are odd. Thus the rational on the left
is nonzero, even if the two summands in brackets have the
same limiting height.

## Size comparison

Both K and B₄ have upper height r+δ. The bracket in (3)
has upper height r+δ+n, since m₂ i₂ has height ht B₂≤n.
A nonzero multiple of V up to small denominators therefore
requires

    1−s−D−p−δ ≤ E+2(r+δ)+n,
    1 ≤ e+3r+2δ+n ≤ 2e+2r+δ−2u.

The last step uses n=e−r−δ−v−D−u. Also r+δ≤e−2u.
Consequently

    1 ≤ 3e+r−4u ≤ 3e−8/7+3r/7.

Since r≤e−2u and 7u≥2+r we have 9r≤7e−4. Substitution
gives 1≤10e/3−4/3, hence e≥7/10.

This excludes the concentrated case for w=0 and e<2/3.
For w>0 the next step strengthens the bound further.

## Removing the two common factors

In fact the concentrated case forces e≥17/23. First,
gcd(V,K) is small. By the upper equation modulo V it
suffices to check G and i₄. The long multipliers in V
and the separate long payment G have negligible overlap
by the same downward filling argument as Top64: two
substantial payments from distinct rows cannot fill one
target. Also i₄ has negligible gcd with Z₄ by the path
defect T₄'=m₄ Z₄−i₄ N₄, and V divides Z₄ up to small
factors.

Next, the numerator of L has small gcd with V. Indeed
gcd(V,i₂) is small since V divides Z up to small factors
and m₂ Z−i₂ N₂=T₂'. The integer N is congruent modulo V
to T' m₀ R_long by its definition. Its gcd with V is
small by the two gcd estimates of Top64, since V divides
the full long multiplier. Now use (1), with γ a nonzero
small rational and L of small denominator. Thus (3) forces
the bracket itself to be divisible by V up to small factors.
In particular

    1−s−D−p−δ ≤ r+δ+n,
    1 ≤ e+r+2δ+p−u.

The second line retains both occurrences of δ on the
right after substitution of n=e−s−D−u. By (1) the
height of L equals n−v−δ, since ht B₂=ht i₂+v.
Comparing with E gives p≤r+v+u. Also L is nonzero with
small denominator, so n≥v+δ. Thus r+2δ+2v≤e−2u.
Combining these estimates gives

    1 ≤ e+2r+2δ+v ≤ 2e+r−2u ≤ 2e+5r/7−4/7.

Since 9r≤7e−4 this implies 1≤(23e−8)/9, proving
e≥17/23. In particular w≤6/23 since e+w≤1. For
nonzero J the inequalities e≥3/5+4w/5 and e+w≤1 give
w≤2/9 instead. This proves the claims after dividing by
16. The limiting argument awaits review and the remaining
placements and general finiteness are open.
