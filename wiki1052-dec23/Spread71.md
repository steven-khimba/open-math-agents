# A uniform spread bound with unrestricted descending multipliers

Assume [Top64](Top64.md) with x=1/2, w=q=0. In [Single66](Single66.md)
the citation to Pair62 for this case required a negligible budget
outside one closing output. That requirement has not been established.
Here is a replacement using both descending paths. For every
long-leg row extra of positive limiting height h,

    h ≤ 23/48.

At least two row extras have height ≥1/64. This is because all
jumps strictly below 1/64 have combined mass at most 1/64 by
Distance66, whereas 1/2−23/48=1/48>1/64.

## Isolating a large input

Suppose h>23/48. Let U denote this extra and put p,s for the
total heights of earlier and later long-leg extras. Thus
e=p+s=1/2−h<1/48. Compose up to its entering payment B and
from there to the merge:

    a₀ B=P₀ y+R₀,      a₁ D=U P₁ B+R₁.

Here a=a₀a₁, P=P₀ U P₁, and P₀,P₁ have heights p,s.
The marked row is on the ascent, so a₁ is small, B has height
1+p and R₁ has upper height s. Small rationals have numerator
and denominator of log o(H).

The same-prime property gives small λ=D/r³ and a ratio
κ=B/U² with small denominator and numerator of upper height
3p+2s. Indeed the signed height of κ is 3p+2s. Define

    ξ³=κ/(λ a₁ P₀³ P₁²),      δ=R₁/a₁.

Then λ r³=λ ξ³ P³+δ. Thus ξ>0 has log o(H), and r/P−ξ
is positive with upper log height s−3/2. All heights below
are logs divided by H, and may be negative for errors.

## Two approximations from below

Put Y=R₀/(a P₀), Z=S/m, and M=l C. Using R/P=aY+aδ/P,
T D=M z R+P K, M a z=T+P Q r and T' r=I T+M a S gives

    Y = T λ r³/[P(T+P Q r)] − K/(T+P Q r) − δ/P,
    Z = (T' r−I T)/(T'+P Q I).

Consequently, for the positive comparison values
Y*=T λ ξ²/Q and Z*=T' ξ/(Q I),

    0<Y*−Y       of upper height s−1/2,
    0<Z*−Z       of upper height −1/2.

Indeed replacing r/P by ξ contributes upper height s−3/2.
The subtracted δ/P has height at least −1/2 and the numerator
subtraction in Z contributes height −1/2. All denominator
corrections lower the values, and ht K≤1/2. Both comparisons
have height zero as I,Q are small.

## Truncate before a quarter jump

Read Y and Z in reverse multiplier order. On each take the
prefix before the first multiplier jump ≥1/4, using the full
series if no such jump exists. Denote the truncations by Y₀,Z₀
and their prefix multiplier heights by l,j. By the output
cut allowance l+j≤1/4. The numerator products of reversed
extras in Y are at most P₀, cancelled by its normalisation.
Those in Z are small. Thus the positive differences Y*−Y₀,
Z*−Z₀ have upper heights −u,−v respectively, where

    u=min(1/4+l,1/2−s),      v=min(1/4+j,1/2).

The denominators of Y₀,Z₀ divide a small factor times P₀
times its prefix product for Y, and the prefix product for Z.

Cubing the two comparisons separately gives

    u ≤ 3l+6p+4s,            v ≤ 3j+3p+2s.                  (1)

For Y the cubed comparison has denominator dividing a small
factor times P₀⁶ P₁⁴, absorbing P₀³ in the cubed truncation.
For Z the corresponding factor is P₀³ P₁². The differences
of cubes are nonzero rationals and have the same log error
as the original differences. Multiplying the comparisons instead
gives

    min(u,v) ≤ l+j+3p+2s,                                 (2)

since Y* Z* is a small rational multiple of ξ³, and the product
difference is again strictly positive.

If l≤3e, then u=1/4+l and (1) implies 1/4≤2l+6e≤12e,
impossible. The same argument for j≤3e gives 1/4≤9e.
Thus l,j>3e. Both u,v are now strictly greater than 1/4+3e
since 1/2−s>1/4+3e. This contradicts (2). The bound follows.
