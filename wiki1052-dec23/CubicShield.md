# A uniform bound for payments from cubic seeds

Write Y=2^a+1, 4|a. A seed is a prime factor of Y. Assume the
[truncated Vojta input and curve argument](SeedOverlap.md). For
any fixed δ>0, the product of **all distinct** seed primes r≥2^(δa)
dividing q³+1 for at least one seed q has binary log at most

    a/5 + o(a).                                                     (1)

This has no hypothesis on the number of prime factors of Y. If the
odd part of a is a power of three, the bound is o(a). More generally,
for a fixed odd b≥1 in place of three, if the largest odd prime in the
common index G below does not divide b, replace 1/5 by its reciprocal.

For unitary perfect n with exactly four simple odd primes let xδ be
the sum of log r divided by a over seeds r≥2^(δa). Assuming also
rational abc and [ReturnSurface](ReturnSurface.md), we obtain

    log n/a ≥ max((19+2xδ)/3, 26/5 + 7xδ/3) − o(1).                  (2)

In particular log n/a≥113/15−o(1) if for every ε>0 some fixed δ>0
captures at least 1−ε of the log weight for all sufficiently large a.
This uniform coefficient is independent of the number of factors needed
to cover the given fraction. For G a power of three one may omit
the 1/5 loss, giving 23/3 in the same limit.

## The common collection of cyclotomic factors

A contributing q has log q≥δa/3−1. There are boundedly many such
sources. Pass to the sequence convention of SeedOverlap. A source
transcendental over the small field with 2^a adjoined is excluded by
the product argument there, which works for any fixed b. For the
others take G to be the least common multiple of their odd indices
g, or one for an empty list. As in SeedOverlap, with X=2^(a/G)
each source has the form Φ_(2d)(X)/D for d|G and a positive integer
D of log o(a). Every target divides Φ_(2h)(X) for some h|G.
For w a primitive 2h-th root the necessary condition is

    Φ_(2d)(w)^b = −D^b.                                            (3)

Otherwise the nonzero integer resultant has log o(a) and cannot
be divisible by the target. For d=1 the absolute value argument
of SeedOverlap excludes (3). For d>1 division by the conjugate
gives 2h | b φ(d).

Let p be the largest prime of G>1. If p does not divide b,
the p-order of φ(d) is at most ν_p(G)−1, because no prime divisor
of d exceeds p. Hence every such h divides G/p. All targets together
then divide X^(G/p)+1. This proves the claimed bound for p≥5 and
b=3. If G is a power of three, write d=3^j for j≥1. For h≥d the
condition 2h | 3φ(d) forces h=d, where the value vanishes.
For h<d we have w^(d/3)=−1, giving Φ_(2d)(w)=3, also impossible.
For G=1 only d=1 occurs. This proves (1).

## Letting the number of large primes grow

It suffices to consider log n=O(a). Along an ultrafilter order all
seeds by decreasing log size and put λ_i=lim log q_i/a, padding
with zeros. Call the indices with positive λ_i large. Each has a
fixed exponent e_i≥2 on the ultrafilter. Set

    x=Σ λ_i,   A=Σ_(large even exponent) λ_i,
    F=Σ_(large) (e_i−2−1_(e_i odd))λ_i,   t=1−x.

All sums here are over large indices. Rational abc gives total
seed log weight 1 in the limit, so x≥lim xδ. The remaining seed
height after deducting the large rows is 2t+E with E≥0. Indeed
remove any fixed initial segment and use two copies of every other
seed apart from bounded simple primes. Then let the segment grow.
Write Q for limiting nonseed U height divided by a, C for limiting
B height divided by a minus three, as in [SeedOverlap](SeedOverlap.md).
Both are nonnegative. Put D₀=lim log n/a−7. We have

    D₀ = F + E + Q + C − A − 3t + 2t
       = F + E + Q + C − A − t.                                   (4)

Every finite collection of large even-exponent seeds sends its
odd output to U and avoids any fixed list of large seeds by the
even-power theorem. In the remaining seeds the binary output
already takes one copy. Removing growing initial segments and
then increasing the source collection gives

    2A ≤ Q + t + E.                                                (5)

Now fix any finite initial segment of the large targets. By (1)
at most 1/5 of normalised weight in that segment receives a cubic
payment from a seed. Every other target needs two additional copies
beyond its binary copy, or one if even, as a lower bound. No even
seed pays these targets. A seed supplier with growing exponent is
excluded by the two-root argument of SeedOverlap. More explicitly
only boundedly many rows have enough height to pay any target in
the fixed segment. On the ultrafilter each such seed supplier with
bounded exponent has positive limiting base weight and therefore
bounded rank. Thus every paying seed for these remaining targets
is large with odd exponent at least five, costing at most 5F/2
in total output. The nonseed U and B rows together can supply at
most Q+C by the cut argument of SeedOverlap for this fixed segment.
Letting the segment grow gives

    2(x−1/5) ≤ A + 5F/2 + Q + C.                                  (6)

No geometric error has been summed over a growing list.

Combining (4)–(6) gives

    3D₀ ≥ 2(x−1/5) + F/2 + 3E + 2Q + 2C − 4A − 3t
         ≥ 2(x−1/5) − 5t.

Thus lim log n/a ≥ 7+(7x−27/5)/3. The other bound comes from
SeedOverlap. The arguments work on every sequence witnessing a
failure, which gives the asymptotic statement for fixed δ.

[Finite checks](check_cubic_shield.py) test the index restriction,
sample cyclotomic remainders including nonzero overlap counts, and
the final height inequality ([output](cubic_shield.log)). These are
controls on the algebra only. The geometry and passage to limits
remain written arguments. If every prime factor has log o(a), (2)
recovers the earlier 19/3 and gives no strict improvement.
