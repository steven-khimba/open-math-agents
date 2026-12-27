# Equal inputs require infinitely many long-leg jumps with no last one

Assume [Top64](Top64.md) and x=w=t>0. Then t is dyadic:
otherwise the next strictly larger dyadic threshold ≤1/4 is
less than 2t, contradicting the small-jump allowance for P,I.
Here t<1/4 by [Exclude68](Exclude68.md), so t≤1/8.
Write n=1/(2t), M=l C. Small rationals have numerator and
denominator of log o(H); all heights are in H units.

## The cut just below 2t

Take the core of rows above good cuts approaching 2t from below,
as in [Layers64](Layers64.md). Its incoming weight is 2t. All
substantial constituents of P and I fill their exterior sources
and come from heights at most t. They use this entire budget.
Thus its physical incoming product is P I up to small factors,
where factors present in only one product have negligible total.

There is no physical core output of limiting size strictly
between t and 2t. To see this use [Distance66](Distance66.md).
Since d≤2t≤q by Summary65, k≤q and b≥2t. In reverse long
order the first multiplier jump f≥t exists, since the total
smaller mass is at most t. If f>t its preceding mass p is at
least t by the parity truncation there: the error T' R/a−j
has upper height −t, and the tail upper height t−p−f<−p.
The truncation is nonempty since the terminal multiplier is
negligible. Thus if f>t, the preceding smaller jumps already
send mass t below the core cut. If f=t, its own constituents
send mass t below the cut. In either case the long leg sends
at least t there in payments of individual size at most t.
The remaining budget is at most t, proving the assertion.

## One matched path

The exterior path of Layers64 at scale t starts with a core
output W and returns with a physical payment R*. Both have
height at least t, hence exactly t by the preceding bounds.
Its total extra and side products are small. The return R*
accounts for either P or I up to a small odd factor. Write the
core products W L and R* N. The other input product (I or P)
equals N times a small positive ratio of odd integers. Write

    T₀=W L−R* N,    m_* R*=i_* W+B,    T₁=m_* L−i_* N.

The defects are small positive odd integers by Layers64.
The path has at least one exterior row, so m_* is even and
i_*, B are odd, positive and small. In particular

    T₁ R*=i_* T₀+B L,      T₁ W=m_* T₀+B N.                (1)

All four of R*,N,W,L are affine functions of any one of them
with small rational coefficients and nonzero slope. In particular
at W=0, R*=B/m_*>0 and N=−m_* T₀/B<0. At L=0,
R*=i_* T₀/T₁>0 and N=−T₁/i_*<0. These evaluations stand for
congruences modulo W or L with small denominators retained.

Either W divides a, or L divides a up to small factors. Indeed
if W is not sent by the long leg then all the long output
weight ≥t crossing the cut is in L of height t. If W is
sent by the long leg it is a physical side payment in a.

## Which leg receives the return?

Put E=r²/D, a power of the merge prime of height t. The
common-prime property gives a positive small rational λ with

    r=λ E^{n+1},   D=λ² E^{2n+1},   D^{n+1}=λ r^{2n+1}.    (2)

If R* accounts for P, the marked long row has extra U of
height t and selected input of height 1 on the same base.
Their ratio after raising U to power 2n is small. Composing
from that row to the end as in Cube66 gives

    D=α P^{2n+1}+δ

with positive small rational coefficients. Reduce modulo W
or L, choosing the one dividing a up to small factors. Since
T' r=I T+M a S, the value of r reduces to I T/T'. At the
corresponding zero in (1), P is positive and I negative.
Equation (2) would equate a positive small rational with a
negative one modulo a number of height t. This is impossible.

Thus R* accounts for I. By the same composition on the short
leg,

    r=α I^{n+1}+δ,       I=γ P+β,

with positive small rationals α,δ,γ,β. Positivity of β follows
by evaluating at N=0 in (1). Moreover W cannot divide a or M:
at W=0 the rational I has even reduced denominator, contradicting
the odd-leading-coefficient argument for F in [Origin69](Origin69.md).
The polynomial argument uses only the single short jump, its
matched path, and the identity T'r=IT+M a S. Hence the long leg
accounts for L up to small factors.

## No last positive long input

We now have D^{n+1}=G(P) with

    G(y)=λ [α(γ y+β)^{n+1}+δ]^{2n+1}.

Both G(0) and G'(0) are positive small rationals. Suppose a
long row extra U of positive height is followed by no other
positive limiting extra. All later extras have negligible total
by the small-input bound. Its selected entering payment is
divisible by U, since it has height at least 1 and the same
base as U of height at most t. All multipliers from this row
on have negligible total by ascent. Thus composition gives

    D=δ₀+U² H₀

for a positive small rational δ₀ and H₀ of small denominator.
Reducing the polynomial identity modulo U forces δ₀^{n+1}=G(0)
exactly by separation. Reducing again modulo U² forces
G'(0) P/U to be divisible by U up to small denominators.
But P/U is coprime to U since the remaining extra factors
belong to distinct rows on other prime bases. The nonzero
small coefficient and the small clearing factors cannot supply
U. This contradiction proves the assertion.

This leaves a long ascent with infinitely many positive limiting
jumps and no last one. [Lift70](Lift70.md) treats the entire
branch without needing this last-jump argument.
