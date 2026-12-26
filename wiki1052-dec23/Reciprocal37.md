# A fixed reciprocal cost for paid targets when four divides a

With T as in [Support37](Support37.md), suppose 4 divides a=ν₂(n). Then

    Σ_{q∈T} 1/q ≥ 1/13.

In particular if |T|≤M then some paid target is at most 13M.
Together with [Orders37](Orders37.md) this forces at least two
distinct paid targets for all sufficiently large n in this class.
This uses the prime-pair sieve estimate of [Moving37](Moving37.md).
All logarithms in this note are natural.

Suppose S=Σ_{q∈T}1/q<1/13. Then each q≥17. All end bases outside
T divide Y=2^a+1, since at most one copy can come from a free
head and this requires exponent at least two. Such a base r is
1 modulo 16. Indeed ord_r(2) is divisible by 8, making 2 a square
modulo r, so the order divides (r−1)/2.

Each odd chain contributes less than 2/(x−1) to log abundance
at head x. A Mersenne head x=2^t−1 has t prime, by factorisation
and the impossibility of a proper odd prime power one below 2^t.
Neither 3 nor 7 can occur as a head. The chains 3,5,9 and
7,13,25,49 repeat a base at their last displayed term and have
no eligible end base before that term. Hence the Mersenne total
is bounded by

    Σ_{odd t≥5} 2/(2^t−2) ≤ (16/15) Σ_{odd t≥5} 2^(1−t) < 0.089.

The free heads x=2r−1 with r outside T and x prime contribute
less than 0.339 by the prime-pair estimate in Moving37. For a
proper power x=b^d, b an odd prime, d must be a power of two,
since an odd divisor above one would factor r=(b^d+1)/2.
Here x≡1 mod 32. For d=2 this gives b≡±1 mod 16. Summing over
both progressions b=16j±1, j≥1, costs at most

    Σ_{j≥1} 4/(224j²) < 0.030.

For d≥4, b=3 requires d≥8 by the congruence. Bounding by all
integer exponents from these thresholds onwards costs at most

    (625/624) [3^(−7) + (5/2)(5^(−4) + ∫_5^∞ u^(−4) du)] < 0.012.

Indeed 2/(b^d−1)≤(625/624)2/b^d and 2b/(b−1)≤5/2 for b≥5.

Every remaining head has x+1=2^t v, t≥1, v>1 supported on T.
This includes the free heads with r in T. Count each pair once.
Since v≥17 the total is at most

    (17/16) Σ_{t≥1} 2^(1−t) Σ_v 1/v
      = (17/8) (∏_{q∈T}(1−1/q)^(−1)−1)
      ≤ (17/8) (exp(17S/16)−1) < 0.182.

For a=4 there are at most five odd chains and each head is at
least 31 by the preceding exclusions. The total including the even
singleton is at most 5/15+1/16<ln 2. For a≥8 adding the even
singleton costs less than 0.004. Thus log abundance
is below 0.089+0.339+0.030+0.012+0.182+0.004=0.656<ln 2,
a contradiction.
