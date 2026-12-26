# A test at five for a negative mixed step after a positive one

Use the notation of [Runs27](Runs27.md). Consider the suffix

    T₊=P/J,       Q_h=(X^h+1)/(2D),       T₋=P/(3K),
    tested X^H+1,

where h,H≥2 are powers of two. Use the actual cofactors, so
J,K are odd and all their prime factors are one modulo three.
In particular 5∤JK. The inverse of the displayed T₊ has
**full degree** unless H=2 and one of the following holds.

* h=2 and e=ν₅(9+16J²) is even with 2≤e≤ν₅(D). In
  particular 25|D and J≡±1 modulo 25.
* h=2, J≡±2, K≡±2 and D≡2 or 4 modulo five.
* h=4, K≡±2 modulo five, D≡2 modulo 25, J⁴≡1 modulo
  25 and ν₅(1+16K²) even and at least four.

In both the second and third alternatives a further requirement is

    ν₅((4D²−2D+1)²+144K² D⁴) positive and even.                    (1)

These tests leave some local possibilities. In particular a
multiple residual root may give a larger residue field, which
must be considered before using a nonsquare in the prime field.

The local argument is independent of the height inputs.
For the word consisting of the binary seed followed by the
displayed suffix, outside these exceptions the full numerator is irreducible
on all allowed subdivisions. Indeed all other inversions use
[Runs27](Runs27.md). The seed critical output agrees through
the displayed maps, and the final critical input for the T₋
test is a unit. The same holds for any earlier prefix for which
the critical values are integral and agree by the input of T₋.
The statement about the displayed T₊ itself needs no such
earlier-prefix condition.

## Excluding higher final powers

The displayed T₋ inversion has full degree by the power-endpoint
test of Runs27, and the Q_h inversion by its dyadic argument.
The full norm test for T₊ uses the positive rational number

    C = T₋(Q_h(3/(4J))).

It would require C^H+1 to be a rational square. Indeed the
norm down to the final cyclotomic field is a nonzero rational
multiple of C−ζ and the final degree H is even. For H≥4 this
is impossible by the same fourth-power descent used in
[Thirds13](Thirds13.md#a-quadratic-starting-polynomial), applied
after clearing the denominator of C.

## Three square tests modulo five

Now H=2. Put i²=−1 and invert by

    z²=−3+12Ki,       Y=(1+z)/2,        r^h=D(1+z)−1.

Both choices of i, both z and all h roots are available globally
by the preceding full degrees. If the T₊ inversion splits then
4Jr−3 is a square. Taking its successive norms also makes

    X−Bz,      X²−B²(−3+12Ki)

squares in the corresponding lower fields, where

    A=3^h+(4J)^h,       B=D(4J)^h,       X=A−B.

These are integral elements. For a test in 𝔽₅ at any given stage
we use a simple lift to ℚ₅ through that stage, so that a square
must reduce to a square in the prime field. The global degree
calculations allow any of these local embeddings. In particular
the simple lifts of both i are available. For z and r use only
nonzero roots for now. A zero z need not lift into ℚ₅.

The following replay uses just simple roots in these tests.
When h≥4 the powers on 𝔽₅ may all be computed with h=4.

```python
from itertools import product
def sq(x): return x%5 in (0,1,4)
def allowed(j,d,k,h):
    B=d*(4*j)**h
    X=3**h+(4*j)**h-B
    for i in (2,3):
        t=(-3+12*k*i)%5
        if not sq(X*X-B*B*t): return False
        for z in range(1,5):
            if (z*z-t)%5: continue
            if not sq(X-B*z): return False
            for r in range(1,5):
                if (r**h-d*(1+z)+1)%5: continue
                if not sq(4*j*r-3): return False
    return True
for h in (2,4):
    print(h,[(j,d,k) for j,d,k in product(range(1,5),range(5),range(1,5))
             if allowed(j,d,k,h)])
```

For h=2 the surviving triples (J,D,K) modulo five are

    (±1,0,any nonzero),       (±2,2 or 4,±2).

For h≥4 the survivors are (any nonzero,2,±2).

## When D vanishes modulo five

Here h=2. Put e=ν₅(A), l=ν₅(B). Both are positive by the
replay. Write t=min(e,l). At the two i the pair of residues
of z² is either {1,3} or {0,4}. In particular one i gives
two opposite nonzero simple roots z in ℚ₅. At least one of
these has (X−Bz)/5^t a unit because A/5^t and B/5^t do not
both vanish. Thus t is even. If l<e and z² reduces to 4,
the two unit residues after division are proportional to 3
and 4 with the same multiplier, which cannot both be squares.
If l<e and the pair is {1,3}, use the norm at z²≡3. After
division by 5^(2t) its residue is a nonzero square times
1−3, a nonsquare. Thus e≤l. This proves the first alternative
since 9+16J²≡0 modulo 25 forces J≡±1 there.

## When K is ±2 and D is 2 or 4 modulo five

The two residues of z² are 4 and 0. Above 4 take the simple
root z reducing to 2 for D≡2 or to 3 for D≡4. Then
b=D(1+z)−1 vanishes modulo five. Its order equals the
valuation in (1). Indeed the other sign of z gives a unit,
and taking the norm over both i gives the integer in (1),
with the branch at z²≡0 contributing a unit too.

An odd order for b would make adjoining r with r^h=b totally
ramified over ℚ₅ since h is a power of two. The square 4Jr−3
would then reduce to the nonsquare −3 in 𝔽₅. This proves (1).

Suppose now h≥4, so D≡2. At the other i, z reduces to zero
and r^h reduces to one. If the residue field upon adjoining
z is 𝔽₅, all four nonzero residues r lift simply there, and
one gives a nonsquare 4Jr−3. Consequently the quadratic
extension is unramified with residue field 𝔽₂₅. In particular
ν₅(1+16K²)=2ν₅(z) is positive and even by taking the norm
of z² over both i. If h≥8 take a primitive eighth root η
in that residue field. Both choices η²=±2 occur and lift to
solutions of r^h=b. Since η^5=−η, the residue norm of
4Jη−3 is 9−16J²η², a nonsquare in 𝔽₅ for one choice.
This rules out all h≥8.

For h=4 the square X−Bz has positive order since X≡0.
The order is exactly min(ν₅(X),ν₅(z)), as the leading
residue of z after division by its power of five lies outside
the prime field, and B is a unit. The order must therefore
be at least two. Thus 25|X and ν₅(1+16K²)≥4. At the i
with z²≡0 we have 12Ki≡3 modulo 25, so at the opposite
i the value of z² is −6 modulo 25. Equation (1) then
requires

    (D−1)²+6D² ≡ 0 modulo 25.

The unique solution reducing to 2 is 2 modulo 25 by simple
lifting. Since X=3⁴+(1−D)(4J)⁴ and 3⁴≡4⁴ modulo 25,
this gives J⁴≡1 modulo 25 as claimed.

## Audit of Descent29

I found no gap in [Descent29](Descent29.md). The first
descent has x odd, so k=1 is impossible before the boundary.
The divisibility by three in B' uses mn≡−1, which follows
from D≡1. The descent preserves the odd and even parities of
A and B without needing to preserve squareness. The trace
obstruction only uses the original B being a square and a
multiple of four. In particular when j is even, the first
odd-index trace divided by two is 3 modulo four, and its
odd prime of odd valuation cannot divide the remaining
factors by the two trace identities. I reran
[descent29.py](descent29.py) and matched the
[recorded checks](descent29.log), including 4,848 recurrence
comparisons and 213,260 factor pairs. The local tests above
do not establish full degree in the remaining classes.
