# A return of constant height and an obstruction at two

Assume w=t>x in [Distance66](Distance66.md). Thus t is dyadic,
t/2≤x<t and the short input product I has one row jump of
height t. The following holds at every such scale.

* A physical payment accounting for I up to small factors is
  supplied by a path starting with an output W of height t
  from a row of height at least 2t in the limit. The path has
  negligible total extra and side products in log height.
* W cannot be an output in a or M=l C. Its source must be on
  the short leg or outside the selected two-path configuration.
* The product a₁ of the last t units of long-leg multipliers
  is affine in I over small rationals. A specific polynomial
  of degree 1+1/(2t) must have a positive rational root.

Here small means numerator and denominator of log o(H).

## Crossing the two cuts

The long multipliers below t have total t by Distance66 and
occur in a reversed prefix, stopping immediately before its
first jump ≥t. Call the full prefix product a₁. Each substantial
constituent fills its target and lands below t in the limit.
For good cuts just below t they exhaust the outgoing budget t.
More precisely choose the cuts above the largest limiting
constituent strictly below t, possible by summability. Vanishing
constituents have negligible total as in Distance66.

The marked short extra contains a physical incoming payment R
of height t. Otherwise its constituents and those of P, all
strictly below t, exceed the input allowance t since x>0.
Put I=Iₑ R with Iₑ small and odd. The supplier has height t.

Choose a fixed good lower cut l just below t and a good upper
cut h in (t,2l). Use the band [l,h). Its rows have at most
one substantial outgoing payment to above l by endpoint filling.
Their aggregate other payments are negligible by exhaustion
below l, the small-input bound above l and the binary bound.
Likewise each band row must have a substantial incoming parent
above l. Indeed at most t−x+o(1) enters the band from below l
since P already uses x across that cut. Choose l>t−x and above
the heights of all substantial constituents of P. Two substantial
parents above l are impossible since h<2l. Thus the aggregate
unselected input in the band is at most t−x+o(1).

Trace R backwards through the band by [Physical65](Physical65.md).
Since l>t−x the trace reaches an entering edge W. Its height
is at least l−o(1) by endpoint filling for a substantial payment
from above h (the chosen parents are uniformly substantial
since l>t−x). In forward order the aggregate multipliers have
negligible height, so W has upper height t. Take l up to t and
h up to 2t diagonally, choosing examples sufficiently late for
each fixed pair. Thus W has height t and the path has negligible
aggregate extra inputs by telescoping. Its source is above h.
The path has at least one exterior row, the supplier of R.
Compose to obtain

    m_* R = i_* W + B,

with m_* even, i_* and B odd, all positive small integers.
In particular I=μ W+ν with μ=Iₑ i_*/m_* and ν=Iₑ B/m_*.
The reduced denominator of ν is even.

## A second affine relation

Contract the rows above h. Its outgoing and incoming products
are W L and R N, both of height 2t. Here L/a₁ is a small
rational because the substantial factors of a₁ all leave this
core (their sources are selected rows and their targets below t).
All further factors in L have negligible total, by the cut
budget. The defect T₀=W L−R N is positive odd and small by
[Layers64](Layers64.md). Adding the traced path gives the
positive odd small defect T₁=m_* L−i_* N by the same abundance
calculation: both new products have height t, and all included
rows have height at least t−o(1). Eliminate W to obtain

    T₁ R=i_* T₀+B L.

Consequently I=γ a₁+β with γ=Iₑ B(L/a₁)/T₁ positive small
and β=Iₑ i_* T₀/T₁ a positive small ratio of odd integers.

## The two constants behave differently

At the marked row write U for its extra and D for the entering
selected payment (local notation). The preceding ascent has
negligible extras and multipliers, so D has height 1/2.
With n=1/(2t), D/Uⁿ is a small ratio of odd integers since
both are powers of the same prime. Composing from this row to
the merge as in [Parity67](Parity67.md) gives

    m₁ r = λ I^{n+1}+S₁,

where m₁ is even and small, λ is a small positive ratio of
odd integers and S₁ is small and odd. Thus the polynomial

    F(y)=T' λ y^{n+1}−m₁ T y+T' S₁

satisfies F(I)=m₁ M a S by Theta64. Since a₁ divides a,
F(β)=0: after clearing small denominators its numerator is
divisible by a₁ of height t. If W divides M a then likewise
F(ν)=0. This last equality is impossible. Clearing the odd
denominator of λ gives an integer polynomial of odd leading
coefficient, so the rational root theorem disallows an even
denominator. This rules out both proposed origins.

The argument leaves W in m or on an exterior row above the band.
It uses only the dyadic branch w>x, without needing a bound on
the number of larger jumps.

## The short output budget is at least 2t

Take the upper cut h tending to 2t as above. Its outgoing
budget 2t is used by a₁ and W. Thus apart from a₁ and W
every substantial physical side payment of the selected rows
has weight at least 2t. In particular b≥3t since there is
a further long jump and W cannot lie on the long leg.
By d≤2t from Summary65, d is either zero or 2t.

Since c≥t, a value c<2t would require W to occur in m,
with all other multipliers there small in aggregate. We now
exclude that possibility. The same proof excludes c=2t
with W in m, since no second payment of size t is available.

Let y be an indeterminate. In the short-leg expansion of S
replace the marked extra U by y/(I/U) and the side factor W
by (m_* y/Iₑ−B)/i_*. All other extras and multiplier factors
are small. This gives a polynomial G(y) of degree at most two,
with small coefficients and odd denominators. At the physical
argument G(I)=S. In the expansion every multiplier remains
even coefficientwise after the substitution, since W is an
odd factor and the original row multiplier is even. The first
term of S includes U because the marked row is not initial.
Hence G(y) reduces to y modulo two.

After clearing small odd denominators, F reduces to
y^{n+1}+1, monic modulo two. The integer resultant of F and G
is odd: reducing G to degree one does not change this calculation
since F retains its full degree and is monic modulo two.
The resultant has log o(H) by fixed degrees and small coefficients.
But S divides both cleared evaluations at I, hence divides
the resultant by the Sylvester identity. This contradicts
ht S=c+t>0.

Therefore

    b≥3t,    c≥2t,    d in {0,2t}.

If W belongs to m then c≥3t. If W is exterior then all
substantial selected side payments apart from the reversed
prefix are at least 2t. In either case these larger payments
have total 1/2−t if W is exterior and 1/2−2t otherwise.
