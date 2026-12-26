# Rigidity at the quarter endpoint

In the single-child setting of [DigitStripBound](DigitStripBound.md)
suppose

    Z R = V(2^a+1),      q=b·2^t−1 divides Z+1,
    log₂(bV)=o(a),       t/a → 1/4.

**Then log₂ Z/a → 1/2.** Furthermore if q is prime, every other
prime q' dividing Z+1 with log₂(odd part of q'+1)=o(a) satisfies
log₂ q'=o(a). In particular a quarter-sized child of a unitary
perfect number at log₂ n=3a+o(a) forces its seed to have half the
binary height and to have no other positive limiting child share.
The endpoint itself remains open. This draft uses the minimal
relation argument in DigitStripBound and needs independent review.

## The triangle and ramification

Extract a limit z for log₂ Z/a. Suppose z≠1/2. Then 1/4>z(1−z)
and the one-variable argument in DigitStripBound gives the following
data over its small rational sequence field K. Put T=2^floor(a/4),
2^a=uT⁴ and b·2^t=vT, fixing a modulo 4. In coordinates T,W the
minimal relation P(T,Z)=0 is monic of degree m in W. Set n=4mz,
a positive integer. Its support is in the triangle

    i/n + j/m ≤ 1,      i,j ≥ 0,

and the constant coefficient P(T,0) has degree n and roots among
the four roots α of uT⁴+1. Write s_α for their multiplicities,
including zeroes. The order of P at (α,0) is s_α and its order
at (1/v,−1) is m.

We may work on actual complex curves with real coefficients in the
sequence. Indeed K is relatively algebraically closed in the ambient
field of rational sequences. A rational root of a fixed polynomial
over K has small height by clearing denominators and applying the
rational root theorem. Hence the function field K(T,Z) has no new
algebraic constants and in characteristic zero the curve is
geometrically integral. Absolute irreducibility persists on an
ultrafilter-large set of specialisations. To see this directly, a
factorisation over the complex numbers along the ultrafilter would
give one of fixed degrees over the ultraproduct of those fields,
contradicting absolute irreducibility. The support, multiplicities
and the positive point (T,Z) likewise persist. We may assume this
point smooth since P_W(T,Z) is nonzero in the sequence field by
separability.

Write g for the genus of the smooth completion and r for the number
of geometric points above infinity. Then r≥1 and

    2g + r + Σ_α (s_α−m/2)² ≤ 2.                         (1)

For details let Δ(T) be the discriminant in W. Its degree is at
most n(m−1), since every root is O(|T|^(n/m)) near infinity by
the triangle and monicity. At a finite point of the T-line the
order of Δ is at least the ramification contribution Σ(e−1)
over that point. Indeed each cycle of e Puiseux branches has
pairwise differences of order at least 1/e. At α we can add
s_α(s_α−1) to this lower bound. The local discriminant argument
below allows vertical tangents.

For a finite fibre write A for the completed local plane curve
ring at a point and B for its normalisation. The extra discriminant
order beyond ramification is twice the length of B/A, by the
change-of-basis determinant in the trace pairing over the complete
local base. The normalised branches have discriminant orders e−1
by a local parameter with T−α=x^e. At any point of multiplicity s
the length is at least s(s−1)/2. Indeed choose a generic linear
coordinate x through the point and complementary coordinate y,
so y/x is regular on every normalised branch. The local ring is
free over the formal series ring in x with basis 1,y,…,y^(s−1)
by Weierstrass preparation. Replacing those basis elements by
1,y/x,…,(y/x)^(s−1) gives a submodule of B adding length
1+…+(s−1). This proves the claimed extra term without a tangency
assumption. At the distinct point (1/v,−1) we likewise gain
m(m−1).

The ramification contribution over infinity is exactly m−r,
since the ramification indices there sum to m. Applying
[Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B)
to the degree-m projection to T gives

    2g−2 ≤ −2m + n(m−1) − Σ s_α(s_α−1) − m(m−1)
                 + m − r.

Using Σ s_α=n gives (1).

The roots α come in two nonreal conjugate pairs, so n is even.
If m is even, the sum of squares is even by conjugation, so (1)
forces every s_α=m/2 and n=2m, contrary to z≠1/2. If m is odd the sum of squares is at least one, so g=0
and there is exactly one point over infinity. The smooth real
curve has a real point and hence is a projective line over the
reals. Removing its unique point over infinity leaves a connected
real line. The function W has no finite real zero since P(T,0)
has none, so its sign is constant there. Yet the positive sampled
point has W>0 and the fibre T=1/v has a real branch since the
degree m is odd and nonreal points occur in conjugate pairs.
Every branch there has W=−1 by monicity and the order m. This
contradiction proves the half-height assertion.

## A quadratic equation with small coefficients

Return to ordinary integers, setting

    Y=b·2^t,    C=2^(a−4t)/b⁴,    B=1+C,
    U=(Z+1)/q,    W=((R/V)+B)/q.

Both C and B have rational height 2^o(a), where height is the
maximum of the absolute numerator and denominator. So does the
denominator of W, since modulo q the equation ZR/V=CY⁴+1
gives R/V≡−B after clearing denominators. Expanding the identity
(qU−1)(qW−B)=CY⁴+1 gives

    H=UW−C(q²+4q+6),       qH=BU+W+4C.

Thus H is positive with small denominator by the first formula
and size 2^o(a) by the second and the half-height assertion.
The pair BU,W has discriminant

    (BU−W)² = (qH−4C)² − 4B[C(q²+4q+6)+H].                      (2)

This is the remaining moving quadratic equation. In particular

    UW=H+C(Y²+2Y+3).

Any other prime q' as in the statement divides U. If its log
were comparable to a, clearing the denominators of C,H,W would
give a positive sum of three powers of two with positive integral
coefficients of log o(a) divisible by q'. This is impossible by
the circular-gap argument of [TwinStrip](TwinStrip.md). Explicitly
write q'=b'·2^s−1, rotate the three exponents modulo s by a common
nonnegative shift below s so they fit in [0,2s/3], and use
2^s≡1/b' modulo q'. A bounded power of b' clears the resulting
denominators since s is comparable to a. The positive integer
obtained is then smaller than q'.

For unitary perfect numbers the seed's odd output to other seeds
and all extra inputs have log o(a) by [GlobalResonance](GlobalResonance.md).
Its binary output is bounded by the order obstruction there.
Since its height is a/2+o(a), after the quarter-sized child the
remaining a/4+o(a) bits of its output must therefore be spread
among individually sublinear outside children. The calculation
does not exclude such spreading.
