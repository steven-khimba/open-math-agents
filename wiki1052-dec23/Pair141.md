# Two common prefixes and a second use of the departure

**Conditional draft.** Under the entropy-equality hypotheses and the
earlier physical path reductions, the largest incoming share is at
most **89/108**, or **89/216** in original height units. This
excludes the 33/40 boundary of [Square140](Square140.md). The two
new arguments address different placements of the unit return.

Use sixteenth units. Suppose a row reaches 7−h, with 2/5≤h<11/27.
The previous bound covers smaller h. Keep the preliminary reductions
of [Complement132](Complement132.md) through the short placement
with w or q reaching one. In particular Common130 needs h<1/2,
the comparisons use 5(1+h)<8, the earlier-input tests still have
(4−5h)/3>h and 3h−1/4<1, and 2h<1 suffices for the long placement.
The linear checks repeat those comparisons. We do not assume d<3
in the common-input case or the final separation of Square140.

## Common input, q≥1

As in Complement132, every long jump is at most j+p+w≤2h<1,
so l≤1. Since l≥2−3h>1/2, a long jump reaches half and
j+p+w≥1/2. Then l+d>2 forces a common jump reaching two.
Since l+d−4w−2q>1 and every common jump is at most 4w+2q
by [Conic118](Conic118.md), another must reach one by the cut
below one. In particular d≥3. The budget now gives

    d<3.04,   w<1/30,   q<1.05,   4w+2q<2.2,
    8−l−d−j−4<0.05,   l+j>0.95,   j<1,   d+l+j>3.95.

The jump reaching two occurs first in forward order. Otherwise
let m≥1 be the common multiplier mass preceding it. With K the
common offset, truncate K through this jump, keeping terms through
the jump and discarding later multiples of the prefix. Its upper
height is max(m,q), since common inputs precede multiplier drops
by the peak division in [Top64](Top64.md). The positive prefix
divisibility of Conic118 gives

    m+2 ≤ 4w+q+max(m,q),

impossible for m≥1 in this range. This uses the splitting row's
term in K if the jump is at the splitter.

Write V,W for the physical departures at four and two, and y for
the return at two, which divides Q. The departure at eight lies
on the short f row since no other jump reaches four. All remaining
substantial payments cross below four. The spare capacity at four
is at most 4−l−d−j<0.05, so V belongs to the first common jump.
Its height lies in [2,2.04]. After removing V, the remaining
substantial payments cross below two, leaving spare capacity at
most 2+2.04−l−d−j<0.09. Hence W belongs to the second common
jump. This uses endpoint filling and simultaneous cuts of Layers64
as in Four128. The unused part of each common jump is at most
0.04, and ht W≤1.04.

Let M₁ be the multiplier product through the first common jump,
M₂ the subsequent product through the second. Write K₁ and
K₁+M₁D for K truncated at those rows. Clearing the small
denominator of Λ in Conic118 gives positive integers A,B with
ht A=4w+q, ht B≤4w+q and Q dividing B, and positive integers
H₁,H₂ satisfying

    M₁ H₁=A K₁+B,   M₁ M₂ H₂=A(K₁+M₁D)+B.

Indeed use A=num(Λ)t⁴ and B=den(Λ) Q (I T)⁴. By the prefix
bounds, ht H₁≤4w+2q−2<0.2 and ht H₂≤4w+q−1<0.2.
The second estimate uses preceding mass ≥2>q. Eliminating A gives

    M₂ H₂ K₁+B D=H₁(K₁+M₁ D).                              (1)

Modulo y, replace K₁ by the terms from the receiver of y onwards.
All earlier terms contain y. This leaves a positive integer of
upper height 0.09 since the receiver precedes or is on the first
drop, the preceding multipliers have mass at most 0.04 and
the remaining extras at most 0.05. The same bound holds for D.
The receiver is on the common ascent or at the peak, since the
merge extra is negligible and y is a substantial input.

Now M₁ has a positive residue and M₂ a negative one. Specifically
T'₄ V≡m₄ T₄ modulo y by the second path identity of Layers64,
since y enters the core at four separately from its selected return.
Also J W≡−B₂ by the lower path equation. The factors T'₄,T₄
have height zero, ht m₄≤0.04, ht J≤0.05 and ht B₂≤0.09.
The other factors M₁/V and M₂/W have heights at most 0.04.
Multiply (1) by T'₄ J and drop the term containing B. The two
sides have opposite signs after replacement, and all resulting
terms have upper height at most 0.2+0.09+0.09+0.04+0.05<1.
Their difference cannot be divisible by y. No modular division
is used.

## Short input, w≥1

Use the notation of Square140 through its formula (3). The
preliminary argument remains valid. In particular ε≥2v, and
g>3p+2s+q still follows since 2−3h−3η>0. Thus the positive
long tail dominates and Z>0. Define the positive integer

    H=Δ(G² Π + D₀ Z²)/R.

Its upper height is max(π+2τ,p+2s+q+2(ε−α))−σ. Instead
of stopping at R, use F=W R in Square140 (2). Substituting
Gρ=Z+λ B R before dividing both sides of the divisibility by R
gives

    W divides H+Δ D₀ λ B(2Z+λ B R).

This cancellation is exact even when R and W have common factors.
Write J W+B=A₂ y for the lower path, with ht A₂=x.
From b y=c+B L and N R=C L,

    A₂ B N R=C(b J W+b B−A₂ c).

Multiply the divisibility by A₂ N and use N Z=C(C b T₂ E+λ c).
The result is that W divides the strictly positive integer

    A₂ N H + Δ D₀ λ B C [2 A₂ C b T₂ E + λ(A₂ c+b B)].       (2)

The cancellation of one copy of A₂ c leaves only positive terms.
Write δ=p+2s+q. The upper heights in (2) are at most

    x+α+max(π+2τ,δ+2(ε−α))−σ,     δ+2ε−v+2x.

Both are strictly below 1+x. Here are explicit margins. Since
α≤ε, σ≥1−h−j, π+2τ≤η+j−2v and
ε≤h−1+η+7z with j+2z≤η, we have

    α+π+2τ−σ ≤ 2h−2+2η+7z+2j ≤ 2h−2+11η/2 < 1.

Also δ≤2(h−z), so δ+2ε−α−σ≤5h−3+2η+12z+j
≤5h−3+8η<1. Finally x≤g−1=j+p+w−ε−1 gives

    δ+2ε−v+x ≤ j+2h−z+ε−v
               ≤ j+3h−1+η−2z+7v
               ≤ 3h−1+7η/2=(27h−9)/2<1.

Here the middle inequality uses ε≤h−1+η−z+8v from
g≥l−z−8v, retaining v in the estimate.
This contradicts (2). Dividing 7−11/27 by eight gives 89/108.

## Replay and scope

Run `uv run --with z3-solver --with sympy python check_pair141.py`.
The [log](pair141.log) covers the placement inequalities and the
algebra of both eliminations. These are informal arguments. The
physical matching, limiting transfer estimates and earlier entropy
reductions await independent review. This does not prove finiteness.
