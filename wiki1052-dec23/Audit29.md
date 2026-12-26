# Two further units at each of the four short paths

Under the conditional hypotheses of [Paths28](Paths28.md), use
its radical rate R, diffuse rate Δ and visible rate G at exponents
coprime to six. Then

    R + 42(Δ+G) ≥ 43.                                               (1)

The main new case is QTQT. Its first linear companion need not
stay irreducible, but one factor always persists and suffices.
We use the units of Paths28, so one unit at a fixed start means
w=2/3^(j+1). The seed is p=P(X)/(3J₀), P(X)=X²−X+1.
At each use of a persistent factor we allow a missing mark as
an early charge, and before using an exponent we allow a good
exponent as an early charge. The unqualified term terminal below
means the numerator of a power or mixed step, according to the
actual exponent, with no visibility requirement on its factors.

## QTQT and a persistent factor of the first companion

Write

    q=(p²+1)/(2D),       z=Q₂(T(q)),       C=1+2D.

The only case needed has actual z≡1 modulo three and fourth
test T. Keep the 41 units of Paths28 including q+1 and z+1.
A root α of q+1 gives p²=−C. Let K=ℚ(√−C). This is an
imaginary quadratic field unramified at two, because D≡1
modulo four, so −C≡5 modulo eight. Indeed every odd prime
of D divides a square plus one. The same remains true for
a Q selected by peeling. The seed inversion is

    P(α)=3J₀p,       discriminant −3+12J₀p.                          (2)

At two the roots reduce to zero and one and lift simply over
the unramified completion, since p reduces to one. Choose a
root reducing to one. At three one can choose a conjugate of
p not reducing to one, since the two values are opposite.
Extend to a conjugate of α. Then ν₃(α+1)=1/2 by the seed
identity of [Audit28](Audit28.md). This excludes a cube in
ℚ(α), whose absolute indices at three are powers of two.
Indeed a cube root would reduce to −1 and have distance order
1/6 from −1 by the cube expansion.

Thus the minimal polynomial of α persists on all allowed
subdivisions. The unit branch at two in an unramified completion
excludes squares and negative four times fourth powers for
odd offset b when N is even, and forces any odd subdivision
prime yielding a power to divide b. Only three remains, just
excluded. This is the binomial criterion of Runs27. All
coefficients of the monic integral factor have negligible log
height by fixed-degree factorisation. The factor has degree
four or two, giving a visible prime x of two or one units
unless missing. We will count its terminal mark as well.

### The quartic case

Here x=(q+1)/M for an even positive integer M. The terminal
at x has at least four units, of which at least two count by
seed reflection as in Paths28. Its roots are integral in the
inverse maps at three. They are simple and nonzero since all
critical values before the endpoint are positive real.

At such a root q=Mξ−1 for a nonreal endpoint root ξ. This
excludes q=0, q=−1 and p=0. At two q is one modulo two in
the valuation ring, so it cannot lead to a main mixed or power
root or a main zero thereafter, by [Fork28](Fork28.md).
The remaining comparison is z=−1, requiring T(q)²=−1−2D'
with D' odd. If ξ is a power root it reduces to one, so
(T(q)−1)/2 reduces into 𝔽₂ by substituting q=Mξ−1 and using
the odd denominator of T. In contrast any such square root
U of −1−2D' has (U−1)/2 reducing into 𝔽₄ outside 𝔽₂, since
its reduction solves t²+t=1. Here D'≡1 modulo four. If ξ is
primitive sixth, pure imaginary P(Mξ−1) requires
6−M²−3M=0, impossible as in Paths28.

### The split case

If (2) splits over K then D≡1 modulo three. Otherwise p²=−C
has a simple root reducing to −1 at three, and at that place
(2) has discriminant of odd order one. Thus both conjugate
roots of the selected quadratic f have ν₃(α+1)=1/2.
Write x=f(X)/M with f monic and integral. Both roots of f
reduce to one at two since K is inert there. Thus

    f(X) ≡ (X−1)² mod 2,      M odd,        ν₃(M)=1.

Indeed at the actual even X the value f(X) is odd. At the
actual X≡−1 modulo three the two root distances each have
order 1/2. Also f'(−1) is divisible by three.

The terminal mark of x has at least two units, all counting.
Its roots β are simple and nonzero by the real critical point
and the nonreal endpoint. At three f(β)=Mξ forces β to reduce
to −1 and ν₃(β+1)≥1/2 by factoring f. An order ≥3/2 would
give x(β) within order ≥3/2 of the rational value f(−1)/M,
using the derivative divisibility. This is impossible for a
primitive sixth root or a power root. These are precisely
the bounds needed for cross-start separation in Audit28.

All ordinary marks from q onwards, including q+1 and z+1,
require q integral at two by inversion. This forces p to reduce
to one, hence X to zero or one in the residue field. For a
mixed terminal, f(X)/M could then not reduce outside 𝔽₂.
For a power terminal of degree h, f(X)/M must reduce to one,
so X reduces to zero. Since f is monic with even linear
coefficient and odd constant, the order 1/h of x−1 implies
ν₂(X)=1/(2h). Consequently ν₂(p−1)=1/(2h), giving
ν₂(p²+1)=1/h<1, contrary to integrality of q.

Finally exclude the seed zero P(X)=0. For a power terminal,
at such an X the reduction of f(X)=(X−1)² modulo two is
outside 𝔽₂. For a mixed terminal write the chosen square root
in (2) as r+s√−C, r,s rational. The trace of α is 1+r,
so r is integral, and r≠0 by the nonzero irrational term
in (2). Both conjugates of α reduce to −1 at three, whence
3|r. Since r²−Cs²=−3 the norm of α is (r²+r+2)/2. At
a primitive sixth root X one obtains

    f(X)=−r X + r(r+1)/2.

Equality with M X or M(1−X) would give r=−1 or r=1
respectively. Both are impossible. This completes the extra
two units in QTQT.

## TTQT and TQQT

For TTQT retain the 41 units including the first T output
plus one and the final T input plus one. Add p+1 and use the
visible y=(p+1)/L of [Paths28](Paths28.md). If its exponent
is odd add y+1, otherwise add y^h+1. These give at least two
additional units. All new roots force p one modulo two in
the valuation ring. The main zeros and nonlinear endpoints
are excluded as in Fork28. At the first T output plus one,
P(p) would be negative real. For y=−1 or p=−1 this is
impossible over the reals. For y primitive of order 2h, writing
p=−1+Ly, the quantity (T₊(p)−1)/2 reduces into 𝔽₂.
More directly, compare p with p*=−1+L. Their distance has
nonintegral order ν₂(L)+1/h>1, preserved exactly by the first
T since p+p*−1 is a unit. Thus T₊(p) cannot equal −1.
For the final linear mark the same comparison works through
both T maps and the square Q, since at the Q the sum of the
two inputs has order one. The rational comparison value cannot
differ from −1 by that nonintegral order. Rational side roots
again give positive main outputs.

For TQQT retain 31 units and the final linear mark of eight.
We need four side units. Use p+1 and y as above. For odd
exponent add both y+1 and P(y), giving four in total.
For even exponent use y^h+1 and then a terminal at its visible
output, as in Paths28. This gives at least seven. The only new
comparison is with the final linear mark after two squares.
Write U=T₊(p) and V=Q₂(U). At that linear mark V²=−1−2D',
so (V−1)/2 reduces into 𝔽₄ outside 𝔽₂. Since U²=2E V−1
with E odd, the reduction t of (U−1)/2 satisfies

    t²+t = (E−1)/2 + E (V−1)/2    mod 2.

Thus t is outside 𝔽₄, since t²+t lies in 𝔽₂ for t in 𝔽₄.
At each side root y reduces into 𝔽₄, including y primitive
sixth or a root after a square or higher power step. Hence
substituting p=Ly−1 gives t in 𝔽₄, a contradiction. All
within-side comparisons are those of Paths28.

## TQT followed by either letter

Keep the 31 main units and the four-unit linear mark at
z=Q₂(T₊(p)). Increase the side branch p+1 to eight units.
We use that the agreement at three of a putative inverse root
of distance order ≥3/2 with the actual seed propagates through
any affine step of denominator prime to three, as well as Q
and T. Thus any terminal after such steps contributes in full.
A terminal after a linear step whose denominator is divisible
by three still gives at least half by seed reflection since
the inverse equations remain integral.

Use y=(p+1)/L. At even exponent take the visible Q output
u of h units from y as in Paths28. If u has odd exponent
add both P(u) and u+1. The nonlinear mark gives 2h units
and the other at least h/2. This gives 1+h+2h+h/2≥8.
If u has even exponent, the next Q persists by the affine
prefix proof of Fork28. Continue to its visible prime and
take a terminal, giving at least 1+2+4+8 units. All roots
after a Q on y have y reducing to one at two.

At odd exponent of y count y+1 and P(y) as in Paths28, giving
four units including p+1. If y≡−1 modulo three, continue on
the persistent T₋ at y to a terminal. Its full four units
count by the agreement just noted. Otherwise continue to
u=(y+1)/M with M prime to three. If u is even in exponent,
its Q persists by Fork28. Take a terminal at that output for
at least four more units besides the Q. If u is odd in
exponent, use P(u) and u+1 and follow the latter to a visible
prime v, using [OddChain13](OddChain13.md). Take a terminal
there of at least two units before the possible half loss.
The sum is at least 4+2+1+1=8.

For separation from z+1 use the comparison of Paths28.
Every root in these extensions has y reducing to one at two
after a Q on y or an affine step out of y. Thus (T₊(p)−1)/2
cannot have reduction in 𝔽₄ outside 𝔽₂. The original cases
P(y) and a terminal after T₋ at y are unchanged. Within the
extended side path, earlier zero values map to real inputs.
At P(y)=0 we have |u|=√3/M<1, so a Q output (u^h+1)/(2D)
or a linear output (u+1)/M' has absolute value less than one
and cannot reach a terminal root of unity there. At P(u)=0
likewise |v|<1. Linear marks at a mixed input are separated
from the mixed mark by positivity or its nonreal roots.

## Summation and review

Use the exhaustion of fourth tests in Paths28. Cases with
a higher multiplier already yield at least 47, and the cases
of continued full degree yield at least 63 after peeling or
an early stop. In the four remaining cases the arguments above
give ≥43. At any extra early stop, the missing persistent factor
or good visible prime has rate a power of two times the start
weight, including the split quadratic of QTQT. Thus the same
distinct-rate and missing-mark proof applies. Taking finite
sets of starts, the simultaneous reduced union of their marks
gives R≥43(1−S)+S with early weight S≤Δ+G. This proves (1).

I found no counterexample to the two estimates in Fork28 or
the 41-unit estimate of Paths28. In Fork28 the formula for
the affine critical residue remains valid because the actual
binary input differs from 1/2 by a multiple of three. Its
two-order test uses the odd numerator of the order t in the
zero branch. In the three-group argument k>1 is needed before
deducing A>kn, and is verified there. In Paths28 the fourth
test is counted without irreducibility only when no continuation
depends on it. The comparison at the linear mark after two
squares requires D'≡1 modulo four, which follows from the
actual square cofactor. I reran [fork28.py](fork28.py) and
matched [the three recorded checks](fork28.log). The estimates
remain conditional and do not give finiteness.

For a further finite control I used QTQT with D in {1,5,13,17,29},
J₀ in {1,7,13,19}, second square cofactor in {1,5} and mixed
cofactor in {1,7} times the sign-dependent factor of three.
At q+1 I used x=(q+1)/2 in the quartic case and the monic
quadratic with odd constant divided by three in the split case.
For h=2,4 I multiplied the joint product
p q T(q) z P(z) (z+1) (q+1) by P(x) or x^h+1.
All 320 products were squarefree over the rationals. Eight
of the 160 parameter tuples before the endpoint choice used
the split factor. This is a polynomial test only.
