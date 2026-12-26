# A fixed abundance contribution outside direct returns of power-of-two order

Let n be unitary perfect, a=ν₂(n) and e_p=ν_p(n). An odd prime p
is simple if e_p=1. Say an odd recipient r of p (so r divides p+1)
returns directly if p divides r^e_r+1. Define S as the simple p
having an odd recipient r that either

* does not return directly, or
* returns directly with ord_p(r) divisible by an odd prime.

**Unconditional bound.** With natural logarithms,

    Σ_{p in S} 1/p ≥ Σ_{p in S} log(p(p+1)/(p²+1))
                     > 7/50     for a≥7.

For a≥7 even after deleting any one member of S the remaining
reciprocal sum exceeds 1/300. Thus at least two such primes are
necessary. For a≥6 without deletion one can use 1/8, and for a≥4 one can use 1/12.
In particular when all split odd primes have power-of-two
exponents the entire required contribution comes from simple
primes with a one-way direct payment. Indeed any returning r must
split. Otherwise r^e_r divides (p+1)/2, giving r^e_r+1<p for
p>3. The prime 3 has no odd recipient. The order in a return
divides 2e_r, so an odd factor of the order divides e_r.

The result does not exclude longer indirect returns. The test
concerns individual simple primes and only their direct recipients.
No assumption on the number, size or exponents of the other primes
is needed.

## Why only two sparse families remain

For simple p outside S, if p+1 is a power of two then p is a Mersenne
prime. Otherwise write p+1=2^t ∏ r^h. For each odd prime r here
ord_p(r) is a power of two. The product modulo p is the inverse
of 2^t. Hence ord_p(2^t) is also a power of two.

If t≥2 then p≡3 mod 4, so the order divides two. Thus p divides
2^t−1 or 2^t+1. This is impossible since p+1≥3·2^t.
It follows that t=1 and p divides a Fermat number
F_i=2^(2^i)+1, since ord_p(2)>1 is a power of two.

Of 3, 5 and 17 at most one can be simple outside S. Both 5 and
17 would need a return from 3. But ord_5(3)=4 and ord_17(3)=16,
forcing respectively ν₂(e_3)=1 and 3. Neither return works if 3
is simple. Of their three correction factors R(p)=p(p+1)/(p²+1)
the largest is R(3).

## Bounding the reciprocal tail

The [exponent-one abundance comparison](GlobalObstruction.md)
gives

    2/(1+2^(−a)) < (12/π²) ∏_{simple p} R(p).

For the contribution from outside S, including the factor 12/π²,
start with the upper bound

    B = (12/3.14²) ∏_{p=3,7,31,127,257,65537,641,6700417} R(p).

This covers all Mersenne primes of index below 11 and all factors
of F_0 through F_5 by the preceding exclusion. We use π>3.14.
The sum of log R(p) from Mersenne indices m≥11 is at most
Σ_{m≥11} 2^(1−m)=1/512.

Every prime factor p of F_i for i≥6 is 1 modulo 2^(i+2).
Indeed ord_p(2)=2^(i+1), giving p≡1 mod 8 so 2 is a square
modulo p and the order divides (p−1)/2. There are at most 2^i
distinct factors by size. For 6≤i≤15 test all p=1+j·2^(i+2)
with 1≤j≤10000 for divisibility by modular exponentiation.
Include even composite divisors in the upper bound. The remaining
reciprocal sum is at most 2^i/(10000·2^(i+2)) per i.
For i≥16 sum over the first 2^i possible j. Their combined
cost is bounded by

    Σ_{i≥16} (1+i log 2)/2^(i+2) < (1+17·0.7)/2^17.

Let t₀ be the sum of all tail bounds including the Mersenne part.
The [exact computation](check_dyadic_reciprocity.py) verifies
B exp(t₀+c)<2/(1+2^(−a)) for each stated pair (a,c), using
exp(x)≤1+x+x²/(2(1−x/3)) for 0≤x<3 by the exponential series.
This proves the result by monotonicity. The [output](dyadic_reciprocity.log)
prints rounded numbers only after the rational comparisons are defined.


The one-deletion assertion follows by multiplying B by R(5) and
using c=1/300 at a=7 in the same comparison. Indeed 3 is never in S
and R(p) decreases for p≥5. This allows removal of any single prime,
including the one contributing the largest weight.
