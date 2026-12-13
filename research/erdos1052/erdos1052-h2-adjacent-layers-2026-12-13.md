# Two successive prime steps force a non-Mersenne or repeated payment

Let x > 1 be odd and ℓ,m odd primes (possibly equal). Assume either
x ≡ 3 modulo 4 or v₂(ℓ−1)=v₂(m−1). Set

    H = (x^(ℓm)+1)/(x+1).

It is impossible that H is both coprime to x+1 and a product of
distinct Mersenne primes. Together with the linked result below, for any odd base p > 1 and
odd composite e, the odd part of p^e+1 cannot be a product of distinct
Mersenne primes. This includes bases 3 modulo 4 left out of the
[single-power obstruction](erdos1052-h2-mersenne-obstruction-2026-12-13.md).
It does not exclude p=3,e=3, whose odd output is 7.

## Proof

Assume both conditions. We may interchange ℓ and m. Write
C(y)=(y^ℓ+1)/(y+1). Both C(x) and C(x^m) divide H and exceed one.
For y=x or x^m, C(y) is coprime to y+1 since x^(ℓm)+1 has squarefree
odd part away from x+1 and H is coprime to x+1. Thus every prime
q dividing C(y) has ord_q(y)=2ℓ. In particular if q=2^i−1 then

    ℓ divides 2^(i−1)−1.                                      (1)

For any product of distinct Mersenne primes the parity of the number
of factors is determined modulo 4. With an even number the smallest
index equals v₂(product−1), with an odd number it equals v₂(product+1).
This follows by expanding the product of 1−2^i and taking the unique
term of least positive binary exponent.

For both choices of y, even-exponent lifting gives

    v₂(C(y)−1) = v₂(x−1)+v₂(ℓ−1)−1.

If x is 1 modulo 4, consider instead the two successive factors
C(x) and (x^(ℓm)+1)/(x^ℓ+1). The same formula applied to the second
factor with prime m gives the same valuation, at least two, by the
hypothesis on ℓ,m. Thus they have the same smallest index, impossible
since their product H is squarefree.

Now x is 3 modulo 4. If v=v₂(ℓ−1) ≥ 2, the smallest index in C(x)
is v, contradicting (1) because ℓ ≥ 2^v+1. By symmetry both primes
are 3 modulo 4. Take ℓ ≥ m. The two products C(x), C(x^m) are each
3 modulo 4. Put t=v₂(x+1) ≥ 2. At y=x and x^m one has

    C(y) ≡ ℓ − binom(ℓ,2)(y+1) mod 2^(2t).

The binomial coefficient is odd. Also v₂(x^m−x)=t+1 by lifting
since v₂(m−1)=1. Thus v₂(C(x^m)−C(x))=t+1. At least one of the
two smallest indices v₂(C(y)+1) is at most t+1. If v₂(ℓ+1) < t,
both indices equal v₂(ℓ+1), contradicting (1). If v₂(ℓ+1)>t,
both equal t, again impossible. Hence ℓ ≥ 2^t−1. For the index
i ≤ t+1, (1) implies ℓ ≤ 2^(i−1)−1 ≤ 2^t−1. Equality forces
i=t+1 and ℓ=2^t−1. Both t and t+1 must be prime, so t=2,
i=3 and ℓ=m=3.

Finally 7 must divide C(x) or C(x³). Every prime q of C(x³) has
ord_q(x)=18 since ord_q(x³)=6. Therefore q cannot be 7, and
q=2^j−1 implies 9 divides 2^(j−1)−1. As 2 has order six modulo 9,
j ≡ 1 modulo 6, giving q ≡ 1 modulo 7. Hence C(x³) ≡ 1 modulo 7.
But 7 divides C(x), so x³ ≡ −1 modulo 7 and C(x³) ≡ 3 modulo 7.
This finishes the proof.

## Simultaneous exponent budget

For an even unitary perfect n let s=2^a+1, T the odd bases outside s
and W=n/(2^a s ∏_{q in T}q). Let B count the non-Mersenne primes
in T. Write e_p=2^h u with u odd for each odd base p. The following
charges summed over p are at most B+Ω(W), with Ω counting prime
factors with multiplicity:

* For h positive charge 1+Ω(u).
* For h zero and p ≡ 3 modulo 4 charge floor(Ω(u)/2).
* For h zero and p ≡ 1 modulo 4 charge the larger of 1[u>1] and
  Σ_v floor(b_v/2), where b_v counts the prime factors ℓ of u
  with multiplicity having v₂(ℓ−1)=v.

Indeed the product of odd successor parts is W ∏_{q in T}q. Reserve
one occurrence of each Mersenne prime in T, choosing its earliest
occurrence in a list of the factorisations below, and count all
other copies as payments. For even exponents begin at p^(2^h)+1
and multiply the exponent by each prime factor of u in turn. Each
step quotient is odd and exceeds one. The initial odd part also
exceeds one. All odd output primes are 1 modulo 4 by the square
root of −1, so each stage pays.

For odd exponents begin with the odd part of p+1 and group the prime
steps in consecutive pairs, matching valuations in the 1 modulo 4
case. Any pair without a payment would be a product of distinct
reserved primes, coprime to the preceding successor by earliest
occurrence. This contradicts the theorem. The extra lower bound of
one in the 1 modulo 4 case follows from the single-power obstruction
for the whole row. No payments are reused across rows.

This bounds exponent complexity but leaves B and W unrestricted.
The script experiments/h2_adjacent_layers.py checks the local formulas,
paired exclusions and small row counts. It is separate from the proof.
