# The return below twice the short input misses the short leg

Assume the entropy-equality draft at x=1/8 with positive w.
Use sixteenth units throughout. By Dyadic112, w≤1/4 is dyadic
and the merge extra has negligible height. At the cut just
below 2w the Layers64 return cannot supply the short input I.

More precisely let A₀ denote the first reverse long multiplier
jump (height w). Only the following placement remains.

The physical departure accounts for A₀ and I is spread across
more than one row. The entire input below w is then accounted
for by the short leg, up to negligible factors.

All product identifications below allow positive small rational
factors. This concerns whole labelled products, not individual
divisors of the complementary groups.

## Affine coordinates

Write W,L for the departure and complementary output, R,N for
the return and complementary input. Since A₀ and I each cross
this cut with weight w, the physical W and R each weigh exactly
w. Indeed each either belongs to the corresponding group or is
disjoint from it, and has weight at least w. As in Equal70,

    m* R=i* W+B*,      T₁=m* L−i* N,
    T₁ R=i* T₀+B* L,   T₁ W=m* T₀+B* N.

All coefficients are positive small integers, m* even and the
others odd. Thus each group is affine over small rationals in I,
which is proportional to R or N by a ratio of odd integers.
If I is proportional to R then L has negative constant in I.
If I is proportional to N then L has positive constant in I.

Whenever one row accounts for I, composition as in Origin69 gives

    m₁ r=λ I^n+S₁,       n=8/w+1,

with m₁ even small, λ a small ratio of odd integers, S₁ odd
small. This uses the entering payment of height eight on the
same prime as the row extra. Consequently W cannot divide the
long or common multiplier product. Indeed

    T' λ I^n−m₁ T I+T' S₁=m₁ M a S_full

by the theta equations. If W divides M a then the polynomial
on the left must vanish at I evaluated at W=0, by reduction
modulo W with small denominators. For I proportional to R the
argument has even reduced denominator, impossible by the odd
leading coefficient. For I proportional to N the argument is
an even ratio with odd denominator, impossible by the odd
constant. This proves the assertion when W supplies A₀.

## When L supplies the first long jump

All remaining substantial physical side payments crossing below
2w are then confined to W. Use the reduced long comparison in
Dyadic112 immediately after A₀, including in its product any
preceding negligible factors in reverse order. Thus

    E/T'=b/A₀ + error of upper height −2w

for positive small b. Indeed the next long jump is at least w,
and the reduction with c works at this stopping point regardless
of whether W is on the long leg. Write B_s=S_full/m_full and
K/Q_full for the common series. By Quarter77,

    K/Q_full = b (I/A₀) (B_s/I) + error of upper height −w.    (1)

Here I/A₀ differs from a positive small constant by a term of
upper height −w by the affine coordinates.

If I is proportional to N, the return R exhausts the other input
budget, so no common extra of size strictly between zero and w
is possible. Thus K/Q_full is small up to error of upper height
−w. Equation (1) gives the same conclusion for B_s/I.
This forces I onto a single row. Indeed in forward order the
terms of B_s/I have denominator the preceding extras through
the row times the remaining multipliers from that row onwards.
Stop before a positive extra jump z of preceding mass l with
l+z<w. The tail has height −l−z by ascent. To see the prefix
denominator bound, discard all terms at or before the last
substantial multiplier, if present, of size at least w. Their
total has upper height −w. Remaining multipliers are negligible
in aggregate and the prefix denominator height is at most l.
Separation from a small rational is impossible. This argument
also handles jumps without a first one, by taking an early jump
with l+z<w. A single row follows since total extra mass is w.

If I is proportional to R it already lies on one row. Thus in
both cases W cannot be long or common by the parity argument.
Now B_s/I is a positive small constant plus a positive remainder
of upper height −w, by retaining only the rows strictly after
the last substantial short multiplier and strictly before the
marked extra. This interval has a term of height zero in the
normalised sum since B_s has height w. Hence (1) forces the
common series to agree with a small rational to upper error
−w. Its first positive extra jump must have size at least w.
Indeed truncation at preceding mass l and jump z with l+z<w
gives the same separation contradiction, using the pre-peak
series of Zero65. In particular any common extra crossing this
cut of positive height must be concentrated on one row if it
occurs before the first jump of size ≥2w.

## A common first jump of size w is impossible

Suppose the first common extra jump has height w. Its product
U exhausts the input group complementary to I and is affine
in I with nonzero slope. The selected payment entering this row
has height 26+w, since the merge combines D and r and all
preceding common multipliers and extras are negligible. It is
on the same prime as U. The row is strictly after the merge.
Composition up to it therefore gives

    D r = c U^h − d,      h=26/w+1,

with positive small c,d. Here the offset is positive because
the merge row itself contributes. As D and r are powers of the
same prime, (D r)^n/r^h is a positive small rational. Therefore

    (c U^h − d)^n = e (λ I^n + S₁)^h

for positive small e. This is a polynomial identity in I since
the degrees are fixed and I has positive height. But each base
polynomial is squarefree in characteristic zero, by its nonzero
constant in its own affine variable. Their root multiplicities
n and h differ, a contradiction.

## The sign and the location of W

The first common jump is now at least 2w since any smaller one
would cross alongside I. Thus K/Q_full equals a positive small
constant up to upper error −2w. If I is proportional to R,
write A₀=α I−δ with α,δ positive small. The reduced long tail
is positive and B_s/I is at least its positive small central
sum b₀ above. The leading constant of K/Q_full must equal
b b₀/α by (1). Yet

    (E/T') B_s ≥ b b₀ I/(α I−δ)

exceeds that constant by at least a quantity of height −w.
The original Quarter77 error has upper height w−6. This is
impossible. Hence I is proportional to N.

## The last parity test when L supplies A₀

Apply Dyadic112 at t=2w. We have p=w and q=0. If j=0 then η
has upper height −w, impossible since η has small denominator
and is nonzero. Indeed A m F is even while β S Q is odd over
an odd denominator by the reduced long parity calculation in
Next109. Therefore W occurs inside the retained short interval
and j=w. Thus β and V are small, with β of odd denominator and
V of strictly positive two-adic valuation. Also F,Q are small
odd integers. Recall the exact identity

    β V S=I (H/Q) F+C,        C Q=T₀ F−V η.

In particular C is odd over an odd denominator.

Now use a formal variable Y in place of I. Since I is proportional
to N by an odd ratio, W=(m* T₀+B* N)/T₁ is affine in Y over
small rationals with odd denominators. Also H=R N/I is affine
over small rationals. Replace the unique substantial retained
short extra by Y divided by the product of all other short
extras, a small odd integer. In the retained multiplier carrying
W replace that physical odd factor by its affine expression.
All remaining multiplier factors in this interval are small
in aggregate since j=w. The resulting S(Y) has degree at most
two and small coefficients with odd denominators, directly from
the row sum. The number of terms is subexponential and the
denominators divide a single small odd product.

Holding β,V,F,Q,C fixed gives a polynomial identity by evaluation
at Y=I of positive height. At Y=0 it would give

    β V S(0)=C.

The left side is zero or even over an odd denominator and the
right side is odd over an odd denominator. This excludes L.

Finally when W supplies A₀, I cannot occupy a single row by the
initial parity test. Thus no payment of size w occurs in I and
its physical constituents exhaust the cut below w. In particular
the next Layers64 return lands on the short leg, with size at
least w/2 and strictly below w. This smaller return is distinct
from the one excluded at the beginning of the note.
