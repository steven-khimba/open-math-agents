# Two reductions on the long multipliers

Under the entropy-equality draft every incoming row extra has
height at most 40/89 in original units. The complementary
mass is therefore at least 9/178, exceeding one tenth of the
total input mass 1/2.

Use sixteenth units. Suppose a long row extra U has height
8−e with e<72/89. Use the notation of Spread117 and Conic118.
The other rows on the short and common paths already have
individual bounds 4 and 6 by Distance66 and Return93.

## Previous inequalities and the location of the quarter

Write l,j for the long and short multiplier masses before the
first reverse jumps ≥4, taking the full list if absent. Put

    C=3p+2s+2w+2q,    B₀=3p+2s+6w+3q,    e=p+s+w+q.

The derivations of Spread117 (1) and Conic118 (2) apply
unchanged. They require 8−e>4+3e, w+q>0 and the stated
large marked input, all valid here. In particular 9e<8
excludes both the second branch of Conic118 (2) and k≤q,
so k≤d and

    4p+s+5w+2q+3d ≥ 8.                                    (A)

Thus d>1. Exactly one leg has a jump ≥4, since both full
series together would contradict the product inequality of
Spread117, and two such jumps would exceed the budget. Hence

    −l−j−d ≥ −4.                                          (B)

When the jump is long the short series is full and its
accuracy is 8. Thus the product comparison must use the
long truncation error at 4+l, as x−s≥8−e>4+C. The long
cube comparison applies to this same error bound. When
the jump is short use the full long accuracy x−s and
the truncated short cube instead. Consequently

    long:   2l+2C ≥ 4,     j+C ≥ 4,                       (C)
    short:  2j+B₀ ≥ 4,     l+C ≥ 4.                       (D)

## An upper bound for the full long product

Let b be the height of the full long multiplier a. In the
two identities M a m=T'+P Q I and T' r=I T+M a S reduce
modulo M a. Apply these reductions directly after multiplying

    r³=Λ(κ P³/L+δ)

by L (T')³ Q³ I³. Up to small denominators M a divides

    L Q³ I⁶ T³ + Λ κ (T')⁶ − Λ L (T')³ Q³ I³ δ.

The first two terms have height 3p+2s+6w+3q. The subtracted
term is strictly larger by s+w+q>0 since δ has height s.
All denominators are small by the same-prime comparisons.
Therefore

    b+d ≤ V=3p+3s+7w+4q.                                 (E)

This estimate does not require any coprimality with M a.

## A positive rational with small denominator

Suppose now that the quarter is short, so b=l. Keep E,Y,
Ybar,Y*,ξ from Spread117. The product of E*=I(K+T Y*)/ξ
with T κ/(Q L)=ξ Y* equals I(K+T Y*)Y*. Form

    N=a² Q L [E T κ/(Q L) − I(K+T Y)Y].

Its denominator is small, since E=J+T' R/a, Y=R₀/(a P₀)
and L=a₁ P₀³ P₁². It is positive with height

    n=2l+3p+3s+2w+2q+k−8.                                 (F)

In detail the difference I[(K+T Y*)Y*−(K+T Y)Y] is positive
of height w+k+s−x since Y*−Y has height s−x, dominated
by δ/P. Meanwhile (E*−E) ξ Y* has upper height w+k−16:
use the relative error s−16−x in X and the error k−16
in Ybar. This is strictly smaller. Scaling gives (F).
Thus n≥0 and, by (B), n≤3e−d<2.

If l>2 there is a long multiplier jump g≥2. Use the physical
long multiplier product A through this row in forward order,
of height h≥g. The row precedes U, since it is on the descent.
Modulo A both a² E and a² Y vanish up to the denominators
already cleared in N. More explicitly

    N ≡ − I Q T a₁ P₀ P₁² R₀²      modulo A.

In R₀ only terms up to and including the g row remain modulo
A. Their positive sum ρ has upper height p+h−g, as these
terms omit the multiplier of that row and use at most P₀
in extras. Thus A divides N+I Q T a₁ P₀ P₁² ρ² up to small
denominators. This sum is positive and n<2≤h. Consequently

    h ≤ e+2p+s+2h−2g,    hence   l+e+2p+s ≥ 4.              (G)

## Linear certificates

For clarity each row below is used with the variables on the
left and a constant lower bound on the right. Use (E) as
V−l−d≥4 in the long placement and V−l−d≥0 in the short one.
Use (F) as 2l+3p+3s+2w+2q+d≥8 by k≤d.

* Long quarter. Add twice (A), twice (E), four times (B),
  three times the first inequality of (C) and four times
  the second. This gives 36≤44e−12q−16s, impossible.
* Short quarter with l≤2. Add three times (B), three times
  (F), the first inequality of (D) and three times −l≥−2.
  This gives 10≤12e−j−3q−s, impossible.
* Short quarter with l>2. Add five times (A), once (E),
  fourteen times (B), seven times the first inequality of
  (D) and fifteen times (G). This gives 72≤89e−39q−37s, impossible.

All combinations use nonnegative masses to round coefficients
up. Dividing 8−72/89 by sixteen proves the bound. These
reductions concern the entropy-equality branch only.
