# Why the cubic gcd estimate by itself stops at 7/3

Here is a numerical graph, **not an integer solution**. It satisfies
the flow, integral exponent, single-copy, finite radical and pair
overlap inequalities used in [Growth6](Growth6.md). Its ball growth
is L^(7/3+o(1)). Thus those inequalities alone cannot raise 7/3
by a fixed positive power. No realisation by primes, algebraic
classes or actual shifts is asserted.

## Construction

Give each layer total height one and all its vertices equal
height H. Edges go only to the preceding layer. Each edge u→v
pays exactly b_v. A layer of size m receiving d edges at each
vertex has b=1/(md), e=d, H=1/m. The terminal layer has one
vertex and leaks one to 2. Require the total base sum finite and

    G_ur³ ≤ 54 H_u H_r (b_u+b_r),

where G is the sum of b_v over common targets. Only two
different suppliers in the same layer can have common targets.

Use blocks indexed by j≥5 with q=3^j. Each layer in the block
has q⁴ vertices and the block has floor(q³/j²) layers. Within
a block each supplier has q³ targets and each target q³ suppliers.
Identify both layers with the additive group of F_q⁴. A supplier
x pays all members of x+S₁, where

    S_t = {(a,b,c,t(ab+c²)) : a,b,c in F_q}.

At the transition from size (3q)⁴ to size q⁴ use 81 disjoint
copies of the supplier index set F_q⁴, labelling the copies by
distinct nonzero t in F_q. Each supplier in copy t pays x+S_t.
Thus the last layer of the smaller block receives 81 q³ edges
per vertex. Every outgoing sum is exactly the required H.

Give the terminal exponent one and base rate one. Insert a single
supplier of height one paying the terminal in full. Its exponent
is the first block size m. Next insert m vertices of exponent one,
each paying that supplier one copy of rate 1/m, and receiving by
a bijection from the first block layer. In this initial segment
only the m exponent-one vertices share a target. Their overlap
equals their individual height and satisfies the bound.

## Pair check

Two different translates with the same t have at most q²
common elements. Subtraction gives a nonconstant affine linear
equation in the first three coordinates unless only the final
coordinate was translated, in which case there are no matches.
For different t the equation translates to ab+c²=k after completing
the quadratic and dividing by a nonzero scalar. For each c with
c²≠k there are q−1 possibilities for a,b. At most two exceptional
c have 2q−1 possibilities, giving at most q²+q overall.

For two suppliers of the same height and exponent the bound is
equivalent to e(G/H)³ ≤ 108. For ordinary within-block edges
G/H ≤ 1/q and e ≤ 81 q³, including the last layer. At a block
transition G/H ≤ (1+1/q)/q and the suppliers have e=(3q)³.
Thus the left side is ≤27(1+1/q)³ < 108. This verifies all pairs.

The base sum of each block is at most 1/j². At any depth in
block j the depth is comparable to q³/j² and the total vertex
count to q⁷/j², using the previous full block for lower bounds
and geometric summation for upper bounds. Thus the ball size is

    Θ(L^(7/3) (log L)^(8/3)).

## What breaks on restoring the algebra

This example cannot give the full rational dependence pattern
required by [Classes6](Classes6.md). Within a block any two
suppliers with different first three coordinates have q² common
targets, so G=H/q exceeds b_u+b_r. They would be algebraically
dependent over ℚ by the independent pair estimate. Through a
third supplier this puts the whole supplying layer in one class.
The same is true within each copy at a block transition. Across
copies the quadratic equation has at least q(q−1) solutions,
so again the entire layer is one class. For adjacent such layers
in different classes the total base rate hit is q⁴ times the
individual target rate, whereas the two λ costs in Classes6
are at most the sum of one source and one target rate. The
source rate is at most the target rate here. Hence they must
all belong to one infinite class, forbidden by Path5.

This identifies a specific missing ingredient in the numerical
bound. A useful strengthening would have to control how long
a path can remain in one large finite class, or use further
arithmetic outside the pair inequalities.

[Finite checks](check_sharp6.py) count intersections with every
translate of the indicated graphs over the prime fields of sizes
3, 5 and 7. These smaller fields test the intersection formula,
not the 81-label construction. [The same run](sharp6.log) checks
the flow and overlap inequalities by exact rational arithmetic
for the first 100 actual block sizes using the proved counts.
