# The asymmetric case w>x forces w≤1/32

Assume [Origin69](Origin69.md) with t=w=1/16. In this note
only, express all limiting heights in units of t, writing
X=x/t in [1/2,1). Thus P has height X, I height 1 and Q
height 7−X. Congruences modulo I allow rational multiples
of I with small denominator. If both sides have small
denominators and upper absolute heights strictly below 1,
they must agree. Small denominators need not be units modulo I.

## Two large outputs

The selected rows are the two legs and common segment.
The suffix multiplier product a₁ of height 1 exhausts the
output cut just below 1. Together with W from Origin69 it
exhausts the output cut just below 2. Here W can originate
outside the selected rows. It cannot lie on the long leg
or common segment and satisfies

    W ≡ −B/i_*  modulo I                                  (1)

by the traced path. The right side is a nonzero small rational.

All other substantial selected side payments have height at
least 2. Their total is 6 if W occurs in m, and 7 otherwise.
At least one such payment is on the long leg and at least one
on the short leg by Origin69. There is a selected payment of
height ≥4 by the dyadic cut just below 4. Hence there are
exactly two, one on each leg, and M=l C is small. Write Z
for the larger of height f≥4 and Z' for the other of height
g≥2. Thus f≤5 and g≤3.

In fact the only possibilities for the larger output are

    f=4,  or  f=5 with W sent from above the cut near 4.

To see this if W lies in m then f+g=6 forces f=4. Otherwise
the selected outputs contributing just below 4 have total 1+g,
leaving 3−g≤1 for all other downward crossings. Fix a good
cut sufficiently close below 4, above 13/4 and all strictly
smaller limiting selected inputs and outputs, and off the
limiting height of the source of W. Every substantial other
crossing goes to a target of its own weight by endpoint filling.
If its weight is below 2 it must be W, by the already exhausted
outgoing cut just below 2. Vanishing payments to targets above
any small fixed cut have negligible total, and the budget below
that small cut tends to zero. Thus the remainder is zero or
one, the latter precisely when W crosses. This proves the claim.

## What the larger output buys

There is exactly one selected input R* of height v≥4, in Q.
Existence follows from the entering cut budget 4, since the
selected input total is 8, and uniqueness from ht Q=7−X≤13/2.
No outside row has upper limiting height greater than max(f,v).
Indeed at good cuts between this maximum and 8 all the incoming
budget 8 goes to the selected rows. The selected rows cannot
send a substantial payment to such a high outside row either,
so the subset bound excludes the outside set above the cut.

Let B₄ consist of the outside rows above the chosen cut near 4.
Each row has at most one substantial output to above that cut,
since twice the cut exceeds 13/2. Every other outgoing payment
from B₄ is negligible in aggregate, except possibly W of height
one as just shown. Hence every row there has a unique substantial
output above the cut. A loop is impossible: its external output
is at most 1+o(1), strictly below the minimum row height, whereas
the subset inequality and balance require at least that minimum
up to o(1). Start at the target of Z and follow those outputs.
This reaches R*, the only available exit above the cut.

If W crosses from B₄, it belongs to this path. Otherwise the
path has negligible total multipliers and must end at v≥f=5.
For clarity one can argue directly by balance: B₄ would
then have a nonempty complement to the path inside B₄.
The total input to B₄ other than Z is v+1−f=v−4≤5/2
when W crosses. The path sends negligible weight into its
complement since all its substantial high outputs are chosen.
The complement therefore violates the subset bound. The same
argument when W does not cross uses v−4 again.

Composition along the path and multiplication by Q/R* give

    n Q=G Z+L,                                            (2)

where n is a positive integer of height f−4 and is either
small or W times a small integer. The path extra product has
height v−4 by telescoping. The path offset has upper height
v−4+f−4 by its product expansion. Thus G,L are positive
integers with ht L≤(7−X−v)+(v−4)+(f−4)=f−1−X.
Since Z divides a m, multiplication of T'=M a m−P I Q
by n now gives

    n T'+P I L=H₀ Z

with H₀ a positive small integer. By (1), Z is therefore
congruent modulo I to a nonzero small rational in both cases.

## The long output cannot have such a residue

Write Z_L,Z_S for the two large outputs on the long and short
legs respectively. The long prefix ending at the row containing
Z_L has product a₀ equal to Z_L times a small integer. All
earlier multipliers are small in aggregate. Its extra product
P₀ and offset R₀ are small since it ends on the descent.
The suffix multiplier product is a₁. As in Eighth68,

    A I=a₀ D₀+κ P,    D₀=T' R₁−a₁ j,    κ=T' R₀/P₀.

Here D₀ is odd. Its height is at most zero, since ht A≤ht a−2
by Distance66 and ht a₀=ht a−1≥2>X. It is positive by the
same inequality. Thus modulo I the long output Z_L is a
negative small rational times P. Since 0<X<1, this excludes
Z=Z_L immediately.

If Z=Z_S, then m is congruent to a nonzero small rational,
using (1) for the possible W factor. So is a₁, by the second
affine relation in Origin69, whose constant term β is nonzero.
Consequently M a m modulo I is a nonzero small rational times P.
But it is also T', a positive small integer. Separation again
contradicts 0<X<1. This eliminates both placements.

The smaller dyadic values remain open, as does x≥w.
