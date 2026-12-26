# A strict cost for a large return through a cubic seed

All logs are binary. Let p,q be odd primes, p|2^a+1, q|p²−p+1,
q+1=2^t D with D odd, and 1≤t≤a. Put w=log p, d=log D.
Then unconditionally

    w+d+a−2t ≥ a/1003 − O(1).                                    (1)

The strict linear saving over the cubic seed comparison in
[SimpleSize](SimpleSize.md) uses neither abc nor the surface
argument. The constant is chosen for room in the estimates.

## The two integer quotients

Put z=a−t, Z=2^z, K=(p²−p+1)/q. Reducing Kq modulo p after
multiplication by Z shows that

    λ = (K(D+Z)+Z)/p

is a positive integer. K is odd, and so is λ. Reducing the
quadratic modulo K after multiplying by λ² gives

    K | N = Z²−λZ+λ².                                            (2)

Let h=max(4,ceil(log λ),ceil(d)), U=2^h. We prove z<200h.
Assume the contrary. Define A=λ²D 2^(t−2z). Substituting
λp=K(Z+D)+Z into p²−p+1=Kq gives exactly

    A = K(1+D/Z)² + (2−λ/Z)(1+D/Z) + λ²/Z² + N/(KZ²).             (3)

In particular K≤A≤8K, N≤2Z² and K≤2Z². The following cases
exhaust K. All estimates use Z≥U^200 and U≥16.

### K≤U^10

The rational A has denominator ≤U³ since A≥1. By (3),

    |A−K−2−1/K| ≤ 10 U^12/Z.

The difference must vanish, since its denominator is at most
U^13. But after multiplication by KZ² its value is

    (K+1)(2KD−λ) Z + (KD)²−λKD+(K+1)λ².

The linear coefficient is a nonzero integer by parity and the
constant term has magnitude below U^25. This is impossible.

### U^10<K<Z/U^10

Equation (3) gives |A−K−2|≤10KU/Z+2/K<1.
Since A>U^10, the exponent t−2z is positive. Thus A is an even
integer whereas K+2 is odd, impossible.

### Z/U^10≤K≤ZU^10

Write B=A/Z=λ²D 2^(t−3z). Equation (3) gives

    |K+2−B(Z−2D)| ≤ 30 U^13/Z.

Indeed multiply (3) by 1−2D/Z, using
(1+x)²(1−2x)=1−3x²−2x³. Since U^(−10)≤B≤8U^10,
the denominator of B is at most U^13, so equality K+2=B(Z−2D)
is exact. Write B=b/c in lowest terms with b,c≤U^24.
Then bZ≡2bD+2c modulo K. By (2), K divides

    (2bD+2c)²−λb(2bD+2c)+λ²b².

This positive integer is less than U^55, contradicting
K≥Z/U^10.

### K>ZU^10

By (3), |A/K−1|≤6U/Z, so

    |N/K−Z²/A| ≤ 10 U Z/K < 10/U^9.

As A≤16Z², the denominator of Z²/A=2^(4z−t)/(λ²D) is at
most 16U³. By (2) we must have N/K=Z²/A. Substitution of
K/A=N/Z² into (3) now gives

    |1−(1−λ/Z+λ²/Z²)(1+D/Z)²| ≤ 5/A.

The absolute value on the left is at least
1/Z−10U^4/Z², since 2D−λ is a nonzero integer. This exceeds
5/A and finishes the contradiction.

## Converting to the linear saving

For any z≥0, K≤2p²/(2^t D) and K≥1 imply λ≤6pZ/2^t.
Consequently h≤w+d+z−t+8, and w≥t−z−3. Also
2w−t−d−1≤log K≤2 max(z,h)+2 by (2).
It follows that t≤4z+3h+9 and a≤5z+3h+9≤1003h+9.
This proves (1).

## Five simple odd primes

Assume only the rational abc input of [SimpleSize](SimpleSize.md).
For a unitary perfect n with exactly five simple odd primes and
the fifth prime q outside the divisors of 2^a+1,

    log n ≥ (5+1/1003)a − o(a).                                  (4)

This is weaker than the conditional geometric bound of
[ResidueFlow](ResidueFlow.md), but uses no geometric input.

We may assume log n=O(a). If t=ν₂(q+1)≤a/3 the six-minus-two
estimate in SimpleSize suffices. Otherwise the unique supplier
p has odd exponent e≥3, by the four fixed simple successors
and q≡3 modulo 4. For a nonseed supplier use the 21/4 result
of SimpleSize. For a seed supplier that note gives, retaining d,

    log n ≥ 6a−2t+(e−2)w+d−o(a).                                 (5)

Here t≤a because the fixed simple primes use seven binary copies.
If q|p+1, the calculation defining λ works with K=(p+1)/q.
It gives p≤K(D+Z)+Z≤12pZ/2^t, hence t≤a/2+O(1).
Since w≥t−O(1), (5) suffices. For e=3 the remaining case is (1).

For e≥5 rational abc at p^e+(k+1)=k 2^t D, k=(p^e+1)/q,
gives ew≥2et/(e+1)−o(a) as in SimpleSize. For e≥7 this
gives (e−2)w≥5t/4−o(a), sufficient in (5).

For e=5 put f(X)=X⁴−X³+X²−X+1, K=f(p)/q. As before
λ=(K(D+Z)+Z)/p is integral, with log λ≤3w+z−t+O(1).
Now K divides λ⁴ f(Z/λ), a positive integer. Put
b=3w+d+z−t, the excess over 5a in (5) before errors.
Since w≥t/3−o(a), both z+d≤b+o(a) and log λ≤b+O(1).
Therefore

    t/3−d−o(a) ≤ log K ≤ 4b+o(a).

Together with z+d≤b+o(a) this gives a≤15b+o(a), proving (4).

## Combining the five-prime cases

Consequently under rational abc, **every** five-simple-prime
candidate satisfies

    log n ≥ 5a + Ω(a (2/3)^k / k),   k=ceil(√(2 log a/log(3/2))).

If q is a seed this is the unconditional [iterated descent](IteratedCubicDescent.md).
If q is a nonseed, (4) gives an eventual positive linear saving
which dominates this sublinear term. No quantitative error term
for abc is required. The unconditional bound when q is a nonseed
congruent to 3 modulo 4 with large t is still open here.

[Exact controls](check_cubic_seed_return.py) check symbolic
expansion, both integer quotients and sample boundary estimates
([output](cubic_seed_return.log)). They do not verify the external
abc input or constitute a formal proof.
