# The short input is strictly below 1/12 at the eighth

Assume entropy equality and x=1/8. Then w<1/12. If w>0
the quarter drop must be long. This removes the equality
case of [Eighth94](Eighth94.md), not the whole endpoint.

Use the units of Eighth94 and suppose x=2, w=4/3. Write
h=2/3, so that A,I have height 2h, P has height 3h, and
Λ,C,U,V,L have height h. The last equation of Eighth94 gives

    W=Y C V−k₀ U L

positive small: multiply by Λ and use the positive right
side of height h. Small rationals here and below have both
numerator and denominator of negligible height.

## The complementary output is exhausted

Use exactly c=(P/R)i₄ T₄/T₄' and n=T₄'/i₄ for the
residues defining U,V in Eighth94. The lower path gives

    U=(P/R)(B₄/T₄')(Z/A),       V=(m₄/i₄)(Z/A).

Thus W/(Z/A) has small denominator, since Y C has small
denominator and so does L. Since Z/A also has small
denominator and W is positive small, Z/A is small.
Consequently Z has height 4/3 and the departure G has
height 4−4/3=8/3.

In fact the two legs use the whole output. If f is long,
the three disjoint groups A, f and G have total at least
4/3+4+8/3=8 provided G is short. It cannot be common,
since d≤2 by Eighth94, or long by the departure exclusion
there. If f is short, the same count applies: G cannot
be part of f since the full long mass is 4/3 and f has
positive preceding mass. In both cases f=4, d=0 and the
only substantial short drop apart from a possible f is
the row containing G. If f is short, G precedes f in
reverse order by the short parity bound. Thus the short
prefix B₀ before G has small denominator and the positive
tail B−B₀ has height w−8/3=−4/3.

## A small positive difference

Put β₀=ε/T' and t=ht Q₀≤h, with the common prefix Y
from Eighth94. The tail K/Q−Y has upper height −4
since d=0. The comparison K/Q=B E/T' plus an error of
upper height w−6 therefore gives

    Y−β₀ B₀/A = [B(E−ε/A)+(B−B₀)ε/A]/T' + O₄.

The second summand has height −8/3. In the short f case
the first vanishes because the retained long interval is
the whole leg. This is impossible by separation: the left
side has denominator height at most 4/3+t≤2 and is positive.
Thus f is long. The first summand is now positive of height
w+(2−w−4)=−2 by the exact reverse tail at f. Hence t=h
and

    η=A C Y−β₀ C B₀

is positive small, since C/Q₀ has small denominator and
height zero. This argument uses the sign of the retained
correction, not just its upper bound.

## The upper return gives a second residue

The common input after Q₀ has height exactly four. Its
first jump has size at least four, so it is concentrated
on one row up to negligible factors. That row receives
the physical return y at the cut below eight. Indeed all
other selected inputs P,I,Q₀ are individually smaller
than four and together exhaust four, so the marked jump
must contain a payment of size four by the lower cut.
All selected inputs cross below eight and exhaust it.
The same reasoning on outputs gives a departure of size
four in f. The exterior path equations thus give

    y=a₁ P I C+a₀

for positive small a₁,a₀, since Q₀/C is small and the
two path excesses vanish. The selected payment entering
that common row has height 24+x+w+t=28, and shares the
prime of y. It is a positive small multiple of y⁷.
Composition from the merge up to but excluding that row
gives

    b y⁷=Q₀ (D r+Y)

with b positive small. Indeed the offset divided by Q₀
is exactly the prefix Y of the forward series, and the
preceding multipliers have negligible height. Consequently

    C Y = α C+β,        β=(C/Q₀)b a₀⁷ > 0,

where α has small denominator by expanding y⁷−a₀⁷ and
dividing by C. It has upper height zero by the left side,
so α is small. This calculation never divides a congruence
by an uncontrolled denominator.

## Affine and cubic polynomials

Substitute this formula into η. Then A β−η is a multiple
of C up to small denominators. Also A V=I C+n. Hence

    η V−β n = C [β I−(β₀ B₀−α A)V].

The bracket has small denominator and upper height zero.
Thus V is affine in C with small coefficients and nonzero
constant β n/η. Its slope is nonzero since V has height h.
So L=δ C−γ V is affine too, with nonzero constant and
nonzero slope by its height h.

The following divisions are over small rationals. A polynomial
of bounded degree evaluated at C has small denominator, and
a nonzero small constant cannot be a multiple of L up to
small denominators since ht L=h>0. Therefore dividing
(C Y)V−W by the affine polynomial L has zero remainder:
its value is k₀ U L. This makes U affine in C.

From the definitions,

    A L=Λ C²−γ n.

Let z be the nonzero small root of the affine polynomial L.
Then Λ z²−γ n is divisible by L up to small denominators,
since C−z is a small multiple of L. The quotient has upper
height zero by ht Λ=ht L=h. Thus Λ is affine in C with
nonzero slope. Now divide Λ C²−γ n by L. As before the
constant remainder vanishes. Hence A is quadratic and
P=c+A U is cubic in C, with the degrees exact by their
heights 2h and 3h.

Finally D and Λ are powers of the same merge prime with
heights 18 and h. Thus D=κ Λ²⁷ for positive small κ, while
Eighth94 gives D=α₉ P⁹+β₉ with α₉,β₉ positive small.
This is a polynomial identity: if their difference were
nonzero, its highest nonzero term at C would dominate all
lower terms, since all coefficients are small and ht C>0.
At the root of Λ the value of P must be nonzero. Therefore
the order of vanishing of α₉ P⁹+β₉ there is the order of
P minus its value there, at most three. It cannot be 27.
This contradiction proves the claims.
