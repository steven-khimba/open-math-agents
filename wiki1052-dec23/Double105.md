# The short input is strictly below 1/32 at the eighth

In the entropy-equality draft, x=1/8 implies w<1/32.
We eliminate the placement of Last104 by keeping both
factors in a single congruence. It is important to divide
by the first factor before reducing by the second one.

Use sixteenth units and assume x=2, w=1/2. By Last104,
X of height one is long, G has height two and the first
reverse long jump has height 1/2. Denote the multiplier
product on this first row by A. In particular A and X
come from distinct rows. No value of f beyond its lower
bound will be needed.

## Four affine quantities at the cut below one

Use the notation of Absorb99. Write J=i H, K=B H,
c=m T₀ and F=T₁ X, so that

    F=c+I K,        m Z₂=T₁+I J.

Here c,m,T₁ are positive small, and J,K have height 1/2
and small denominators since ht H=1/2−v and ht i=ht B=v.
Write U=Z₂/A, of height 1/2. At the cut below one the
inputs I,J and outputs A,U each exhaust half the respective
budget. To see this with physical groups, take the factors
of I crossing below two, the rest of N together with i,
the factors of A in Z₂, and the rest of Z₂ respectively.
All four differ from the displayed groups by small factors.
The incoming factors i have total height at most 1/2
and enter the exterior path at height at least one.
Thus all substantial factors of these groups cross below
one by endpoint filling. Their totals exhaust the cut,
with the vanishing estimates of Distance66.

The departure and return at this cut each have height at
least 1/2 and hence account for a whole group. The path
multipliers, extras and offset are small by Layers64. As
in Factor103, all four groups are affine with nonzero
slopes over small rationals in the complementary input z,
of height 1/2. Explicitly the complementary output is a
positive small affine function of z by the path defect,
the departure is another by the departure equation and
the return is affine in the departure. Group products may
be rescaled by small factors. Therefore I is affine in A:

    I=I₀+I₁ A.

The intercept I₀ is nonzero. Indeed m A U=T₁+I J is
a polynomial identity by dominance of the highest nonzero
term at A, all coefficients being small. Evaluating at
zero gives I₀ J(0)=−T₁.

## Two reductions of the ninth power

The complementary output Z below four is proportional to
X Z₂ by a positive small rational. Indeed the output
list Z together with m₄ exhausts the cut below two as in
Placement100, and m₄ is small because ht G=2. Thus by
the local return equation of Eighth94,

    P=c₀+c₁ F A U

with positive small coefficients. Both X and A divide
the long multiplier product jointly, since one is a
payment on the second row and the other is the first
row multiplier. Put λ=D/r², an integer merge-prime power
of height one. By the squared congruence of Eighth94,

    λ I²−γ ≡ 0    modulo F A,
    γ=(T'/T)² (α c₀⁹+β)>0,      D=α P⁹+β.

As usual, division by a modulus here gives a rational of
small denominator. Multiply by K² and use I K=F−c.
It follows that λ c²−γ K² is divisible by F up to small
factors. Both terms have height one, equal to ht F, so

    λ=d K²+δ F,      d=γ/c²,

where δ is small or zero. Substitution back gives the
exact factorisation

    λ I²−γ=F [d(F−2c)+δ I²].

Thus the bracket is divisible by A up to small factors,
without a coprimality assumption. Reducing I modulo A gives

    d(I₀ K−c)+δ I₀² ≡ 0    modulo A.

Since d I₀ is nonzero small and K has the same height as
A, K is affine in A with small coefficients and nonzero
slope. This also covers a zero constant term.

## Incompatible multiplicities

We have obtained polynomials over small rationals in A.
The degrees of F, P and λ are two, four and two, respectively,
by the formulas and heights. The powers D and λ have the
same prime base and heights eighteen and one. Consequently

    α P⁹+β=κ λ¹⁸

with κ positive small. This is a polynomial identity by
dominance at A. At any complex root of λ the value of P
is nonzero. Hence the order of the left side is that of
P minus its value there, at most four, whereas the right
side has order at least eighteen. This contradiction proves
the strict bound. Smaller short inputs, including zero,
and general finiteness remain unresolved.
