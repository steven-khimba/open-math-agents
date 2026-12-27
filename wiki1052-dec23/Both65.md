# The two-positive-drop boundary also fails

Suppose x=0 and u=1/2 in Top64. [Boundary65](Boundary65.md)
leaves d=0 and two positive heights b and c=s−1/2 of a and m,
with b+c=1/2. All heights are normalised by H. A small rational
has numerator and denominator of log o(H).

## The two descending expansions

Write A=R/a and B=S/m. Reading the legs backwards gives positive
series with nested denominators the products of successive
multipliers starting at the merge end. Their numerators have
negligible height since P and I do. From

    T I λ r=l C m R+J,         T' r=I T+l C a S

we obtain

    m R−κ a S=E,   κ=T I λ/T',    E=(I² T² λ/T'−J)/(l C).

Both κ and E are small, with κ positive. Thus A−κ B has
absolute value at most 2^(−H/2+o(H)). As in Top64,
gcd(a,m), gcd(a,R) and gcd(m,S) have negligible height.
This uses only the aggregate internal-payment bound and the
downward filling and small-output estimates there, not (8).

All substantial side outputs are on these legs. The combined
mass in multiplier jumps strictly below 1/4 is at most 1/4 by
the cut immediately below 1/4: substantial side payments fill
their targets and vanishing terms to targets above a fixed cut
have negligible total. There is therefore a jump f≥1/4 on one
leg. Call its total mass b_1 and the other leg's b_2. Compare
the series truncated before f to the full other series, including
the proportionality constant. For preceding mass p the difference
has absolute value at most 2^(−(p+f)H+o(H)). It is nonzero
since the other reduced denominator has height b_2>0 and the
two multiplier products have negligible gcd. Separation gives
f≤b_2. Hence f=b_1=b_2=1/4 and p=0.

The full other series is therefore within 2^(−H/4+o(H)) of a
small rational. Two positive limiting jumps on it are impossible
by separation just before the earlier one, as in Boundary65.
Thus both legs have just one jump each. Truncating before them
gives exact expressions

    R=ρ a+δ,       S=σ m+ε,

with small positive rational coefficients. Indeed the post-jump
terms after multiplication by the full denominator have negligible
height. Both prefixes are nonempty because the suppliers into
X fill their outputs asymptotically (height 1 or 1/2 respectively).
Consequently ρ=κ σ by rational separation. Substitution gives

    δ m−κ ε a=E.

Thus a is affine in m with positive small slope.

## The common expansion

Now Q=(l C a m−T')/(P I) is a quadratic in m with small
coefficients, positive leading coefficient and negative constant.
Indeed the constant term is −T'/(P I) regardless of the sign
of E, since the entire affine expression for a is multiplied
by m. It has two distinct roots. The prime power r=(I T+l C a S)/T'
is also quadratic, and

    N+l=(J r+l C S R)/(I P)

has degree at most two. All common multipliers have negligible
height. The positive series F=(N+l)/Q of Boundary65 therefore
equals a small rational α (the quotient of quadratic coefficients)
up to absolute error at most 2^(−H/4+o(H)).

There is a common extra jump f≥1/4 by the same input cut bound
as in Zero65. Let p be its preceding mass. The preceding partial
sum F_0 has reduced denominator of height p by the coprimality
argument in Zero65, and is within 2^(−H/4+o(H)) of α.
If p<1/4 this forces F_0=α and p=0. If p=1/4 then the
prefix itself cannot have two substantial jumps, again by
positive-series separation. It has a single jump of size 1/4.
In either case there is a jump U of weight f≥1/4 with preceding
mass zero (renaming the jump in the second case). Apply
the same estimate to this chosen jump afresh. Its preceding
mass is zero, so its prefix has a small denominator, and its
tail has height at most −1/4. The prefix therefore equals α
by rational separation, including when we renamed the jump.

At its row Y the selected incoming power is divisible by U,
since it has height 3/2 and the same base. Composition up to Y
gives this incoming power as a small rational multiple of r³
plus a small rational constant (zero if Y=X, using D r there).
Thus U divides, after clearing small denominators, both Q(m)
and a polynomial D_Y(m) of degree six. At the positive root
of Q one has a>0, S>0 and r>0 by the formulas above, so
D_Y is strictly positive there. Divide D_Y by Q over the
rationals. The remainder is nonzero of degree at most one,
with small coefficients since the degrees are bounded. After
clearing denominators U divides its value. This value cannot
vanish at m, whose height is 1/4. It has height at most 1/4.
Therefore f=1/4, the remainder is linear and U is exactly a
linear polynomial in m with small coefficients (absorb the
small integer quotient). Dividing Q by that linear polynomial
leaves a small constant divisible by U after clearing small
denominators, necessarily zero. Hence Q/U is also a linear
polynomial in m, with a different root. Here and below polynomial
coefficients can depend on the example, but all their rational
heights are subexponential.

## The second common jump

Since F_0=α for the jump with negligible preceding mass,
(N+l)−α Q is a polynomial of degree at most one in m.
It equals a small positive coefficient times the remaining
composition sum starting with row Y (the coefficient is the
product of preceding multipliers). The remaining extra product
strictly after Y equals Q/U divided by the negligible prefix
product. Thus that remaining sum divided by the remaining
extra product is a small rational plus an error of height at
most −1/4 by linear polynomial division. This positive series
includes the constant term from Y. The separation argument
again excludes two substantial jumps after Y. There must be
one, of height 1/4, say at row Y'. Its extra U' equals Q/U
up to a small rational factor, so U and U' are affine in m
with distinct roots.

The incoming power at Y is a small rational multiple of U⁶,
since both have height 3/2 after taking the sixth power of U
and they share a prime base. At Y' the incoming power has
height 7/4 and is similarly a small rational multiple of (U')⁷.
Composing from Y to just before Y' gives

    (U')⁷ = A_1 U⁷ + B_1

for small positive rationals A_1,B_1. This cannot be a polynomial
identity in m: differentiating would force the two linear
polynomials to share their root. But a nonzero polynomial of
bounded degree and small coefficients cannot vanish at m of
height 1/4. This proves that x=0 and u=1/2 cannot coexist.
