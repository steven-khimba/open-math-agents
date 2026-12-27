# Excluding the quarter endpoint by two descending paths

Under the entropy equality and physical path hypotheses of
[Top64](Top64.md), the short-leg extra mass satisfies

    w < 1/4.

This is a draft necessary condition. It leaves the smaller
values of w and the larger problem of finiteness open.

## Inputs used

If w=τ=1/4, [Cube66](Cube66.md) and [Parity67](Parity67.md)
force x=τ and a single long input of height τ. We need only
the series definitions, exact identities and irrationality of
ξ² in [Cascade68](Cascade68.md), not its argument about finite
input lists. [Return68](Return68.md) supplies a path with
output W, multiplier n and offset B, where

    nV=iW+B,     C₁W=nT'+BI,     ht W=τ+e,
    ht n=ht B=e,   b+e≤τ,       b,e>0.

Here i,C₁ are small, meaning log o(H) before normalisation.
The first positive multiplier jump in the reverse common series
J is the multiplier containing W. Thus J=J₀+O(2^{(−τ−e+o(1))H})
for a small rational J₀>0 by truncation. It cannot be zero as
J has height zero.

## Proportional approximations

Write X=E/V and Y=R₀/(a P₀ Q) as in Cascade68. In this section
write ≈ for equality up to absolute error 2^{(−τ+o(1))H}.
All quantities being multiplied or inverted in these approximations
have log o(H) in absolute value. We have

    Y ≈ T λ X²,          λ² X⁵ ≈ α,
    J₀ ≈ A Q m λ X³ V/I.

For the last equation use the second series identity of Cascade68,
since d≥τ+e and T'/(VI) has height −2τ. Multiplication gives

    Y J₀ ≈ A Q m T α V/I.

The two exact trace equations give

    V/I = i B/(n C₁) + i T'/(C₁ I) + B/(n I).

The final two terms have height −τ. Consequently

    B/n ≈ κ Y,       κ=C₁ J₀/(i A Q m T α),                 (1)

with κ a positive small rational. Both sides are exponentially
close to κ T λ ξ², irrational with small rational fifth power.

## Denominators and side payments

The denominator of Y in lowest terms has height b. In fact
a₀ times the selected input to the marked long row is P₀ y+R₀.
The common factors of a₀ with P₀ y are small: P₀ is small and
payments to the base of y are internal, with product dividing
T'. Thus gcd(a₀,R₀) is small. The other factors in Y are small.

Likewise gcd(n,B) divides i W. The prime of W is that of the
first exterior row. All its incoming payments other than W
have negligible total by the trace. So the part of n on that
prime is small and the reduced denominator of B/n has height e.

Finally gcd(a,n) is small. Every substantial side payment in
either product fills its target, since its source also has a
selected output of weight at least τ−o(1). On the exterior
path this lower bound follows from Physical65 by tracing
backwards from the terminal payment. Two substantial side
payments cannot both fill one target. Above any fixed small
good cut the aggregate of all but the largest payment per
target from these two products is negligible by the small-input
bound. Below that cut their total is bounded by the outgoing
cut weight, tending to zero with the cut. The binary part is
negligible by hypothesis. This is the gcd argument of Top64
with the exterior rows included.

The same cut argument gives combined mass at most τ/2 in
multiplier jumps strictly below τ/2 in the two products:
substantial constituents of such jumps fill targets below a
good cut approaching τ/2 from below, and the sources lie above
it. Pass from finite sublists to the limit. Individually vanishing
jumps have negligible total by the same small-cut argument.

## The contradiction

If b+e<τ then rational separation in (1) gives equality.
This is impossible by the positive reduced denominator heights
and the negligible gcd just proved. Hence b+e=τ.

There must now be a multiplier jump of size f≥τ/2 on one
of the two paths. Both series in (1) are positive sums with
successive denominators the reversed prefix multiplier products,
up to small factors. For B/n this follows by reversing the
exterior path expansion, since its extras and V/r* are small.
For Y use the long prefix in Cascade68.

Truncate the series with that jump immediately before it, at
preceding mass p. Its denominator has upper height p, and
its tail has height −p−f. Write h for the total mass of the
other series. The truncation cannot equal the full other
series: their denominators have negligible gcd and the full
one has positive reduced denominator height h. Their distance
has upper height −min(p+f,τ)=−p−f by (1), while rational
separation gives lower height −p−h. Hence f≤h. This forces
f=h=τ/2 and p=0.

That truncation is small rational and exponentially close to
κ T λ ξ². Taking fifth powers forces exact equality by small
denominators, contradicting irrationality. This excludes w=τ.
