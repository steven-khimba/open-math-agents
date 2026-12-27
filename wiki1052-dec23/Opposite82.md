# Two positive residues exclude the sixteenth endpoint

Under the entropy equality assumptions the draft now gives

    1/16 < x < 1/2,       and if x<1/8 then 2w≤x.

The new step is the second inequality. It avoids any polynomial
approximation to the merge powers. Use units of 1/16 throughout
the proof, so that 1≤x<2 and the total budget is 8. Suppose
2w>x. Then x+w≤2, w<1 and w>1/2 by TwoSided76.

## Two exterior paths

Use simultaneous cuts below 2 and 4 as in Layers64. Congruences
modulo I allow a rational multiple of I with small denominator.
All path letters bearing a cut index below are local.

By Quarter77 the quarter output f≥4 is short. Let j be its
preceding reverse mass, and take the first reverse long jump
g≥2 with preceding mass p. Put b=ht a. We have

    j≥1+x/2−w,  p≥w,  p+j≤2,  b+j≤4.

Here the first inequality uses h=2w in Quarter77, and the second
is the long parity bound. Thus p+j>1. Let u be the first common
extra jump of size ≥2. By (1) of Endpoint78 it is strictly below
4. The proof of that inequality precedes the specialisation to
the sixteenth. These applications use 0<w<x<2.

At the cut below 2 the input P has an individual physical payment
R of height y≥1, since x+w>1 and the individual I payments are
<1. The exterior return is R. Indeed two distinct returns or
candidate payments ≥1 would leave no room for I, of positive
mass w, crossing the cut. The exterior departure W has height
z≥1. Both preceding reverse groups cross the cut up to negligible
factors. Since p+j>1, W belongs to one of them.

At the cut below 4 the long jump g contains a physical payment
G of height v≥2, since otherwise g and the preceding groups
would exceed the output allowance below 2. Here g<4 by
b+j≤4. The common jump u likewise contains a payment of
height ≥2 since P and I already cross below 2. These payments
are the departure and return: the groups of masses p,j and
the inputs P,I crossing below 4 preclude disjoint alternatives.
In these statements the substantial constituents fill their
smaller endpoints, and the vanishing constituents have negligible
total by Distance66. In particular I divides the complementary
input at each of the two cuts up to small factors. The selected
return at neither cut belongs to I.

For either cut i=2,4 write the path equation and defect relation
from Layers64 as

    mᵢ Rᵢ=iᵢ Wᵢ+Bᵢ,        Tᵢ' Wᵢ=mᵢ Tᵢ+Bᵢ Nᵢ,

where Nᵢ is the complementary input, R₂=R, W₂=W, W₄=G.
Tᵢ,Tᵢ' are positive small integers. The height of m₄ is
v−2. At the lower cut m₂,i₂,B₂ have heights z−1,y−1,z+y−2.
Consequently

    G ≡ m₄ T₄/T₄',     m₂ P ≡ (P/R)(i₂ m₂ T₂/T₂'+B₂)        (1)

modulo I. The right sides are positive with heights v−2
and z+x−2. There is no inversion of a large factor here.

## The long offset supplies the opposite sign

Split immediately after the row at g in forward order. Write
a=A H with A the multiplier product through that row and H
the product after it. Thus ht H=p and G divides A. Write the
offset by composition as

    R_long=A R₀+ρ P,

where R₀ is the terminal interval offset and ρ is the initial
interval offset divided by its extras. Its denominator is small
since g is on the descent, and its upper height is b−p−g
because the last multiplier does not enter its offset.

By Distance66 and Floor75, J is an integer and

    a J+T' R_long = I A_int

with A_int an integer. Put D₀=H J+T' R₀. It is positive
of upper height p−w. Indeed J+T' R_long/a is positive of
height x+k−8≤−w, with k=ht K≤q. Its height is at least
−p by the parity bound p≥8−x−k. The omitted tail has
height x−p−g<−p. Hence D₀ has the claimed sign and size.
It follows that

    A D₀+T' ρ P ≡ 0    modulo I.

Multiply by m₂ and apply (1). The positive rational

    (A/G) D₀ m₂ m₄ T₄/T₄'
        + T' ρ (P/R)(i₂ m₂ T₂/T₂'+B₂)                        (2)

is divisible by I up to small denominators. Its two terms
have respective upper heights

    b+z−3−w,        b−p−g+z+x−2.                            (3)

## Both terms are too small

If W is short then z≤j. The bounds in (3) are at most
1−w and x−p≤x−w. Both are strictly below w.

If W is long, directly using
z≤p≤2−j, the bounds in (3) are at most

    3−2j−w ≤ 1−x+w,       x−j ≤ x/2+w−1.

Both are strictly below w when x>1. When x=1 the long
parity bound does force z=1: a multiplier exceeding one
would have preceding mass ≥w and give p>1+w, whereas
p≤1/2+w. Then the first bound is at most 2−j−w≤1/2<w.

In every case (2) is strictly smaller than I even after
clearing small denominators. This contradiction proves 2w≤x.

Finally if x=1 in these units and w>0, Neighbourhood78
requires max(1,2w)≥1+w/60, which is impossible. Zero79
excludes w=0 there. TwoSided76 and Incoming74 now give the
claimed strict range in the original units. The argument
still allows mixed inputs and does not prove finiteness.

## If 2w=x in the lower range

Continue in the same units with 1<x<2, 2w=x. Necessarily
w≤2/3 by x+w≤2. The preceding derivation through (3) still
works, now using j≥1 from Quarter77. Indeed p+j>1, w>1/2
and u<4 from Endpoint78 still hold. The long W case gives
the same strict contradiction. For a short W the first term
is still strictly too small. For the second to reach height
w we need equality throughout

    b−p−g+z+x−2 ≤ b+j−4+x−p ≤ x−p ≤ w.

Hence z=j, b+j=4, g=2, p=w. The budget forces f=4,
d=0 and no other positive short drops. There can be no
other long drops outside p and g except possibly those in
forward order before g. Their total is 2−j−w.

More precisely if j=2−w, the prefix through g has no
other substantial multipliers and the complementary product
Z at the lower cut consists of the long reverse prefix up to
small factors. In general (2) divided by I is positive small,
since the second term has height w and all denominators
outside I are small. No exclusion of equality is asserted.
