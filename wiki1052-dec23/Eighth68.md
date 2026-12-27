# The asymmetric case w>x forces w≤1/16

Assume [Distance66](Distance66.md) with w>x. By [Parity67](Parity67.md)
and [Cube66](Cube66.md), w is dyadic, w≤1/8, c≥w and b≥2w.
We exclude w=t=1/8. Throughout t/2≤x<t. Use M=l C and reserve
A for the positive integer of Distance66. Small rationals have
numerator and denominator of log o(H).

## Forced jumps

In reverse order on the long leg, the first multiplier jump ≥t
has preceding mass exactly t, using all the allowance for jumps
strictly below t. The long leg still has at least t left and the
short leg has at least t. Since an output jump ≥2t is required
and the total available after the preceding mass is 3t, the
two remaining jumps are exactly t and 2t, one on each leg.
Thus d=0. Both are individual physical payments up to small
factors. Indeed the preceding mass t already crosses out below a
good cut sufficiently close to t from below, so the t jump
cannot split into smaller payments. Then these two masses
exhaust the cut just below 2t, giving the same conclusion for
the 2t jump. Use the vanishing-payment bounds as in Matching63.
Call the payments W₁,W₂ in increasing order.

On the input side P has height x, I height t and Q height
3t−x. The single row jump of I must contain a physical
payment of height t: otherwise the physical mass strictly below
t would include t+x. Likewise some physical payment R* into Q
has height v≥2t by the cut below 2t. All other payments into
Q together have height 3t−x−v≤t−x≤t/2. Thus the only two
substantial input payments of weight at least t are the one
accounting for I and R*.

## A long-leg integer relation

Cut the long leg just after the row containing its large output.
Write a=a₀a₁, P=P₀P₁ and R=a₀R₁+P₁R₀ for this composition.
The suffix multiplier a₁ has height t. In the prefix the large
output is in the last row, all earlier multipliers are small
in aggregate and P₀ is small by the descending/ascending split.
Thus R₀ is small, since the last multiplier does not enter it.

Using T' R=a j+A I gives

    A I=a₀ D₀+κ P,     D₀=T' R₁−a₁ j,     κ=T' R₀/P₀.

D₀ is an odd integer because the suffix is nonempty and its
offset is odd. Also κ is positive small. Since k≤q=3t−x,
ht A≤b−2t, and ht a₀=b−t≥t>x. Therefore D₀ is positive
small: a negative integer would make the right side negative.
In particular if W_j is the output on the long leg,

    A I=D W_j+κ P                                         (1)

for a positive small rational D, and ht A=b−2t.

## Following the two physical outputs

Let the selected rows be the two-path configuration. Every
outside row has upper limiting height at most v≤5t/2. Indeed
take any fixed good cut between v and 4t. The entire entering
budget 4t is used by inputs to the selected rows, since every
substantial such input fills its exterior source. No selected
output can supply an outside target above the cut either, as
each substantial one fills its target and weighs at most 2t.
The subset bound excludes any outside rows above it. Let the
cut decrease to v.

Take a fixed good cut h strictly between 3t/2 and 2t. Write
B for the outside rows at or above h. The selected outputs
of size below h exhaust its outgoing cut weight 2t. Thus the
aggregate output from B to below h is negligible. The only
substantial output from B to the selected rows is R*. It comes
from B since its source has height v. Each B row has only one
substantial outgoing edge, since two would require height at
least 2h>5t/2, by endpoint filling. All other outgoing payments
together are negligible by the small-input bound above the cut,
the exhausted outgoing cut below it and the binary budget.
There must be a substantial outgoing edge at every such row
by row balance. These statements are uniform by subsequence
extraction. A loop of the chosen edges would have negligible
external output, contradicting the subset bound and balance.
Following W₂ therefore reaches R*. The total side multiplier
height on that path is zero and its extra input height is v−2t
by telescoping. Composition gives

    Q=G W₂+L,    G,L>0,    ht L≤t−x,                         (2)

where G,L have small denominators: the path offset has upper
height v−2t and Q/R* has height 3t−x−v.

Now choose a good cut l just below t, above all smaller limiting
outputs and inputs, with 2l>h. Such a choice exists because
the positive lists are summable. The smaller selected outputs
exhaust the outgoing budget t there. The aggregate input to B
from outside B and the selected rows is v−2t by balance (B
receives W₂ and sends R*). This is at most t/2, so no substantial
edge from the outside band [l,h) can enter B. Any such edge
would fill its source and weigh at least l>t/2. Each outside
band row has at most one substantial output above l since 2l>h.
As before its remaining outputs are negligible in aggregate
and loops are impossible. Following W₁ thus reaches the physical
input accounting for I, the only available exit to the selected
rows. Its equal endpoint heights give negligible aggregate extras
as well. Hence

    I=μ W₁+ν,      μ,ν positive small rationals.             (3)

## Both placements fail

If W₁ lies on the long leg then b=2t, so A is small. Insert
(3) in (1). The coefficient of W₁ must vanish by separation
since x<t. The remaining small term cannot equal κ P of
positive height x.

If W₂ lies on the long leg use (2) in T'=M a m−P Q I.
As W₂ divides a, we have

    T'+P I L=H₀ W₂

with H₀ positive of small denominator, and small in magnitude
since x+t+(t−x)=2t. Eliminating W₂ by (1) gives

    I (H₀ A−D P L)=D T'+H₀ κ P.

The right side is positive of height x<t. The parenthesis
has small denominator, an impossibility since I has height t.
This excludes w=1/8 when w>x. The proof does not treat the
case w=1/8 with x≥w.
