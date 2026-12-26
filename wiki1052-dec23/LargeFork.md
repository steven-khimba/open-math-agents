# Two large incomparable powers without the Wieferich exception

Use binary logs unless labelled ln. Let n be unitary perfect,
a=ν₂(n) and H=log a. At 2 start following every odd prime factor
of each successor. Stop at an odd prime with two or more different
suppliers. Let D be the product paid to these stops, with all
multiplicities, as in [LongStem](LongStem.md). The retained vertices
are the odd full powers *before* these stops.

**Result.** For any fixed 0<c<√(ln 2), if

    log D=o(H),     Ω(D)=o(√(H/log H)),

then for all sufficiently large a there are two incomparable
retained full powers, each exceeding

    Z = 2^(c √(H log H)).                                           (1)

Neither lies on the other's path from 2. In particular every fixed
D qualifies. The same result holds for the convention that stops at
every repeated odd prime. In that case the two powers are simple
primes. No assertion is made for D outside the hypotheses.

The [earlier one-path calculation](../erdos1052-research/research/erdos1052/erdos1052-incomparable-large-binary-primes.md)
left open an exception at this scale involving the valuations of
Wieferich primes. The earlier unconditional general threshold used
iterated logarithms. We use its boundary count and the new
[period bound](PathPeriod.md). No Wieferich restriction is needed.
Some special exponent shapes already have larger thresholds.

## A pointwise inequality

Let Z≥3 now be arbitrary, z=log Z, and M(Z) the number of Mersenne
primes at most Z. Write P for the largest prime divisor of D, or 1
if D=1. Put

    V=log D+(M(Z)+Ω(D)) z,     R=max(Z,P).

If there is no incomparable pair above Z then

    2 log a ≤ V + 2 log R + 2 log(2+V) + O(1).                     (2)

Indeed every retained vertex receives its whole power from exactly
one supplier. A retained child Y of an odd vertex X satisfies
X≥2Y−1>Y. Thus all retained powers above Z, if nonempty, form a
single path beginning just below 2. Every other first vertex after
leaving this path, including any other retained seed root, has
power at most Z. These boundary vertices have disjoint subtrees.

Assign to each boundary vertex one terminal descendant, possibly
itself. A terminal either pays at least one copy towards D or has
successor a power of 2. In the latter case its power must be a
Mersenne prime. An even exponent would give successor 2 modulo 8,
and an odd exponent greater than one gives an odd cofactor greater
than one on dividing by the base plus one. The assigned terminals
are distinct, so there are at most M(Z)+Ω(D) boundary vertices.

Consequently T of the path in PathPeriod is at most 2^V, because
it divides D times the product of those boundary powers. Every
prime dividing T is at most R. If the path is empty the same
estimate applies to 2^a+1 and a<V, which suffices for (2).

Otherwise U=1. On a run in Section 3 of PathPeriod with b<c,
even when the witness prime r divides the denominator c, we
have d≤hr≤hR. Here lower-case c denotes the reduced denominator
of that section, with no connection to the constant in (1). When
r does not divide c we have d≤hs. The short-interval alternative
and the case b≥c are already bounded by O(√c) since b=1.
Summing the geometric series over run denominators gives

    a ≪ √T (R+log(2T)).

This proves (2). In particular, if R=a^o(1), concentration on a
single path forces V≥(2−o(1))log a.

## Passing to the threshold

The exponent of every Mersenne prime is prime by factorisation.
The prime number theorem therefore gives M(Z)≤(1+o(1))z/ln z.
Taking z=c√(H log H) gives

    V ≤ (2c²/ln 2 + o(1)) H,     log R=o(H).

The coefficient is strictly below 2, contradicting (2). A version
with an unspecified small positive constant only needs the elementary
[binomial coefficient estimate](../erdos1052-research/research/erdos1052/erdos1052-unrestricted-width-cut.md#consequence-for-growing-binary-exponents).

More generally the same contradiction follows whenever

    limsup (log D + Ω(D) z + 2 log P) / H < 2−2c²/ln 2.

This permits, for example, D a single prime at most a^δ for
any fixed δ<2/3 and c²<(1−3δ/2)ln 2. This example specifies a
conditional range and does not assert such a transfer is realised.

## Verification scope

This is a written deduction. The [finite check](check_fork.py)
tests both stopping conventions and all distinct cuts of the five
examples at thresholds at least three. It checks divisibility and
the boundary counts, not the asymptotic regime ([output](fork.log)).
