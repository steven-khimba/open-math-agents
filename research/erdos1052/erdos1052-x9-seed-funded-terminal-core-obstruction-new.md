# A seed-funded closed terminal block in infinitely many odd phases

The odd simple-five threshold-nine branch has a binary-funded,
downstream-closed high core with no output to bases 3 or 5.  It is tempting
to try to exclude that branch merely from its closed cut, its forbidden small
outputs, or the Mersenne-terminal alternative in
[`erdos1052-x9-odd-simple-five-core-new.md`](erdos1052-x9-odd-simple-five-core-new.md).
The following exact physical block shows that none of those local properties
is enough.

This is an obstruction, not a unitary perfect number.  The remaining binary
seed factors and all omitted receiving columns still need a globally balanced
completion.

## The closed terminal core

Take the three physical rows

\[
 \mathcal K=\{11^2,61,31\}.
\]

Their complete successors are

\[
 11^2+1=2\cdot61,
 \qquad
 61+1=2\cdot31,
 \qquad
 31+1=2^5.                                            \tag{1}
\]

Thus `61` and `31` are simple rows, every displayed simple column is
filled exactly once, and the block has no exterior odd output.  Its sole
exterior odd input is `11^2`, its total dyadic cost is seven, and

\[
 A_{\mathcal K}
 =\frac{122}{121}\frac{62}{61}\frac{32}{31}
 =\frac{128}{121},
 \qquad
 11^2 A_{\mathcal K}=2^7.                            \tag{2}
\]

The terminal `31=2^5-1` has odd prime Mersenne index.  Hence this block
realises exactly the terminal side of the general terminal-or-repeated-cycle
dichotomy, with distinct prime bases and honest physical capacities.  The
three-row chain itself is already present in the earlier
[`sole-repeated-base classification`](erdos1052-k3-sole-repeated-exclusion.md);
the new point here is its exact simultaneous funding with the threshold-nine
residual block in infinitely many odd binary phases.

Adjoin the threshold-nine complement

\[
 \mathcal R=\{3^2,5\}.
\]

The successor identities

\[
 3^2+1=2\cdot5,
 \qquad
 5+1=2\cdot3                                            \tag{3}
\]

show that `\mathcal R` needs one exterior copy of 3, has cost two, and has
abundance `4/3`.  The union is an exact closed five-row block with exterior
input

\[
 I=3\cdot11^2=363,
\]

no exterior odd output, total cost nine, and

\[
 A_{\mathcal R\cup\mathcal K}
 =\frac43\frac{128}{121}
 =\frac{512}{363},
 \qquad
 I A_{\mathcal R\cup\mathcal K}=2^9.                 \tag{4}
\]

Every receiving valuation in these five rows is now filled exactly by the
displayed internal edges and the exterior input `3\cdot11^2`.

## Exact binary funding in infinitely many phases

Let

\[
 a=55m,
 \qquad m\text{ odd},
 \qquad \gcd(m,33)=1.                                 \tag{5}
\]

Then `a` is odd and `3\nmid a`.  LTE gives

\[
 v_3(2^a+1)=1.                                       \tag{6}
\]

Since `\operatorname{ord}_{11}(2)=10` and `a/5=11m` is odd,

\[
 \begin{aligned}
 v_{11}(2^a+1)
 &=v_{11}(2^5+1)+v_{11}(a/5)\\
 &=1+1=2.                                             \tag{7}
 \end{aligned}
\]

Also `5\nmid2^a+1`, because an exponent with `2^a\equiv-1\pmod5` is
`2\pmod4`, whereas `a` is odd.  Therefore the binary origin supplies
exactly the exterior input in (4): one copy of 3 and two copies of 11,
with no copy of 5.

It also cannot duplicate either displayed simple column.  The order of 2
modulo 61 is 60, so an exponent producing `-1\pmod{61}` is
`30\pmod{60}` and is even.  The order of 2 modulo 31 is 5, so no power of
2 is `-1\pmod{31}`.  Hence every odd `a` in (5) avoids both simple bases.

Thus (1)--(7) form an exact, seed-compatible, capacity-valid partial ledger
in infinitely many binary phases.  No local argument using only the closed
cut, the lack of 3- and 5-output, the terminal topology, or the direct binary
funding can exclude it.

## The first phase displays the unresolved global burden

At `a=55`, exact factorisation gives

\[
 2^{55}+1
 =3\cdot11^2\cdot683\cdot2971\cdot48{,}912{,}491.    \tag{8}
\]

The two large factors `683` and `48,912,491` are `2\pmod3`.  They cannot
be simple rows in the saturated odd simple-five phase, because their
successors would supply additional copies of 3.  They must instead be
repeated with even physical exponent and require compensating incoming
valuation.  The remaining seed prime has

\[
 2971+1=2^2\cdot743,
\]

and `743\equiv2\pmod3`; if 2971 is simple, its child 743 must likewise be
repeated with even exponent and additional input.

This is precisely where the local block stops helping.  The other seed
layers force further repeated columns and compensation, but the current
unrestricted theory allows those columns to be funded by a large closure or
reciprocal components.  The displayed block neither supplies nor obstructs
that missing global completion.  An embedding must additionally ensure that
no omitted row sends another copy to any already filled column at bases
3, 5, 11, 31 or 61; this noncollision condition is not established here.

## Consequence for a global strategy

The example rules out four tempting local finishes for the odd simple-five
branch:

1. a binary-funded closed high core need not contain a forbidden output;
2. its Mersenne-terminal alternative is physically realisable;
3. its exact abundance and dyadic cost can balance with no exterior odd
   output; and
4. the required low-column and high-core input can occur directly in the
   binary seed for infinitely many odd exponents.

A genuine uniform bound must therefore couple **all** remaining seed layers
to their receiving deficits.  In the first phase (8), that means controlling
the even-exponent repeated rows forced by 683 and 48,912,491, together with
either the repeated 2971 alternative or the conditionally forced 743 row when
2971 is simple, and proving
that their compensating suppliers cannot coexist within the remaining cost
and abundance budgets.  The present note makes no such claim.

The numerical identities in (1)--(8) use only direct factorisation, LTE and
multiplicative orders; they do not depend on a finite search or an assumed
width bound.
