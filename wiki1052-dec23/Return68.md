# The quarter return must start on the common segment and lose weight

Use the quarter endpoint notation of [Cascade68](Cascade68.md).
The first section of [Third67](Third67.md) shows that the marked
long-leg extra contains a physical payment r* of height τ=1/4
with V/r* small. This uses the short input bound 5/24. We now
allow a non-negligible drop on the trace to that payment.

## Trace and coefficients

Take a fixed good cut strictly between 5/24 and τ. All the
short extra payments of positive limiting size fill their sources
and cross this cut, using the full τ input allowance. The set
of rows above the cut outside the selected two-path configuration
therefore receives negligible total input from below. Each such
row has height at most 2τ+o(1) by the upper layers. To justify
that ceiling, every row of limiting height strictly above 1/2
is already included by the second-layer path for fixed cuts
approaching 1/2 and the full top core (Top64 and Layers64).

The total output budget of the selected configuration is 2τ,
and it has at least one jump of size strictly below τ on the
long leg by (3) of Cascade68 and b>0. More precisely that list
has no first positive jump and therefore has arbitrarily small
positive jumps. A jump strictly below the fixed cut pays below
it by endpoint filling and the small-output estimate. Thus less
than 2τ by a fixed margin is available from the configuration
to the outside rows above the cut. To exclude recirculation, use the subset bound at a
good cut immediately below 2τ: the input weight of the whole
cut is 2τ. The selected configuration alone takes 2τ from
below this cut (the τ payment and the smaller short extras).
Hence no other rows at or above that cut can be supplied from
below it. They could still be supplied from the configuration,
but any such substantial payment would have weight arbitrarily
close to 2τ, exceeding the available budget by the fixed margin.
The small-input estimate bounds all the other supplies. The
subset bound then excludes these rows. Here the cut can be
chosen fixed, strictly below 2τ and above both τ and the
available budget. This gives a uniform strict ceiling below 2τ
on outside rows.

Now take a fixed good cut close enough below τ that twice the
cut exceeds this ceiling. Every outside row above this cut has
at most one substantial parent above it by endpoint filling.
Secondary payments have negligible total by the small-input
bound. Apply [Physical65](Physical65.md) to trace r* backwards
to an output W of the selected configuration. The intervening
extras are small. Telescoping gives ht W=τ+e for e≥0.
Composing the path gives integers

    n V = i W + B,

where n has height e, i is small, and B has height at most e.
Indeed multiply the composed path by V/r*. There is at least
one exterior row since r* is not an internal payment, so B>0.
Put H₀=M a m/W. Then

    C₁=n H₀−i I,       C₁ W=n T'+B I.

Thus C₁ is a positive small integer. In fact B has height e
since the left side has height τ+e.

## The long leg is impossible

W divides a or M since m is small. Put σ=R₀/P₀, so
R=σ V/Q+aδ and Y=σ/(a Q). Use congruences modulo W
up to small denominators as in Cube66. If W divides a then

    0 ≡ A n² + B² σ/Q

by a T F=A+V R. Replace R₀ in σ by the sum of its terms up
to and including the row whose multiplier contains W. Later
terms are divisible by W. The surviving positive sum has
upper height b−τ−e as all prefix extras are small and its
multiplier products exclude W. The resulting right side is
positive with upper height b+e−τ<τ+e, impossible.

## Location inside the common segment

Thus W divides M. Write M=W M₁, ht M₁=d−τ−e=τ−b−e.
From A r=T R+a P K and a T F=A+V R we get

    A M z=T² F+V² K/Q.

Eliminate F modulo W using the second identity and multiply
by Q n². The result is

    0 ≡ T Q A n² + T σ B² + T Q a δ B n + a B² K.

Replace K=N+l by K₀ retaining only terms whose prefix precedes
the multiplier containing W (including the term at that row).
If W divides C in M=l C take all terms. Then K₀ is positive
of upper height d−τ−e because Q is small. The displayed sum
is positive with upper height τ+e. If b+e<τ the first three terms have
strictly smaller height. If b+e=τ the upper bound on the
height of K₀ is already zero. Consequently K₀ has
height exactly d−τ−e and the sum equals h W for a positive
small rational h. All common multipliers strictly after the
marked one in forward order have negligible aggregate height.
Also the marked multiplier divided by W is small. In particular
the first positive jump in the reverse J series is W.

## A lower bound for the drop

Substitute I=(n a M₁ m−C₁)/i in C₁ W=n T'+B I. Hence

    W=n T'/C₁+B n a M₁ m/(i C₁)−B/i.

Substitute this into the positive sum equal to h W above and
divide by a B². We obtain

    T σ/a = −K₀ + (n/B)(h M₁ m/(i C₁)−T Q δ)
            + [h(n T'/C₁−B/i)−T Q A n²]/(a B²).

The bracketed correction including its denominator has upper
height −b. The other terms on the right together have denominator
height at most e. But T σ/a=T Q Y approximates T² Q λ ξ²
to exponent τ by Cascade68, with ξ⁵=α/λ² and ξ² irrational.
Comparing fifth powers as in (3) there gives b≤5e, since b≤τ.
In particular e≥1/100 by Cube66, so the trace cannot preserve
height. Also b≤5τ/6 since b+e≤τ.

The remaining case involves a genuine descending trace. The
argument is a draft necessary condition under entropy equality.
