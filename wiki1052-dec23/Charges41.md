# Reducing the large free-head contribution to two cases

Keep the small reciprocal sum assumption and notation of
[Paths40](Paths40.md), with B=10^11. Logs here are natural.
Among its counted heads 2r−1, **more than 0.005 in log abundance**
is contributed by heads with 2r−1 prime and either

1. r³ divides Y=2^a+1, or
2. the exact block is r², the number s=(r²+1)/2 is prime, and
   either s is a repeated end base or (r²+3)/4 is prime.

In case 1 with r not dividing a, we have 2^(r−1)≡1 modulo r³
by lifting from the order at r. Thus this alternative requires
either prime divisors of a or primes with the indicated stronger
Wieferich congruence. Neither alternative has been excluded.

## Charging progressions to T

Write r^e for the repeated end giving rise to this free head.
Recall r≡1 modulo 12, r outside T, e=1+ν_r(Y). Its free chain
costs less than 1/(r−1). If 2r−1 is a proper power it must be
a square, since an odd exponent above one would make r composite.
Thus these heads cost at most Σ_{b≥447213} 2/(b²−1)<0.000005.

For a prime q in T and 1≤c<q, the r=c+kq with k≥1 and r,2r−1
both prime cost at most 40/q. In fact 1/(r−1)≤1/(kq).
Use [the elementary pair sieve](Moving37.md#an-explicit-tail-for-the-prime-pairs)
on 1≤k≤X with z=X^(1/4) and omit the sieving prime q.
The two forms have two distinct roots at each prime above three
other than q. Deleting q loses at most a factor 1+2/(q−2)
from G, by pairing each deleted term with its quotient index.
Thus the count is at most

    z + 18 X/((1−2/q)(log z)²) + z²(1+log z)².

Integrate the count against dX/X², using X up to exp(12) as
the trivial count bound, and q>10^8. The result is below 37.
Consequently all the pairs for which some q∈T below r divides
one of r+1, r²+1, r²+3 have total cost below 200·10^(−8),
by the five possible roots and the reciprocal assumption.

If e≥4 we already have case 1. For e=3 the odd quotient
(r³+1)/2 is divisible by (r+1)/2>1 and is not a prime power
by [the lifting argument](Core39.md#all-repeated-ends-at-mersenne-heads).
Thus r³ must be an active head. Any prime dividing (r+1)/2
is in T and below r, hence was charged above.

For e=2 the odd quotient is s=(r²+1)/2. If it has two distinct
prime divisors it forces an active head paying a prime below r,
also charged. If s is prime, either r² is a free head (so s
is a repeated end), or s is the preceding full block. In the
latter case its odd quotient is (r²+3)/4. Two distinct prime
factors again force a payment to T below r.

## Proper powers in the two quotients

For b^k=(r²+c)/D with (c,D)=(1,2) or (3,4), charge at most
1.001 D^(−1/2) b^(−k/2). For k=3 we have b≡1 modulo six
by the congruence on r. Put Y₀=(B²/D)^(1/3). The cubic charge
is at most

    1.001 D^(−1/2) (Y₀^(−3/2) + 1/(3√Y₀))

by integral comparison in that progression. For k≥5 put
Z=(B²/D)^(1/5). For b≤Z sum over odd k only, from the first
eligible one, at most 2.002/B per base. For b>Z geometric
summation over odd k and integral comparison cost at most

    2.002 D^(−1/2) (Z^(−5/2)+(2/3) Z^(−3/2)).

Even k for D=4 gives a difference of squares equal to three,
impossible here. For D=2 the equation r²−2v²=−1 has successive
positive solutions growing by at least a factor three in r.
Indeed the quotient of two increasing positive units r+v√2
of norm −1 has integral coefficients, norm one and value at
least 3+2√2. Recover r by taking half the difference of the
unit and its reciprocal. The charge is below 3/B.

The [arithmetic check](charges41.py) gives [loss](charges41.log)
below 0.000111 from all discarded cases together, leaving more
than 0.005 from the 0.00512656 lower bound in Paths40.
