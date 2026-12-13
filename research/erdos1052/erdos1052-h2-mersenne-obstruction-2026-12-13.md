# A repeated power cannot have only distinct Mersenne outputs in the 1 mod 4 class

Let p > 1 be an integer congruent to 1 modulo 4 and e ≥ 2.
The odd part of p^e+1 cannot be a product of distinct Mersenne
primes, even allowing 3. Primality of p is unnecessary.

For even e every odd prime divisor has a square root of −1 modulo
it and is therefore 1 modulo 4. The odd part exceeds one since
p^e+1 is 2 modulo 4. This excludes even e.

## The smallest index in a cyclotomic factor

Suppose e odd and take any prime ℓ dividing e. Under the contrary
hypothesis both (p+1)/2 and

    C = (p^ℓ+1)/(p+1)

are products of distinct Mersenne primes, with disjoint supports,
since p^ℓ+1 divides p^e+1. Both products exceed one. Put
v = v₂(ℓ−1). By the even-exponent lifting formula,

    v₂(C−1) = v₂(p(p^(ℓ−1)−1)/(p+1)) = v₂(p−1)+v−1 ≥ 2.

Thus C has an even number of factors since each is −1 modulo 4.
Writing each as −(1−2^i), distinctness gives

    l = min {i : 2^i−1 divides C and is prime} = v₂(p−1)+v−1.

Indeed the term at the smallest index is unique modulo 2^(l+1).
At q=2^l−1 the order of p is 2ℓ: it divides 2ℓ, does not divide ℓ,
and is not two by disjointness. Hence ℓ divides 2^(l−1)−1.
In particular l cannot be 2, and l is an odd prime. If p is
5 modulo 8, then l=v+1, impossible since ℓ ≥ 2^v+1.

## The index bound for p congruent to 1 modulo 8

Now (p+1)/2 is 1 modulo 4, so it too has an even number of factors.
Write k for their smallest index. The same expansion gives
v₂(p−1)=k+1 and l=k+v. Factoring 2^(l−1)−1 into two factors gives

    2^v+1 ≤ ℓ ≤ 2^((k+v−1)/2)+1.

Consequently v ≤ k−1 and ℓ−1 ≤ 2^(k−1). If k=2, this forces ℓ=3,
but q=7 would require order six and p ≡ −1 modulo 3 implies
3 divides C=p²−p+1, violating disjointness. If k=3 then v=2 by
oddness of l, so ℓ=5 and l=5. In this case index 5 is unavailable
in (p+1)/2, whose second index is therefore at least 7.

## A real interval with no possible product

Write b=1+Σ i over indices in (p+1)/2 and z=2^(−k). Then

    p/2^b = ∏ (1−2^(−i)) − 2^(−b) ≤ 1−z.

For k ≥ 5 the indices after k are distinct odd integers at least
k+2, so their reciprocal powers sum to at most z/3. Also b ≥ 2k+3.
Thus p/2^b ≥ (1−z)(1−z/3)−z²/8 ≥ 1−4z/3.
Since p+1 > 2^(b−1) in this range, p/(p+1) ≥ 1−1/4096.
Consequently

    C/2^(b(ℓ−1)) > (p/2^b)^(ℓ−1) · p/(p+1)
                  ≥ (1−4/96)^16 (1−1/4096) > 1/2.

Here (1−4z/3)^(1/(2z)) decreases with z by concavity of log
and z ≤ 1/32. For k=3 the remaining indices contribute at most
1/96, b ≥ 11, and p+1 > 2^(b−1). The corresponding lower bound is

    (1−1/8−1/96−1/2048)^4 (1−1/1024) > 1/2.

On the other hand C < p^(ℓ−1), so the ratio is less than 1−z.
If c is the sum of indices in C, then

    1−z ≤ 1−2^(1−l) ≤ C/2^c < 1

by summing the geometric tail starting at l ≥ k+1. Both normalised
values lie strictly between 1/2 and 1, forcing c=b(ℓ−1), a
contradiction.

## Consequence for H2

Use the [weighted size notation](erdos1052-h2-weighted-size-2026-12-13.md).
Every repeated seed base r other than 3 consumes either an unassigned
copy from W or an assigned non-Mersenne row counted in N or the
assignment of 3. Indeed otherwise its odd output is a product of
distinct Mersenne primes greater than 3. The theorem excludes r ≡ 1
modulo 4 and the even exponent argument works for every odd base.
A remaining seed is 3 modulo 8 since 7 modulo 8 cannot divide 2^a+1.
At odd exponent its successor is four times that product. Each of
those Mersenne primes is 1 modulo 3, forcing 3 to divide r.

Thus at most N + Ω(W) + 2 seed bases are repeated. The exception
at 3 matters since 3³+1 = 4·7. This argument controls the number
of repeated seed bases, not their exponents or all simple seed rows.
It does not prove H2.

The exact checks in experiments/h2_mersenne_obstruction.py test the
numerical inequalities, valuation formula and small successors.
