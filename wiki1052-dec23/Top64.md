# The first two layers share an actual split and merge

Assume entropy equality as in [Layers64](Layers64.md), and take
its first two scales 1 and 1/2. All heights below are measured
in H=A/2 units. We first identify the contracted core at the
second scale.

## The top cycle contains every row above its lower cut

The top cycle includes all rows above h and a chain of band
rows, with total extra inputs and total side multipliers each
of normalised log 1+o(1). Internal payments other than selected
edges have total o(1) by the integer defect at the end of Layers64.

No individual extra factor at a vertex can have limiting weight
one. Otherwise its target has height tending to 2, its selected
payment has weight tending to 1 (every cycle edge weighs at
least 1−o(1)) and all other vertices have negligible aggregate
extras. Now apply the elementary argument in section 5 of
[EntropyGap](EntropyGap.md) with this target as q. Its hypotheses
are exactly a simple cycle on rows of height ≥1−o(1), a half
payment into a peak-height row, and negligible total extras
elsewhere. That calculation forces all side multipliers to be
individually negligible. Their aggregate must then be negligible
by the small-input bound above any small good cut and the
outgoing cut bound below it, contradicting the unit total.
This invocation is independent of the abc step in section 2.

Nor can any single side multiplier have limiting weight one.
Otherwise its source has height tending to 2, the selected
output has weight tending to 1, and all other side multipliers
have negligible aggregate. Its target has height tending to
1 since the selected output cannot fill the source and must
therefore fill the target. Rotate the cycle to start at that
target. This is precisely [Exclude63](Exclude63.md).

If any band rows were left outside the cycle, no substantial
edge could go between them and the cycle. Such an edge would
fill its lower endpoint, so would weigh at least 1−o(1),
contrary to one of the exclusions above. All cross payments
together are negligible by the small-input estimate. The cycle
already takes 1−o(1) from below the lower cut l. The leftover
set would need another 1−o(1) from below l by the subset
inequality, which is impossible. Thus the entire core at
the second scale is the top cycle.

## Where the next path attaches

At scale 1/2 let z be the selected payment out of the core,
from a row Z, and r the payment back into the core at X.
Write s,u for their limiting weights. Then

    1/2 ≤ s,u < 1.

The strict upper bounds follow from the preceding exclusions.
The exterior path runs from Z to X and is internally disjoint
from the core. On the core cycle, X is either the peak or
on its ascending portion and Z is either the peak or on its
descending portion. Indeed Layers64 shows that before the
peak on the ascent the aggregate side multipliers are negligible,
and after the peak the aggregate secondary inputs are negligible.
This includes the band, which has negligible aggregate of both.
Thus X and Z can coincide only at the peak.

Following the cycle from Z through the band to X gives a
second path with first payment y and last payment D. It has
at least one interior row since it passes the band. The
remaining segment from X to Z is common to both returns.
If X=Z take this segment to have no rows. The two paths
and the common segment are the physical configuration for
the next calculation.

## A placement inequality

Use the notation of [Theta64](Theta64.md) for the actual paths.
When X=Z put l=1, Q=L and N=0, so that l Z=Q D r+N still
holds. In this section l denotes the multiplier product, not
the band threshold. Let x,b,d be the limiting normalised logs
of P,a,l C respectively. Then

    log D/H → 1+x,       log Q/H → 1−u−x,
    log m/H → s−1/2,     log I/H → u−1/2,
    b+d+s=1.

Indeed D comes at the end of the ascent from the band, whose
multipliers have negligible total log. The remaining formulas
follow from the two cycle budgets. Also log(N+l)/H≤1/2+o(1)
by splitting the common segment at the peak as in Theta64.
The total internal extra factors cancelled from either defect
have log o(H).

**Either**

    d ≤ max(x,2u−1),                                         (6)

**or**

    s=1/2,   d=1/2,   b=0,   x=2u−1.                         (7)

In the latter case the exact offset identity (2) of Theta64 holds.
Here is the proof with unequal path sizes. The defects T,T'
of Theta64 have log o(H), since the normalised denominator logs
are 1 and 1/2. All identities (3)–(5) there are unchanged.
The additive terms R,S have normalised logs at most b+x
and s+u−1 respectively, up to o(1), from the product expansion.
Thus (4) gives |J|≤2^((x+o(1))H), using b+d+s=1.
Also I² λ has normalised log x+o(1). The common denominator
of J and λ has normalised log at most max(0,2u−1−x)+o(1)
because D and r are powers of the same prime p. Clearing it
in (5) bounds the integer left side by

    2^((max(x,2u−1)+o(1))H).

If (6) fails the left side must vanish. Therefore

    T' m R = T I λ a S,       λ=D/r².                         (8)

Compare p-adic valuations. Neither R nor S is divisible by p
by the two leg equations, and I is supported on other rows.
The p-parts of a and m together have negligible log because
any such payments are unselected internal payments and divide
the small defect T'. Hence |log λ|=o(H) and x=2u−1.

## The legs then have no substantial side multipliers

All payments in a or m to rows of the two-path configuration
have negligible aggregate log by the defect T'. In particular
the common factors of a with P y, and of m with I z or I,
have log o(H). The leg equations therefore give

    log gcd(a,R)=o(H),     log gcd(m,S)=o(H).

Also log gcd(a,m)=o(H). To check this, the binary factors
cost o(H). At any small good cut below 1/2 the payments to
targets below the cut cost at most twice its height in H units.
Above the cut, payments of individually vanishing size have
negligible aggregate. Any substantial side payment from either
leg is downward and fills its target, since a selected edge of
weight at least 1/2−o(1) already leaves its source. Two such
side payments to one target are impossible. More formally the
largest second payment among all these side payments to targets
above the cut tends to zero, so the sum of all but the largest
per target tends to zero. This bounds the overlap. Let the cut
decrease to zero.

Now (8), with numerator and denominator of λ of log o(H),
implies a divides T' m R times a subexponential integer, so
log a=o(H) by the gcd bounds. Likewise m divides T I a S
times a subexponential integer, so log m=o(H). This gives
b=0 and s=1/2, proving (7).

## The exceptional range

In (7), the nonnegative height 1−u−x of Q forces
1/2≤u≤2/3. In particular the entire new exterior path has
extra mass u−1/2≤1/6. The longer leg has exactly twice this
extra mass. As λ has log height o(H), (8) further gives

    log gcd(R,I S)/H = 2u−1+o(1).

Indeed log R/H=x+o(1) and log S/H=u−1/2+o(1), from the
first term of the respective composition (the initial row has
negligible extra since its entering payment is downward).
Clearing the subexponential coefficients in (8) proves the gcd
claim. This is a divisibility constraint on the additive terms,
not on the coprime sets of prime bases of the two legs.

If u<5/8, at least one incoming payment of weight ≥1/4−o(1)
to the two-path configuration must land on the common segment,
counting X and Z as part of that segment. Indeed the remaining input has weight
1/2+o(1), every target has height at least 1/2−o(1) and the
cut just below 1/4 can supply only 1/4+o(1). Substantial inputs
from above that cut must weigh at least 1/4−o(1) by endpoint
filling. Such an input cannot go to the short leg. It can go to
the long leg if x≥1/4, so the common-segment conclusion here
requires u<5/8. For u≥5/8 the alternatives are the long leg
or the common segment.
