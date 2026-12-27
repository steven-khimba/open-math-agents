# Excluding the single-product placement by the first two incoming jumps

Assume entropy equality with x=1/2, hence q=w=0.
Use [FirstPair73](FirstPair73.md) and [Next73](Next73.md).
We derive a contradiction for every remaining g. The argument
uses only the first three substantial reverse output jumps.

## Normalisation and the third multiplier

Use g as height unit, n=1/g and O_j for upper height −j in
these units. Thus n≥16 is a power of two. Use the notation
B,W,V,L,z,μ,ν of Next73. Put

    t=V/(z B),   d=ν z/μ>1,   a*=2κ z/μ>0.

Here d is a new local variable. All series coefficients below
are small rationals, possibly varying with the example. Work
after subsequence extraction. The output jumps 1,1,2 exhaust
the allowance below 4. Every other output jump is ≥4.
Write D₂ for the short product after B through the jump 2
and all negligible factors before the next jump or the end.
Put y=(Z−z)/z. Then

    y=t+e/(z B D₂)+O_7,   e positive small,
    (G−G₀)/(μ z)=t/(1+d t)+O_5.

The second formula follows from the exact affine match for W.
By FirstPair73 the left side also equals

    y−d y²/(1+y)+O_{n/2}.

Comparing coefficients, or substituting and using that the
difference quotient at two O_1 arguments is 1+O_1, gives

    y=t+d(d−1)t³+d(d−1)²t⁴+O_5.

Consequently D₂ is exactly a quadratic polynomial in B.
Indeed inversion gives, for some positive small c,

    D₂=c[B²−(d−1)(V/z) B]+O_0.

The remainder has small denominator and can be absorbed in
the constant. Likewise W is proportional to B+d V/z.

## What the boundary products determine

Use simultaneous cuts just below 2 and 4 in these units,
as in [Layers64](Layers64.md). The outgoing products at the
two cuts are proportional to B W and B W D₂ respectively,
always by positive small rationals. Indeed the constituent
payments in each listed jump fill their lower targets and
cross the indicated cut, except for factors of negligible
aggregate height. The selected rows lie above both cuts.
These products exhaust the budgets. In particular every
substantial constituent of D₂ has height ≥2 since B W
already exhausts the lower cut. Thus D₂ contains one physical
payment of height 2 up to small factors.

At the cut below 2 the exterior path starts with an output
of height at least 1, hence exactly 1 and proportional to B
or W. At the cut below 4 it starts with the payment of height
2 just identified. These statements use the individual
payments, even if a jump of size 1 splits.

Consider a long ascent extra U of size j=1 or 2. Its substantial
physical inputs come from below the cut just below 2j, since
they fill their sources and each has size at most j. The
exterior path at this cut returns with a payment of size ≥j.
If it is among the inputs of U, it has size j and accounts
for U up to small factors. Otherwise the budget 2j forces
it to have size j and U accounts for the entire complementary
incoming product up to small factors. In either case the path
has small total multipliers and extras by Layers64. Writing
its equation and the second defect identity as

    m r=i b+E,     T₀ b=m T+N E,

where b is the departure and N the complementary input,
all coefficients are positive small. Thus U is affine in
the departure with nonzero slope. In particular

* a jump of size 1 is affine in B,
* a jump of size 2 is affine in D₂.

There is one subtlety in the second assertion. The argument
requires that U and the return either share a whole physical
payment or be disjoint. This holds because each payment is
labelled by its source and target, and U is a product of
whole payments. No coprimality between the two complementary
products is needed.

## Consecutive small jumps are impossible

Suppose the first two positive forward extra jumps have sizes
j,k in {1,2}, with actual row extras U,V₂. The selected payment
entering the first row has height n, by the minimum band and
the negligible preceding ascent extras and ascent multipliers.
It is a power of the same prime as U, hence equals a positive
small rational times U^(n/j). Compose from this row up to
but excluding the second marked row. The selected payment R
entering the second row satisfies

    R=c₁ U^(1+n/j)+c₂

with positive small rational coefficients. Indeed the first
row extra does not enter the offset, and all intervening extras
and multipliers have negligible total. The prime shared by
R and V₂ gives

    (c₁ U^(1+n/j)+c₂)^k = c₃ V₂^(n+j)

with c₃ positive small. This is a formal polynomial identity
in B by the boundary result and leading term dominance.
The polynomial on the left before taking the kth power has
at least 1+n/j distinct complex roots, by taking the preimages
under U of the distinct roots of c₁ X^(1+n/j)+c₂.
The right side has at most two. This is impossible.

## Forcing the first two jumps

Let F₀ be the prefix before the first positive forward extra
jump, which exists by Sum71. Since Y=F+G approximates κ Z²
to exponent n/2, we have F₀+G₀=κ z² exactly. Hence

    (F−F₀)/(μ z) = A t+B₂ t²+C₃ t³+O_4,
    A=a*−1,   B₂=a*/2+d,   C₃=a* d(d−1)−d².

Positivity forces A≥0. The first jump has size 1 if A>0
and 2 otherwise. Denote its actual extra by U and size by j.

The remaining list has positive mass since n/2>2. It also
has a first jump. Indeed multiply the displayed expansion
by U, a polynomial of degree j in B. The resulting scaled
series is exponentially close to a small rational, its
constant term in the expansion at infinity. After removing
the first denominator U it has the nested prefix property
of Sum71, including small external scalings. If the remaining
positive jumps had no first one, truncating before a sufficiently
early jump with preceding mass p and size f, p+f<1, would give
a nonzero distance of height −p−f from a small rational with
prefix denominator height at most p. This is impossible.

Thus the terms from the first marked row up to the second
exclusive give L₀/U in the normalised series with L₀ positive
small. The distance from this fraction has height −j−k for
the second size k>0. Its leading coefficient must match.

If A>0, the reciprocal of an affine polynomial with first
term A t and second coefficient B₂ has third coefficient
B₂²/A. If the second coefficients differ then k=1.
Otherwise k=2 unless A C₃=B₂². But

    4(A C₃−B₂²)=a* [a*(4d²−4d−1)−8d²].

Write v₂(z)=−l with l≥1 by the odd numerator and even
denominator of the terminal short interval. All of κ,v,s,C*
in FirstPair73 are ratios of odd integers (K=N+l_common
is odd, also for the empty common path). Thus μ is a binary
unit, v₂(d)=2l and v₂(a*)=1−l. The bracket cannot vanish
since the proposed equality requires v₂(a*)=3+4l.

If A=0 then C₃=−d. Since U is affine in D₂, the fraction
L₀/U with leading term B₂ t² has cubic coefficient
B₂(d−1)>0. Hence k=1 (in fact the residual has the wrong
sign already).

In every possible case the first two sizes belong to {1,2},
contradicting the preceding section. This excludes x=1/2
under the stated draft hypotheses. It leaves the placements
with x<1/2 and the general finiteness question open.
