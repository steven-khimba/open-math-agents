# A price in bits for large repeated seeds

Let n be unitary perfect with a=ν₂(n) positive and even. Write
Y=2^a+1 and U=n/(2^a Y). A seed is a prime dividing Y.
Call an odd block exterior when its prime does not divide U.
Let g count exterior blocks X for which (X+1)/2 is a product of
simple Mersenne primes of n, including 3 when present. By
[UnitExponent](UnitExponent.md) each such block is a prime. Their
Mersenne factors are disjoint.

With binary logs, write v_p=ν_p(U), j_p=ν₂(p^ν_p(n)+1) for odd
primes in n. Let L consist of primes of U other than simple
Mersenne primes of n. Then

    log(n/8^a) + g ≥ Σ_{p∈L} log((p/2)^v_p / 2^j_p).              (1)

All terms are nonnegative apart from a possible loss below one
bit at 3. In particular any set Z of repeated seeds in U satisfies

    log(n/8^a) + g ≥ −1 + Σ_{p∈Z} log(p/4).                     (2)

The weights here count only pure exterior blocks as potential
losses. There is no assumption on matching size or seed count.
This builds on the marking argument of [Branch40](Branch40.md)
and the multiplicative accounting in [SeedWeights](SeedWeights.md).

## Proof

Every seed is 1 modulo four since the order of two is divisible
by four. Thus j_p=1 there, including on every exterior row.
The odd successor parts of the odd blocks multiply to U and
Σ j_p=a+1. If there are s exterior rows then

    n/8^a = (1+2^(−a)) 2^(1−s) ∏_{p|U} p^v_p / 2^j_p.

Every exterior row outside the g counted ones uses at least one
copy of a prime in L. Hence s−g≤Σ_L v_p. For a simple Mersenne
prime p of n we have v_p=1 and p/2^j_p=(1+1/p)^(−1).
Their product is greater than 1/2 by unitary perfection since the
binary block is omitted. Substitution proves (1).

At a seed in L with v_p≥1, p≥5 and the ratio is at least p/4.
Elsewhere v_p is the whole exponent. At exponent one a non-Mersenne
has odd successor part ≥3, giving a ratio at least (3−1/2)/2.
For even exponents the ratio is at least (3/2)^2/2. For odd
exponents ≥3 the ratio is at least (p/2)^3/(p+1), increasing
in p and at least 27/32 at 3. This proves (2).

## Applying the twice-odd sieve

Let a≥10 and suppose the sum of reciprocals of the distinct odd
primes supplied by active heads is below 10^(−8). This forces a
twice odd by [Odd38](Odd38.md) and [Reciprocal37](Reciprocal37.md).
Take one smallest counted r per path with a counted free head
in [Paths40](Paths40.md). The spacing proof applies with N counting
only paths with a counted head, as the others need no allowance.
By [the rational bound](pathbound40.log) these give more than
753,292,885 distinct primes r>10^11. Each is a seed and receives
a copy from 2r−1, so it is in U and repeated. Thus

    log(n/8^a) + g > 26,000,000,000.                               (3)

Indeed 2^73 < 10^22 gives log(r/4)>34.5, and more precisely
2^3654 < 10^1100 gives log(r/4)>34.54, sufficient here.

Consequently any such example with n≤8^a would require over
26 billion **distinct simple Mersenne primes**, paid by over
26 billion distinct exterior prime blocks. Even allowing
n≤2^1000000000 · 8^a leaves over 25 billion of each. This is a
necessary condition, not an upper bound on g or n.

[Arithmetic controls](charges41.py) check the numerical comparison
and (1) on the three known examples with even a. See the [output](charges41.log).

The prime-exponent lemma in UnitExponent is needed only for
describing the exterior blocks as prime. The count of distinct
simple Mersenne factors and the numerical lower bound are
independent of that lemma.
