# Cancelling a short prefix with the complementary output

Under entropy equality the draft gives, in original units,

    0<w and x<1/8  imply  x≥3/32 and w<5/224.

Thus the whole open interval between the sixteenth and three
thirty-seconds is excluded for positive short input. The proof
does not address w=0 or establish finiteness.

## Notation and budgets

Use units of 1/16. Assume 0<w and x<2. By Opposite82 and
Sign87, 1<x<2, w<1/2 and 2w<x. Put e=x−1. Use the short
quarter drop f and long drop g of Quarter77, with reverse
prefix masses j and p. Write

    s=j−1,    D=4−b−j,    δ=g−2.

Then s≥0, p≥w, p+j≤2, b≥p+g, D≥f−4≥0. Since b≥f−x,

    2(f−4)≤e−s,    s≤e<1.

Let t precede the first common extra U of size u≥2. Write
r=2−x−w−t≥0. By Endpoint78, u≤2j<4. With the next
large extra V of size ≥4 as in Consecutive83, write

    ht U=2+a',    ht V=4+b',    r=a'+b'+h+k.

Here h,k are the intervening and following masses. Use
simultaneous cuts below 2,4,8. The departure G at 4 belongs
to g, the return Y₄ to U, by the cut argument of Opposite82
using p+j>1 and x+w>1. Write

    ht G=2+d₄,    ht Y₄=2+a,    d₄≤δ,    a≤a'≤min(2s,r).

At 8 the departure belongs to f and the return to V as in
Sign87. Indeed the remaining jumps on each side are below
4 and all jumps below 8 exhaust their respective cuts at 8.
Write the two heights as 4+d₈ and 4+b₁. Thus d₈≤f−4,
b₁≤b'. This reasoning allows r up to 1, since the extras
outside U,V have total at most 2. The nonvanishing test in
Seventh84 still has 2+a'−d₈>1 and 4+b₁+d₈<6<26−r.
Its residue gives

    2+a' ≤ 7d₈+b'+k+7b₁+h,
    2 ≤ 7d₈+8r−8a'.                                      (1)

The last line uses b'+k+h=r−a' and b₁≤r−a'.

## A second use of the departure at four

Let m₀,S₀ be the short reverse prefix multiplier and offset
before f. With a_long the full long multiplier, form the
integer of Neighbourhood78 (λ is integral here)

    N=T' m₀ R_long−T I λ a_long S₀.

By Floor75 the omitted short tail has scaled height x−j−f,
above the error x−8 since j+f≤8−b. Hence N is positive
of height n=b+x−f≤e−s. The initial long segment through g
gives, as in Opposite82,

    N ≡ T' m₀ P ρ    modulo G,

where ρ has small denominator and upper height b−p−g.
Congruences allow multiples of the modulus with small
denominator.

Let Z be the complementary output at the cut below 4,
excluding G. With local symbols m,i,B,T₀,T₁, Layers64 gives

    m Y₄=i G+B,    T₁ Y₄=i T₀+B Z.

Here m,i,B have heights d₄,a,d₄+a respectively. All the
substantial constituents of m₀ cross this cut because their
targets are filled and j<2. None is G. Thus Z/m₀ has
small denominator. Elimination gives

    m B Z=T₁ i G+T₁ B−m i T₀.

Multiply the congruence by m B Z/m₀ to obtain

    N m B (Z/m₀) ≡ T' P ρ (T₁ B−m i T₀)   modulo G.          (2)

The left side has height n+2−j+d₄+a, strictly below 2+d₄
because n+a≤e+s<j. The right side has upper height
x+b−p−g+d₄+a.

Equality of the two rationals in (2) is impossible. Indeed
gcd(P,m Z) is small. Every odd prime of P labels a target
inside the core, so cannot occur on a payment leaving the
core or the attached path except as an internal factor.
Such factors divide the small defect T₁ by Layers64.
Equivalently the physical payments in P enter the core from
below the attached path up to negligible factors, and T₁
is the difference of m Z and the residual input product.
Consequently exact equality, after clearing the small
denominators on the right and multiplying by m₀, would
require x≤n+d₄+a. Yet

    n+d₄+a ≤ e−s+(1−s−p)+2s = x−p < x,

using d₄≤g−2≤b−p−2≤1−s−p. Hence the right side must
reach the modulus height. This proves

    p+D+δ+s ≤ e+a.                                        (3)

## Forcing a small common remainder

Since e+r+t=1−w and a≤r, (3) gives p+t≤1−w<1.
At the cut below 2 the departure W therefore belongs to
the short prefix. It belongs to one of the two prefixes
since p+j>1, and its height z≥1 exceeds p. Now the
truncation in Consecutive83 applies since p+t<z. In detail,
stop the short sum before the multiplier containing W,
at preceding mass l≤j−z. Stop the long sum before g and
the common sum before U. The nonzero parity difference
has denominator height at most l+p+t. The short error
has upper height −l−z, the common error at most
max(−t−u,d−q), and the original error at most x+w−8.
These are strictly below the separation threshold because
l+p≤1, t<1, d≤x<2 and q≥6. The long error therefore
requires g≤x+w+l+t, giving

    r+δ ≤ j−z ≤ s.                                        (4)

## The smaller cut excludes x below 3/2

Suppose e<1/2. Then r≤s≤e<1/2. At the cut below 1/2
count the groups I, P/R, i₂ of Sign87, and also the common
prefix of mass t. These are disjoint inputs to rows of
limiting height at least one. The first three groups each
have mass below 1/2 and together have mass w+e. Including
the fourth group gives 1−r>1/2. Therefore that prefix
must contain a physical payment ≥1/2, by the same cut and
vanishing estimates as in Sign87. In particular

    t≥1/2,    r≤1/2−e−w.

By (1), d₈≤(e−s)/2 and (4),

    2 ≤ 7e/2+9r/2 ≤ 9/4−e−9w/2.

But (3) gives d₈≤D≤e+a−r−w. Hence (1) also gives

    2 ≤ 7e−7w+r ≤ 1/2+6e−8w.

These require e≤1/4−9w/2 and e≥1/4+4w/3, impossible.

## The remaining upper bound

For all placements here, (1), (3) and (4) yield

    2 ≤ 7e−7w+r ≤ 7−14w−6r−7t.

Thus w≤5/14. Equality forces r=t=0, d₈=2/7 and by (3)
s=δ=0. In particular d₄=a=a'=b₁=b'=h=k=0.
These are exactly the local hypotheses of the equality
calculation in Seventh84. The ratio N₈/(N₄ Y₄) there is
small by the cancellation of the inputs of mass x+w+t=2
and Y₄. The same degree-six contradiction applies, since
it uses only these zero masses and d₈=2/7. This excludes
equality and proves the stated bounds after rescaling.
