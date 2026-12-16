# Counting exceptional planes by a quadratic integer

We extend [the two-slot count](lattice-tail.md) to every **0<α<2/7**
without abc, and to **0<α<1/3** assuming three-term abc over ℚ and
ℚ(√D). Only the rank-two estimate needs replacement, with one preliminary
case split below. Neither result decides whether the two gaps can coincide.

Use the notation of lattice-tail.md, in particular H=X^α and E=X^η.
Choose η>0 with 7α+100η<2 in the first case, or 3α+100η<1 in the
conditional case. A class has B≤H²E, L≤BE. The number of b in a class
divided by L bounds its cost relative to X/H up to a constant. The
discarded classes, ranks one and three, and b>H²E are handled as before:
in particular H³E³/X saves a power throughout the new ranges.

## Preliminary restrictions

In rank two the normal (p,h,k) satisfies

    |h| ≪ HL/B^(3/2),   |k| ≪ L,   |p+hλ_D+kλ_b| ≪ L/(XB^(3/2)).

If k=0, h cannot also vanish and quadratic spacing gives XB³ ≪ HL²,
impossible. If h=0, k≠0 and B>E⁴, then |p| ≪ E/√B=o(1), so p=0,
forcing 1≤|k| ≪ L/X=o(1). For B≤E⁴, h=0 would instead imply
|b³p²−k²| ≪ L²/X=o(1), impossible for a nonsquare b. This split avoids
assuming L²=o(X) before the sharper restriction on B is known.

Write t=p+hλ_D. As in the previous argument,

    |t| ≪ L/B^(3/2),   |b³t²−k²| ≪ L²/X,   X ≪ H²L⁴.

The norm inequality uses only k≠0 and b squarefree, b≠D. Consequently

    B ≫ X^(1/4) H^(−1/2) E^(−1),   E/√B=o(1).

Hence p is the nearest integer to −hλ_D, and p≠0 since h≠0 and
|t| ≪ E/√B=o(1)<λ_D. Quadratic spacing gives O(HL²/B³) possibilities for h and
forces B ≪ HE². The previous rational separation estimate still gives
the normalised bound

    O(HE/B² + HB³E³/X).                                       (1)

## Small B without abc

Consider the algebraic integer

    ρ=D⁴(b³t²−k²) = b³(pD²+h√D)²−D⁴k².

We have 0<|ρ| ≪ L²/X and |ρ′| ≪ H²L². Any two distinct such integers
differ in the first embedding by at least a constant times 1/(H²L²),
by taking the norm of their difference. Including zero in the spacing
test shows that at most O(H²L⁴/X) nonzero values are possible.

The coefficient of √D in ρ is the nonzero integer 2D²b³ph. Hence for
a given ρ every possible b³ divides a single nonzero integer of polynomial
size in X. The elementary divisor bound gives at most X^o(1) choices.
For clarity, for any ε>0 bound e+1 by p^(εe) for primes p≥2^(1/ε)
and by C_{p,ε} p^(εe) at the finitely many smaller primes, then multiply.
This gives normalised cost

    ≪ X^o(1) H²L³/X ≤ X^o(1) H²B³E³/X.                         (2)

Use (2) for B≤(X/H)^(1/5). It is at most X^o(1) E³ (H⁷/X²)^(1/5).
For (X/H)^(1/5)<B≤X^(1/5) use (1). Its first term is at most
E (H⁷/X²)^(1/5) and its second is at most E³H/X^(2/5).

## Large B without abc

For each fixed h, hence fixed t, the integer points (b,k) satisfy

    |k−f(b)| ≪ L/X,       f(y)=−t y^(3/2).

Since |k|≥1 and L/X=o(1), on [B,2B] we have

    B^(−2) ≪ |f″(y)| ≪ L/B².

Partition into intervals of length at most W=c(B²/L)^(1/3) for a
sufficiently small fixed c. Any three points at distinct b in one such
interval are collinear. Indeed subtract the tangent line at the left
endpoint from the vertical coordinate in the determinant with rows
(1,b,k). Its absolute value is O(W³L/B²+WL/X), strictly below one by
the choice of c and B ≪ HE². The original determinant is integral.
But three collinear points are impossible. The deviation at the middle
abscissa from the chord of f between the two outer ones is bounded below
by a constant times B^(−2) times the product of the two integer spacings,
by the interpolation remainder. It would be O(L/X)=o(B^(−2)) since
LB² ≪ H³E⁷=o(X). Thus each h supplies O((BL)^(1/3)) possible b.
By the count of h, the normalised cost is

    ≪ HL^(4/3)/B^(8/3) ≤ HE^(4/3)/B^(4/3).                     (3)

For X^(1/5)<B≤X^(3/13) use (1), giving O(E³H/X^(4/13)) or smaller.
For B>X^(3/13) use (3), again saving a power since 2/7<4/13.
Summing the logarithmically many classes proves the unconditional range.

## An alternative under three-term abc

Use abc over the fixed quadratic field with unnormalised multiplicative
height and radical, as in [square-recurrence.md](square-recurrence.md).
Let J=|k|. Then |t| is comparable to J/B^(3/2) by the approximation,
and |t′| is comparable to |h| since t=o(1) and t′=t−2hλ_D. Apply abc
to the nonzero triple with first two entries b³t²,k² and their difference,
clearing denominators by D⁴. Write G for the norm of the ideal common
to the three cleared entries. The primitive radical counts each prime
ideal dividing any of the three principal ideals after division by this
common ideal, with weight its absolute norm, once. The height times G is comparable to
J²B³h² by the two archimedean maxima. The radical times G is at most
a constant times

    B² · (J |h|/B^(3/2)) · J² · (J L/X) B³ h².

Indeed the first two factors bound the cost of b and D²t using their
norms. The third is the cost of k. For the last entry use its full
absolute norm divided by G, since |b³t²−k²| ≪ J L/X by factoring the
difference. Using the full norms of the first entries to estimate their
prime support does not require the entries to be coprime.

The height is polynomially bounded in X. Allowing an E loss in abc,
cancelling G, and using the upper bounds for h,J gives

    X ≪ E B^(1/2) J² |h| L ≪ E H L⁴/B ≤ E⁵ H B³.               (4)

For any two distinct b at fixed h the rational integers k₁²b₂³ and
k₂²b₁³ differ by at least a constant times B/E. Indeed their maximum
is comparable to max(k₁²,k₂²)B³ and the radical of their product is
O(max(k₁²,k₂²)B²). Use the rational abc gap inequality allowing an E
loss. Equality of the integers is excluded by squarefreeness, as in
[LatticeTail.lean](LatticeTail.lean). Thus the fractions k²/b³ at fixed h
are separated by ≫1/(EB⁵), giving at most O(1+E L²B²/X) choices in
the interval of length O(L²/(XB³)). The resulting normalised cost is

    ≪ HE/B² + HE⁴ B²/X
    ≪ E^(13/3) H^(5/3)/X^(2/3) + E⁸ H³/X,

by (4) and B ≪ HE². This gives the conditional range.

## Interpretation

With N the first term, the [consecutive triples](shiu.md) have absolute
gap difference O_ε(N^(5/14+ε)) unconditionally or O_ε(N^(1/3+ε)) with
the additional abc inputs. The error bounds still grow. Neither one
ensures the Pell equation x²−D³a²=2 or tests the required distribution
on that exact orbit.

## Scope of verification

The [Lean checks](LatticeTail.lean) cover the quadratic coefficient
identity, nonzero cube divisibility, norm identity and integer separation.
Run `bash check.sh LatticeTail` to reproduce the [axiom log](LatticeTail.log).
The counting argument is a written proof. [Exact samples](quadratic_check.log)
at α=4/15 and 3/10 can be replayed with `python3 quadratic_check.py`.
They compare two enumeration methods and do not verify an asymptotic.
The two samples at a common X overlap, so their counts must not be added.
