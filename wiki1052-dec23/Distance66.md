# The long leg must receive substantial extra input

Use [Top64](Top64.md) and [Summary65](Summary65.md) under the
entropy equality hypothesis. In units H=A/2 write

    x=ht P,   w=ht I=u−1/2,   q=ht Q=1/2−x−w,
    b=ht a,   c=ht m,         d=ht(l C)=1/2−b−c.

All are limiting heights, after extraction. Thus 0≤w<1/2.
Write K=N+l and k=ht K≤max(q,d), using the peak division in
Top64. Put r for the short-leg payment and D for the long one
at their common receiver, with heights 1/2+w and 1+x.
Then

    x>0,     w≤1/4,      w≤2x.                                (1)

If w>x then w is dyadic, the short leg has exactly one substantial
extra jump of size w, and b≥2w. In all cases d≤4x.

## A positive integer and a parity obstruction

Use the defects T,T' from [Theta64](Theta64.md). The relation
T D=l C z R+P K multiplied by a and the first defect give

    a T D=P Q r R+T R+a P K.

Since D and r are powers of the same prime and D has strictly
larger height, r divides D. Consequently

    A=(T R+a P K)/r=a T (D/r)−P Q R

is a positive integer. Its height is b+x+k−1/2−w, since
R has height at most b+x. In particular

    b+x+k ≥ 1/2+w.                                            (2)

If k≤q this gives b≥2w. If k≤d it gives x≥w+c.
At least one applies. Thus w≤1/4 since b≤1/2 and x+w≤1/2.

Now set j=l C m R−T I (D/r), also an integer. The two
defect formulas give exactly

    T' R = a j + A I.                                         (3)

For example substitute T'=l C a m−P Q I and the expression
for A above. The sign of j is immaterial. The positive
difference T' R/a−j has height x+k−1/2.

Suppose w>x. Then k≤q, so b≥2w and the difference has
height at most −w. Expand R/a starting at the merge end of
the long leg: in reverse row order the denominators are
successive prefix products of the even multipliers and the
numerators are products of the odd extras strictly preceding
the term in this order. Each numerator has height at most x.
A nonempty truncation has odd numerator over its even full
denominator, since only its final term contributes odd numerator.

At a multiplier jump of size f>x with preceding mass h, the
tail has absolute size at most 2^((x−h−f+o(1))H). If h<w,
the truncated series multiplied by odd T' is thus closer to j
than the reciprocal of its denominator, impossible by parity.
The truncation is nonempty since the terminal long supplier
pays weight 1+x to a strictly larger target and therefore has
negligible multiplier. We have proved

    f>x   implies   h≥w.                                     (4)

## Dyadic capacities

The lists of extra products in P,I,Q together have total 1/2;
the lists of multipliers in a,m,l C also have total 1/2.
On each side, for any dyadic t≤1/4 the mass of positive limiting
jumps strictly below t is at most t. For inputs use a good cut
just below t: each substantial constituent of a smaller jump
fills its source, since its target has height at least 1/2.
For outputs a substantial side payment fills its target, since
the source already pays at least 1/2 on its selected edge.
Use finite sublists then pass to the limit. Vanishing jumps have
vanishing total by the small-input bound and, for outputs, the
arbitrarily small outgoing cut bound as in Fork63. These
statements concern physical products and need no third-layer
attachment. Internal surplus payments have negligible total
by the defect T'.

If x=0 then w>0 by Summary65. For any dyadic 0<t<w,
the long multiplier list of mass b≥2w must have a jump ≥t.
The first such jump has preceding mass at most t, contradicting
(4). Thus x>0. If w>x choose the least dyadic t strictly
above x, so x<t≤2x and t≤1/4. The same argument excludes
w>t. If w<t then all entries of P and I are strictly below t
and x+w>t, impossible. Hence w=t. There must be a jump
of size exactly t in I, since otherwise the same input argument
applies. This proves (1), and d≤max(x,2w)≤4x follows.

Moreover, in this last case the first long multiplier jump ≥t
in reverse order has preceding mass exactly t by (4). It uses
the entire allowance for smaller output jumps. In particular
all substantial multipliers on the other two segments have
size at least t.
