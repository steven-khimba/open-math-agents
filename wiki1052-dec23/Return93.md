# The return equation excludes the entire range below one eighth

Under the entropy equality assumptions of Top64 the draft gives

    1/8 ≤ x < 1/2,       q ≤ 3/8.

The key is to reduce the complementary congruence at the
**same cut** by the incoming product P. This proof bypasses
the later affine elimination and the two cases for its remainder.

## Inputs to the argument

Suppose x<1/8. Work in units of 1/16, so 1<x<2 by
Opposite82 and Zero79. Write e=x−1. Use Complement88
through (4) for w>0. We need the following data:

* The quarter f≥4 is short. Its preceding reverse prefix
  has multiplier m₀ of height j=1+s. The first long reverse
  jump g=2+δ has preceding mass p. Write b for the full long
  multiplier height and D=4−b−j≥f−4.
* At the cut just below 4 the exterior path departs with
  G in the g row and returns at the first common extra of
  size ≥2. The two payment heights are 2+d₄ and 2+a.
  Here 0≤d₄≤δ and 0≤a≤r, where r is the remaining
  mass of Consecutive83. We have r+δ≤s by (4).
* At the cut below 8 the departure excess satisfies
  0≤d₈≤f−4. The seventh-power residue requires
  2≤7d₈+8r, dropping the nonpositive term in Complement88 (1).

For w=0 use Long89 and Short89 through the proof that W
belongs to the short prefix. To check the extension of
Short89 to all 1<x<2, the quadratic comparison still has
2j+t≤x+2<4 and d−q≤2x−8<−4. In the complementary
equality test the same chain forces r=a=a' and d₈=0.
For the missed-prefix case p=s=0, we already have
p+D+δ+s≤e+a and a≤2s=0. Thus d₈+d₄≤D+δ≤e<1,
replacing the earlier use of 3e/2<1. The residual parts
of the two marked jumps are each below one, and their
remaining list has mass greater than one. The signed
affine contradiction uses only e<1. Consequently p+t<1
and W is short, giving r+δ≤s as in Short89. No subsequent
use of the cut below 1/2 is needed.

## Retain the quotient and use the incoming product

At the cut below 4 let Z₄,N₄ be the complementary output
and input, excluding G and the return respectively. Use
local path factors m₄,i₄,B₄ and defects T₄,T₄'. Then

    T₄' G = m₄ T₄+B₄ N₄.                                  (1)

The whole P divides N₄ up to small factors. Indeed the
targets of P lie on the long leg inside the core. Each
substantial constituent has height at most x<2 and fills
its source below the cut. None can be the marked return,
of height at least two. Vanishing constituents are negligible
in total by the small-input estimate of Distance66. Thus
N₄/P has small denominator. Likewise C=Z₄/m₀ has small
denominator as in Complement88, with height 1−s−d₄.

Use the positive integer N and initial offset ρ of that note.
Set K=T₄' B₄−m₄ i₄ T₄. Congruence (2) there means exactly

    T' K P ρ = N m₄ B₄ C + L G,                            (2)

where L has small denominator. Here T' is the two-leg
defect. The relevant sizes are

    ht N = n = b+x−f = e−s−D−(f−4),
    ht B₄ = d₄+a,     ht m₄=d₄,
    ht L ≤ E = e+a−p−D−δ−s.

For the last bound, the left side of (2) has upper height
x+d₄+a+b−p−g by the initial offset estimate. Subtract
ht G=2+d₄. The other term divided by G has negative
height since n+a≤e+s<1+s. The bound also allows L=0.

Multiply (2) by T₄' and substitute (1). This gives

    P [T₄' T' K ρ − L B₄ (N₄/P)]
        = m₄ [T₄' N B₄ C + L T₄].                         (3)

The bracket on the left has small denominator. On the right
the positive first term inside the bracket has height
n+1−s+a. This strictly exceeds E, since

    n+1−s+a−E = 1−s−(f−4)+p+δ ≥ 1−e > 0.

Here n≥0 gives s+(f−4)≤e. Thus the right side is nonzero
regardless of the sign of L. The left side must have height
at least x. Comparing both sides yields

    1+e ≤ d₄+n+1−s+a,
    2s+D+(f−4) ≤ d₄+a ≤ δ+r ≤ s.

It follows that s=D=f−4=r=0 and therefore d₈=0. This
contradicts 2≤7d₈+8r. The result follows by rescaling and
using q=1/2−x−w in the original units.

The argument is conditional on the earlier cut, concentration
and prefix results. It does not exclude x=1/8, larger mixed
placements, or sequences outside entropy equality.
