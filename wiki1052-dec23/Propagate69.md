# The short leg cannot receive more extra input than the long leg

Assume the entropy equality setup of [Top64](Top64.md). With
the notation of [Distance66](Distance66.md) we obtain

    w ≤ x.

This draft treats all the asymmetric scales together. It does
not need the case analysis at 1/8 and 1/16, or the polynomial
argument in the last sections of Origin69.

## Common modulus

Suppose w=t>x. By Distance66, t is dyadic and at most 1/4.
In the long leg split immediately after the row containing
the first multiplier jump ≥t in reverse order. Use

    a=a₀ a₁,   P=P₀ P₁,    R=a₀ R₁+P₁ R₀

for the two consecutive pieces in forward order. Then a₁ has
height t, all its multiplier jumps are strictly below t and
all other positive multiplier jumps anywhere in the selected
configuration are ≥t. The product P₀ is small by the division
into descent and ascent. Here small means rational with numerator
and denominator of log o(H).

Use only the first two sections of [Origin69](Origin69.md).
The physical payment R* accounting for I up to a small factor
runs from a row of height t to a selected short-leg row of
height ≥1/2. For the core just above a cut tending to 2t from
below, its outgoing product consists of

    a₁ up to small factors, and one individual payment W
    of height t with W ≡ −B/i_* modulo I.

The latter congruence follows from m_* R*=i_* W+B, I=Iₑ R*.
All the quantities B,i_*,m_*,Iₑ are small positive integers.
For this and subsequent congruences the difference is I times
a rational with small denominator. They can be multiplied by
rationals of small denominator, including large integers.
No modular inverse of a nonunit is required.

Use simultaneous good cuts approaching the finitely many levels
2t,4t,...,1/2 from below as in Layers64. The bottom cut can
be chosen as in Origin69: for each fixed upper cut h<2t near
2t choose a good lower cut l between h/2 and t sufficiently
near t. Take examples sufficiently late for all the fixed cuts
before passing to the diagonal. The selected rows are above
these cuts by choosing the examples late, since their minimum
height has lower limit at least 1/2.

At each level s in this list write V_s for the exact outgoing
product including binary factors and N_s for the incoming product.
The cut gives both height s, and V_s−N_s=T_s is a positive
small integer by the minimum height bound in Layers64.
R* divides N_s at every level. Consequently

    V_s ≡ T_s  modulo I.

The substantial constituents of a₁ all cross every such cut by
endpoint filling. The other factors of a₁ together are small:
apply the uniform small-input estimate for targets above a
small fixed cut and let the cut decrease for the remaining
outputs. Equivalently, the constituents strictly below t have
total t and all are below the bottom cut. The part of a₁
crossing the bottom cut remains in all the higher boundaries
because its sources are selected rows. Call this labelled
product D. Then D has height t, a₁/D is small, and D is
congruent to a nonzero small rational. Indeed the bottom
boundary is D W times a small integer and W has a nonzero
small rational residue.

## Propagating individual residues

At every level s, apart from the fixed product D, the boundary
consists of finitely many individual payments with positive
limiting heights and a remainder of negligible total height.
Each of those positive payments is congruent to a nonzero
small rational modulo I. The bottom level was just proved.

Suppose this is known at s and consider the higher core at 2s.
Every outgoing payment of this higher core either still crosses
the lower cut or ends in the intervening band. In the first
case its physical label is unchanged. The second group has
total weight at least s in the limit because at most s can
still cross the lower cut. It has weight at most 2s−t because
D is retained. Every substantial payment into the band fills
its lower endpoint, so has limiting weight at least s. There
must therefore be exactly one such substantial payment z:
two would require 2s, and individually vanishing payments to
the band have negligible aggregate by the small-input bound.
No path selection or exhaustiveness assumption on band rows
is needed here.

Consequently V_{2s}/z is D times a sublist of the previously
controlled individual payments, times a small integer. Since
all these residues are nonzero small rationals and V_{2s}
has the same property, z has it too. Explicitly, if the
residue of V_{2s}/z is c, subtract its product with z from
V_{2s} and divide by the small rational c. This proves induction.

At the top the selected configuration itself has outgoing
side budget 1/2 and includes D. No substantial side payment
other than D's factors can land on an outside row above the
cut near 1/2, since its weight is at most 1/2−t. Internal
side payments have negligible total by T'. Hence the prefix
a₀ is, up to a small integer, a product of the controlled
individual payments. This also applies separately to its
row multipliers. There is no overlap with D since the prefix
and suffix use disjoint rows.

## The long offset

It follows that a₀ has a nonzero small rational residue, and
R₀ has a small rational residue, possibly zero. For the latter,
expand the offset as a positive sum of prefix multiplier
products times suffix extras. Substitute the finitely many
controlled residues. A common denominator is the product of
their small denominators, since each labelled factor occurs at
most once per term. The remaining multiplier product and P₀
are small, and the number of terms is subexponential.

As in Distance66 let A and j satisfy T' R=a j+A I. Then

    A I=a₀ D₀ + T' P₁ R₀,      D₀=T' R₁−a₁ j.

The integer D₀ is odd since a₁ is even and R₁ is odd. It is
positive and small. Indeed k≤q gives ht A≤b−2t, so A I has
upper height b−t=ht a₀. The last row of the prefix has
multiplier height at least t, absent from every term of R₀.
Thus ht R₀≤b−2t and T' P₁ R₀ has upper height b−2t+x<b−t.
This proves the claim about D₀.

Reducing the displayed identity modulo I gives

    0 ≡ c₀ + c₁ P₁

for small rationals c₀≠0 and c₁. If c₁ vanishes this is
impossible. Otherwise the right side has height x strictly
between zero and t, also impossible by rational separation.
Here x>0 is from Distance66 (for w>x its direct cut argument
does not require the x=w=0 boundary). This excludes w>x.

The complementary case x≥w, including w=0, remains open.
