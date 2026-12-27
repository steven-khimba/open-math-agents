# Opposite signs at the physical return

**Draft result.** Under the entropy-equality hypotheses each incoming
row extra has height at most **17/40** in the original units. Thus at
most **85%** of the total input can occur on one row. The key is to
reduce the small positive transfer error modulo a return payment.
The full output at that cut has a positive residue, but the short
multipliers have a negative one. Both placements of the departure
give the same contradiction.

This argument replaces Margin125 and Parity126 for the open interval.
It uses [Strict123](Strict123.md) for the endpoint and does not
establish finiteness of the unitary perfect numbers.

## Extend the placement argument

Use sixteenth units and suppose a row has height 7−h, 0<h<1/5.
It is long. Keep [Near124](Near124.md) notation, e=1+h. As there,
one of p,s,w,q reaches one, and the physical return y below two
lands in that group. We spell out the changes to the earlier bounds.

* If p or s reaches one, common jumps are at most 4h<1, so d≤1
  by the cut below one and k≤1. For p≥1 the right side of the
  norm inequality is at most 6+4h. For s≥1 it is at most 4+8h.
  Both are below 7−h.
* Thus w or q reaches one and p+s≤h. Since 4+2e+p<8−e,
  the product comparison still gives a unique leg jump f≥4.
  In the short placement the same double truncation at two gives
  l≤2, and the improved (F) gives 8≤2l+3e−2w−q+k.
  Hence k>q and l≥4+j−3e+2w+q. This excludes w≥1 and gives
  l>1, j≤3h when q≥1. Stop before the first reverse long jump
  g≥1, of preceding mass u. Such a jump exists by the cut below
  one. Since u+g≤l≤4−j−d≤f+j−k, the long error dominates or
  ties the short error in the double truncation of Quarter121.
  The marked-row error is smaller. Parity and separation force
  g≤j+p+w≤4h<1, impossible.
* For long f, k−8<−l−j−2e−p still holds by k≤max(q,d)
  and l+j+d≤4. The rest of the long argument in Near124 gives

      4≤f≤j+p+w,    2≤g≤l+p+w+k,    w≥1.

  Here j is the full short mass and g the first reverse short
  jump reaching two. In particular y supplies I.

Write a=f−4, z=j−3, r=8−f−l−d−j. Thus r is long multiplier
mass strictly before the f row in forward order. We have

    l+d≥1−h,   −h≤z≤h,   a+r≤2h,   g−2≤2h−r.

Indeed l+k≥2−p−w and k≤d+q give the first. The rest follow
from the budget and l+d≤1+h−a−r using j≥3−h.

## The physical cuts

Write W₈,V,W for the selected departures below eight, four and
two. As in [Margin125](Margin125.md), W₈ belongs to f since the
selected theta rows exhaust the output at eight. All other payments
cross below four, leaving at most a there, so V belongs to g.
Indeed the nonshort output outside W₈ totals at most 1+h and
the short output outside g at most 1+h. Put ht V=2+b.
Then 0≤b≤g−2. All selected payments except W₈,V cross below
two, leaving room there at most a+b≤4h<1. Hence W belongs
to the selected rows. It cannot be before f or on f since
a+r<1. Nor can a second payment of height one be on g.

Here and below, assertions about crossing concern substantial
payments. In actual products one may discard factors of aggregate
height zero when tracking the crossing labels, keeping their
exact ratio when clearing denominators. This uses endpoint filling,
the small-input and lower-cut estimates of Distance66 and the
simultaneous cuts of Layers64. In particular the target of V,
of limiting height at least two, is above the diagonal cut just
below two. All payments left after W₈,V have limiting heights
bounded strictly below two.

Write ht W=1+u and ht y=1+v. Let O be the entire physical
output from the core below two, including binary factors, and
L=O/W. From [Layers64](Layers64.md), with subscript denoting
the cut threshold,

    O ≡ T₂,     J W ≡ −B,     B L ≡ −J T₂,
    T'₄ V ≡ m₄ T₄                                      (mod y).

Indeed y divides the input below two and the complementary
input below four. The latter holds since y goes to a selected
row and is smaller than the return below four. Here J=i₂,
B=B₂, with heights v,u+v. Also ht m₄=b and all defects T,T'
have height zero. No modular division will be used.

## The positive integer

Use [Spread117](Spread117.md) and [Transfer120](Transfer120.md).
Split the long multipliers into the product F through the f row
and the remaining product α of height l. Up to the marked input
row (excluded), write R₀=F Rₜ+Rₚ Pₜ, where Rₚ is the offset
through f and Rₜ,Pₜ are the offset and extras after f before
the mark. Then Y₀=Rₜ/(α P₀) and ht(Rₚ Pₜ)≤r+p since each
prefix offset term omits the multiplier of the f row.

Put t=T' for the theta defect and define integers

    D=a₁ α P₀(H−t²Y₀),    N=a₁ α P₀ t(K+T Y₀),
    E=D S−N m I.

Here a₁ is the negligible terminal multiplier from Spread117.
The first term of the Transfer120 error dominates strictly
since l+f<8−e and l+k+f<8. Thus E is positive, of height
j+w+p−f=z+w−1+p−a. In particular this is a signed estimate.

Since I is divisible by y, the exact expression for H gives

    D ≡ a₁[α t M m (F Rₜ+Rₚ Pₜ)−t² Rₜ]
      ≡ a₁ t Rₚ Pₜ α M m                              (mod y).

The cancellation uses F α M m=t+P Q I. In the short offset S,
terms before the row taking y contain y. Thus m₁ S≡m S₁,
where m₁,S₁ are the multiplier and offset from that row onward.
Here ht m₁=0 and ht S₁≤w−1−v. Consequently

    m₁ E ≡ a₁ t Rₚ Pₜ S₁ (α M m) m                     (mod y).

## Clear the two residues

For precision, a signed residue of X represented by integers
(n,d) means d X≡n modulo y with d positive. Such pairs multiply
even if d has common factors with y. All replacements below
are equalities after cross multiplication or the displayed cut
congruences. Heights of numerators refer to their absolute values.

The product α M m/V crosses below two up to factors of total
height zero. Its height is 2−a−r−b. Hence O/(α M m/V) has
a positive numerator of height a+r+b and denominator of height
zero, by cancelling the common physical payments. Using O and V
gives a **positive** residue of α M m with numerator height b
and denominator height a+r+b.

For m the sign is **negative** in both cases.

* If W is short, use m=V W times a product of height z−b−u.
  The residues for V and W give numerator height z+v and
  denominator height v.
* Otherwise m/V crosses below two outside W. The quotient
  L/(m/V) has numerator height b−u−z and denominator height
  zero, again by matching physical factors. Use the residues
  for L and V to get numerator height b+v and denominator
  height b+v−z.

Thus y divides a strictly positive sum, obtained by clearing
the final congruence for m₁ E. In the short case both summands
have upper height

    r+b+z+p+w−1+v ≤ 4h+v.

In the other case they have upper height

    r+2b+p+w−1+v ≤ 5h+v.

In each case the term involving S₁ actually saves a further v
in the upper bound. Both bounds are strictly below 1+v, the height of y. This contradiction
proves the draft bound (7−1/5)/16=17/40.

Run `uv run --with z3-solver --with sympy python check_sign127.py`
and compare with [sign127.log](sign127.log). These checks cover
the linear implications and offset cancellation. They assume the
limiting comparisons and physical payment bookkeeping. The next
audit should focus on the sign of E and the matching of labels
in O and L, independently of any polynomial argument.
