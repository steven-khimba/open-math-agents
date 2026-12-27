# A uniform upper bound for a single incoming row extra

For all placements under entropy equality, each row extra
in the three products P,I,Q has limiting height ≤23/48.
Consequently at least two distinct rows carry extras of
height ≥1/64. They may lie on different paths.

Indeed [TwoSided76](TwoSided76.md) gives q≤7/16, and w<1/4
by Exclude68. For P we extend [Spread71](Spread71.md) to
positive short and common inputs. Suppose a row U has height
1/2−e with e<1/48. Use the same composition as in Spread71
with p,s the heights of P₀,P₁. Now e=p+s+w+q.

Set Λ=r³/D and κ=B/U². By the two prime-power comparisons
their denominators are small and their respective heights
are 4w+q and p+2e. Define

    ξ³=Λ κ/(a₁ P₀³ P₁²),    δ=R₁/a₁.

Then r³=ξ³ P³+Λ δ and ξ has height 2w+q. In relative
terms r/P exceeds ξ by an error of upper height s−1−x
after division by ξ, since δ/D has that upper height.

## Normalise both series

Put Y=R₀/(a P₀) and Z=S/(m I). The exact formulas are

    Y=T r³/[Λ P(T+P Q r)]−K/(T+P Q r)−δ/P,
    Z=(T' r−I T)/[I(T'+P Q I)].

Their height-zero comparison values are

    Y*=T ξ²/(Λ Q),       Z*=T' ξ/(Q I²).

The differences Y*−Y and Z*−Z are positive of respective
upper heights s−x and −1/2. Indeed the correction from
replacing r/P by ξ has upper height s−1−x in either
normalised expression. The positive subtractions δ/P and
T/(T'+P Q I) have heights at least −x and exactly −1/2.
The remaining denominator corrections lower the values,
and K has upper height 1/2 while P Q r has height one.

Truncate each reverse series before its first multiplier
jump ≥1/4 or take it in full. As in Spread71 the prefix
masses l,j satisfy l+j≤1/4. The normalisations by P₀,I
bound every term numerator after scaling by one. Thus the
two differences from the comparison values are strictly
positive with upper heights −u,−v, where

    u=min(1/4+l,x−s),      v=min(1/4+j,1/2).

## Three denominator bounds

The two cubes and product of the comparison values are
rational. Apart from small factors their denominators divide

    Λ Q³ P₀⁶ P₁⁴,     Q³ I⁶ P₀³ P₁²,     Q² I² P₀³ P₁²,

respectively, using the numerator of Λ in the first entry.
These already absorb the corresponding powers of P₀ and I
from the truncations. The prefix multipliers add heights
3l, 3j and l+j. Separation from the strictly smaller
truncated cubes and product therefore gives

    u ≤ 3l+4w+4q+6p+4s ≤ 3l+6e,
    v ≤ 3j+3q+6w+3p+2s ≤ 3j+6e,
    min(u,v) ≤ l+j+2q+2w+3p+2s ≤ 1/4+3e.

If l≤3e then u=1/4+l and 1/4≤12e, impossible.
Likewise j>3e. This forces both u,v>1/4+3e, again
impossible. The second-row assertion now follows from the
cut below 1/64 as in Spread71.
