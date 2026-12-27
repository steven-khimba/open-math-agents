# The short leg must spend positive output mass

Use the single-product placement of [Single66](Single66.md):
x=1/2, w=q=0. Then c>0. If the short-leg multipliers in
reverse order have a first positive jump, the long ascent extras
also have a first jump, and its size is at least as large.

## The exact comparison

Put λ=D/r³, Z=S/m, and Y=R/(a P). Since D and r are powers
of one prime, λ is a small positive rational. As usual small
means numerator and denominator of log o(H). The two identities

    Y = T λ r³/[P(T+P Q r)] − K/(T+P Q r),
    Z = (T' r−I T)/(T'+P Q I)

give, with κ=T λ Q I²/(T')²,

    Y=κ Z²+O(2^{(−1/2+o(1))H}).

Indeed K has upper height 1/2, r,P each have height 1/2
and Q,I,T,T' are small. Both Y and Z have height zero.
If m has height zero, Z is small. If the short reverse
multiplier list has a first positive jump, the prefix before
it is small and the tail exponentially small by reverse expansion.
Either way Y is within 2^{(−η+o(1))H} of a small rational θ
for some η>0. We examine this possibility below.

## Two series within one leg

Divide the long leg at the band minimum into descent and ascent.
Write their respective products a₀,P₀ and a₁,P₁, and offsets
R₀,R₁. The ascent multiplier a₁ and descent extra P₀ are
small by the path division in Layers64. Then

    Y=F+G,      F=R₁/(a₁ P₀ P₁),    G=R₀/(a P₀).

Read F forwards through the ascent extras, G backwards through
the descent multipliers. Each is a positive series with nested
denominators the successive prefix products up to small factors,
and small numerators. The total jump masses are 1/2 and b.
The tail after truncation immediately before a jump of size f
with preceding mass p has log height −p−f, by its first term
and the subexponential term count. A prefix has denominator
height at most p. The full value is small if the list has
no positive jumps. Vanishing jumps have negligible total.

If one list is empty or has a first positive jump, its sum
is exponentially close to a small rational. Therefore the
other list has the same approximation property. When both
lists are of this type, replace each by its full value if
empty and the prefix before its first jump otherwise.
The sum of these small rationals equals θ exactly by
separation. The positive tails must then each have upper
height −η or smaller.

When m is small, η=1/2, and the first ascent jump, if it exists,
is strictly below 1/2 by Spread71. Thus its positive tail
dominates the comparison error. When m has a first jump g, the
comparison gives η=min(g,1/2). If both long series have first
jumps or are empty it only implies that both first jumps, when
present, have size at least η. We retain this possibility.
On the other hand, a series with positive jumps and *no* first
one cannot be exponentially close to a small rational. For
any proposed exponent choose a jump so early that p+f is
smaller than that exponent. Such jumps exist since every
positive jump has positive preceding mass and these masses
have summable tails. The prefix before this jump would be at
nonzero distance of height −p−f from a small rational, violating
its denominator bound. Therefore under the approximation either
both lists have no first jump and positive mass, or both lists
individually are empty or have a first jump, with F nonempty.

## The no-first-jump alternative

Take a sufficiently small dyadic t and the first jumps ≥t in
F,G, of sizes f,g with preceding masses p,j. Then 0<p,j≤t
by the cut bounds, and p+f,j+g tend to zero as t does.
Indeed each fixed positive jump has a positive predecessor,
so cannot remain the first above arbitrarily small thresholds.
The truncated sum differs from θ by a nonzero amount of height
−min(p+f,j+g), by positivity and the stronger error exponent η.
Rational separation gives p+j≥min(p+f,j+g). Thus p=t or j=t.

Let N,J be the actual prefix products, omitting small factors
from the denominators by clearing them separately. Write the
truncated difference times N J and a small integer as

    Z₀ = A J + B N − C N J,

where A/N and B/J are the positive prefixes after scaling
and C is the correspondingly scaled θ. This is a nonzero
integer of height zero since p+j≤min(p+f,j+g).

Take the actual core cut tending to t from below. Its input
and output products U,V have height t, with V−U a positive
small integer E. Up to small factors N divides U and J divides
V. Indeed every substantial constituent of these prefixes
has weight strictly below t and crosses the cut by endpoint
filling; the other pieces have negligible total by the small
input and output bounds. Write N=N' n, J=J' j₀, retaining only
the crossing factors in N',J', so n,j₀ are small. Absorb n,j₀
into a new common scaling, giving the same type of identity
with N',J' in place of N,J.

If p=t then U=N' u with u small. Multiplying the new identity
by u and reducing modulo J' gives u Z₀ ≡ −B E modulo J'
(with the rescaled notation). Thus B/J' differs from a small
rational by a quantity of upper height −j: divide the exact
integer B E+u Z₀ by J' and then by E. If j=t use V=J' v
and reduce modulo N' instead to get the analogous approximation
for A/N'. In either case a positive prefix of denominator
height h>0 is approximated to exponent h. Inside it choose
a jump with preceding mass l and size f' such that l+f'<h.
Its truncated prefix is then at nonzero distance of height
−l−f' from a small rational, impossible. This is the mechanism
of Exclude63 applied directly at a smaller cut.

## Conclusion

The case c=0 is impossible. If the short reverse multiplier
list has a first jump g, the long forward extra list must have
a first jump f≥g, and the long reverse multiplier list must
be empty or have a first jump of size ≥g. In fact the minimum
of the existing first sizes on the long side equals g. Indeed
g≤f<1/2, and the difference between κ Z² and its value at
the short prefix has height −g (the prefix has height zero
since Z does). This dominates the comparison error and the
two long tails have the same sign.

If the minimum is attained by the long multiplier list at g,
there are two output jumps of size g. The least dyadic
threshold strictly above g is at most 2g. Its allowance
(use the full 1/2 if the threshold is 1/2) forces it to equal
2g. Thus g is dyadic and all other positive output jumps
have size at least 2g. This restriction also covers a tie
between the two long lists.

## Exact binary restriction when the short list has a first jump

Use the equality of the truncated values Y₀=κ Z₀² just proved.
The retained terms of Y are a consecutive interval of physical
rows on the long leg between the two truncations (start at the
first row if the descent list is empty). They are nonempty
since Y has height zero and the tails are exponentially small.
The first cut, if present, drops the corresponding multiplier
row. The last cut drops the corresponding extra row. With the
full leg denominator a P, all preceding multipliers and all
subsequent extras cancel from this interval sum. The remaining
numerator is odd since only the first retained term contributes
odd parity, and all extras are odd. Hence the negative binary
valuation of Y₀ equals the sum of the binary valuations of the
multipliers in the retained interval. Likewise for Z₀ use the
terminal short interval after its first reverse jump. As κ is
a ratio of odd integers, the long interval spends exactly
twice the binary weight of the short interval.
