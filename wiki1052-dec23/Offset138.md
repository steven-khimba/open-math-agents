# The unit departure must be late on the long leg

This draft refines [Complement132](Complement132.md) under entropy
equality. It does not improve the 24/29 bound yet. If that share
is attained, the long multiplier mass *before* the physical departure
W below two must be 18/29 and the mass after it zero, in sixteenth
units. The statement concerns limiting heights, so further rows
of negligible multiplier height are allowed.

## Locate W

Assume a long input row reaches 7−h with 0<h<5/13 and e=1+h.
The preliminary eliminations in Complement132 still apply. In the
q≥1 case the estimate 3−5h>1 still forces d<3, and the final bound
2−h−3(3h−1)/2 exceeds one. In the earlier-input case
3h−1/4<1 still holds. The other comparisons are checked in the
[linear replay](offset138.log) under the same physical assumptions.

Thus f≥4 is short, w≥1 and the return y of height 1+v divides I.
All long jumps are at most j+p+w<2 and l≥3−3h>1.
The long multipliers cross below two up to factors of total height
zero. W has height 1+x≥1, so it must occur in the long product a
since otherwise l+1>2. Write g for the whole jump on its row,
u for all multiplier mass after it in forward order. Then

    1+x≤g≤j+p+w,    l−1−x≤8v+w−1.                         (1)

The last inequality uses the actual loss W in Complement132.
We will prove

    l−u−g ≥ 2−j−p−w.                                       (2)

## Truncate before the W row in reverse order

Use [Quarter121](Quarter121.md) and [Spread117](Spread117.md).
Write a=F A where F runs through the W row in forward order.
The retained long series is Y₀=Rₜ/(A P₀), with Rₜ the offset
strictly between this row and the large marked input. The retained
short series before f is Z₀=S₀/(m₀ I). Thus

    R₀=F Rₜ+ρ,     ht ρ≤p+l−u−g.

Indeed the terms through the W row omit its whole multiplier,
and use at most P₀ in extras. The offset ρ is odd by the initial
term. Define integers

    D=A P₀ H−t² Rₜ,    E=D S₀−t(A P₀ K+T Rₜ)m₀ I.

Here A P₀ H=A P₀ Q I(J₀+t R₁/a₁)+A t M m R₀ with J₀ the
integer of Floor75 and a₁ dividing A. By the two-tail estimate
of Quarter121,

    ht |E| ≤ j+p+w−g.

Indeed E scales the comparison by A P₀ m₀ I. The long tail has
height −u−g, the short error has height k−j−f≤−u−g and
the marked-row error is smaller. No strict sign is needed.

## Use the negative departure residue

Since F A M m=t+P Q I, reduction modulo y gives

    F E ≡ t² ρ S₀  (mod y).

Write J W+B=A₂ y for the lower path equation. The integers J,B
are odd with heights v,x+v. The row receiving y lies on the
short ascent after f. In S₀ all earlier terms contain y, hence
S₀≡S' modulo y with S' positive of upper height j+w−1−v.
Indeed S' is the offset from this receiver onwards times the
preceding retained multipliers. Its parity need not be odd.

    B (F/W) E + J t² ρ S' ≡ 0  (mod y).

The two upper heights are j+p+w+l−u−g−1+v and
j+p+w+l−u−g−1. If (2) fails their sum is zero. Hence E<0.
The long error is positive and dominates strictly if u+g<l,
since k−j−f≤−l. Thus u+g=l. Moreover |E|≥1, so equality
of the two magnitudes requires

    l−u−1+v ≤ j+p+w+l−u−g−1,    v≤j+p+w−g.

By (1) this gives l≤j+p+2w−1+7v≤j+1+h+8(w−1).
But l≥2−η+j+2(w−1) with η=3h−1 and 2(w−1)≤η.
Thus 1−h≤4η, impossible for h<5/13. This proves (2)
even when the two truncation errors could initially tie.

## Consequences

Combining (1) and (2) gives

    0≤u+(g−1−x)≤(29h−11)/2.

Indeed the left expression is at most j+p+2w+8v−2,
bounded by j+h+9(w−1)≤h+9η/2 using j+2(w−1)≤η.
At h=11/29 the budget and these inequalities give

    29(p,s,w,q,v)=(9,0,31,0,2),   l=d=k=2,   f=4,   j=0,
    29(g,x,u)=(40,11,0),    l−u−g=18/29.

So at the boundary the entire substantial output of this row
apart from its selected path payment is W. The earlier long
rows must carry the other 18/29. The argument does not exclude
that order or establish finiteness.

Run `uv run --with z3-solver --with sympy python check_offset138.py`.
This tests the linear implications and the residue identity before
physical matching. The earlier analytic reductions, physical
placements and limiting height calculations await independent review.
