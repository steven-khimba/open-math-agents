# The quarter cannot be long even with zero short input

Under entropy equality assume w=0 and x<1/8. Then the
quarter output is short. This extends Quarter77 to the
missing case. It does not exclude short quarters.

Use units of 1/16, so 1<x<2 by Zero79 and Opposite82.
I is small and λ is integral of height x. Suppose f≥4
is long, with preceding reverse mass p. Let c be the
short multiplier mass. By Floor75, c≥f−x>2, so p≤x.
There is a first reverse short jump g≥2, with preceding
mass j. We have p+j≤2 and g≤p+x by (2) of Floor75:
f>j+x and equality of the scaled prefixes is impossible
by the merge valuation. In particular p≥2−x>0 and j<2.

## The only failure of strict separation

Stop the common series immediately before the first extra
of size u≥2. Write F/Q₀ for this prefix, with ht Q₀=t≤2−x.
The drop comparison of Quarter77 has denominator bound
p+j+t. Its long error is strictly smaller than the separation
threshold since j<2. The short error is also strictly smaller
unless g=p+t=2. The other errors except the common tail are
negligible since d≤x and q=8−x. Thus either

* p=x, t=2−x and g=2, or
* p+j=u=2 and the total output forces f=4, g=2, d=0.

If p<x, only the second alternative applies. The rest of
Quarter77 through the contradiction for a long quarter
applies unchanged with X₀=x. Indeed 0<p<x gives j=2−p>2−x,
both prefix masses are below 2 and the cut below 4 gives
the same affine relation for U. With r₀=2−x−t the positive
long correction has height −p−r₀ strictly between −2 and
−r₀. The short correction is positive with upper height
t−j<−r₀. Thus the next common jump would be strictly
between r₀ and 2, excluded by the input cut.

Consequently p=x. Since c≥f−x and p+f+c≤8, we have

    f=4,    c=4−x,    d=0,    g=2.

Write v=2−x, so 0<v<1 and 0≤j≤v. Either t=v or
j=v and u=2.

## The path at four

Let a₀,R₀ denote the long reverse prefix before f.
The short product m outside the g row has height v.
These remaining multipliers and a₀ exhaust the output
at the cut below 2. Hence g consists of one payment G
of height 2 up to small factors. At the cut below 4
this must be the departure, since a₀ and the remaining
short multipliers cross and together with G exhaust that
cut. Write C=m/G, of height v, and Z for the complementary
output there. Then Z/a₀ is proportional to C by a positive
small rational, by the same labelled crossing argument.

The return at 4 has height 2. If t=v, P and the common
prefix already consume two units of the input, individually
below 2. If u=2 it contains a payment of size 2 by the
input cut below 2 since P has positive mass. This must
be the return since P also crosses the cut below 4.
Thus the local path parameters m₄,i₄,B₄,T₄,T₄' are
positive small. As in Complement88,

    m₄ B₄ Z = T₄' i₄ G + T₄' B₄ − m₄ i₄ T₄.              (1)

## Cancelling the long prefix

As in the long quarter calculation of Zero79,

    N=T I λ a₀ S−T' m R₀

is positive small. Indeed the long omitted tail has height
x−p−f=−4 and dominates the error x−8. Clearing adds p+c=4.
Write σ for the part of S from the terms through g in
forward order. It is positive of height v−j, since all
short extras are small and the term at g contains the
preceding multipliers. Thus N≡T I λ a₀ σ modulo G.
Multiplying by m₄ B₄ Z/a₀ and applying (1) gives

    α C ≡ β λ σ    modulo G,                                (2)

with α positive small and β small, allowing small
denominators throughout. If j>0 the two sides have upper
heights v and 2−j, both below 2. Exact equality is
impossible since β would have to be nonzero and
2−j≥x>v. This proves j=0, and hence t=v. Also β≠0
since otherwise (2) contradicts v<2. Consequently

    λ σ = A G + B C                                         (3)

with A,B small rationals and A positive. Indeed the
quotient by G has small denominator and the left side
has height 2, strictly above v.

## Using the first correction of the common series

Write S/m=ε+σ/m. The terms after g give ε positive small
because j=0 and I is small. Put

    E*=J+T I λ ε.

This is small: it has small denominator and upper height
zero by Floor75, since E=J+T' R/a has upper height zero
and λ σ/m has height −v. Use the common prefix F/Q₀
from above. Its positive tail has upper height −v−2.
By Quarter77 (1) and Floor75 (1),

    T' F/Q₀ = (ε+σ/m)(E*+T I λ σ/m) + O_{v+2},

where O_z means upper height −z. In particular

    κ=T' F−Q₀ ε E*

is small, since the nonconstant terms have upper height
−v before multiplication by Q₀ and the denominator is
small. Multiply by m and keep the term containing λ σ:

    κ m − Q₀ ε T I λ σ = Q₀ E* σ + Q₀ T I λ σ²/m + error,

where the final error has upper height v (multiplication
by Q₀ m adds 2+2v). The full right side has upper height
2v. Substituting m=G C and (3) gives

    G (κ C−Q₀ ε T I A)  of upper height 2v<2.

The bracket has small denominator, so it vanishes. This
forces C and Q₀ to be proportional by a nonzero small
rational despite both having height v>0. But C divides
the total outgoing product at the cut below 4 and Q₀
divides the incoming product there up to small factors.
Their gcd is small since the difference of those total
products is positive small by Layers64. This contradiction
excludes the last long placement.
