# A mixed-output bound for repeated rows

Allow arbitrary odd residual factors U,V alongside the distinct
Mersenne primes M_i = 2^i−1. For odd p>1, odd e≥3 and t=v₂(p+1)
write

    p+1 = 2^t U ∏_{i∈A} M_i,    C(p) = (p^e+1)/(p+1) = V ∏_{i∈B} M_i

with A nonempty and disjoint from B. The residuals may have common
factors with the displayed primes. Put k=min(A∪B). Then

    k ≤ e (t+4+log₂(UV)).                                    (1)

This also works for any odd divisor e≥3 of the actual exponent, using
only the factors appearing in the corresponding smaller successor.

## Two comparisons

Suppose (1) fails. Set y=(−1)^|A| 2^t U−1. Since C is an integer
polynomial, C(y) ≡ (−1)^|B| V modulo 2^k. Its absolute value is
at most e(2^t U+1)^(e−1), so |C(y)|+V < 2^k by the assumed failure.
Thus C(y)=(−1)^|B| V exactly.

Put b=t+Σ_A i, c=Σ_B i, H=U^(e−1), δ=2^(−k) and
P=∏_A(1−2^(−i)), Q=∏_B(1−2^(−i)). Both products lie in [1−2δ,1].
We have p/(2^b U) ≥ 1−3δ and 1/(p+1) ≤ δ. Therefore

    H(1−3eδ) ≤ C(p)/2^(b(e−1)) = V 2^(c−b(e−1)) Q ≤ H,

using p^(e−1) p/(p+1) ≤ C(p) ≤ p^(e−1). Consequently the dyadic
rational R=V 2^(c−b(e−1)) is at least 1/2, has denominator at most
2V, and |R−H| ≤ 4eδH < 1/(2V). Thus R=H. Oddness implies V=H.

For U>1 this is impossible because |y| ≥ 2U−1 and C(y) ≥ |y|^(e−1) |y|/(|y|+1)
give C(y)>U^(e−1). The same strict inequality holds for U=1 unless
y=1. In that case t=1, |A| even, V=1 and k>2 imply p ≡ 1 modulo 4.
The entire odd successor part is then a squarefree Mersenne product,
contradicting the [single-row theorem](erdos1052-h2-mersenne-obstruction-2026-12-13.md).

## Application with no assumption on residual size

Use the [weighted assignment](erdos1052-h2-weighted-size-2026-12-13.md)
for a unitary perfect n. Put w=log₂ W. Among repeated seed rows discard
those with an assigned child outside the Mersenne class counted by M.
At most N rows are discarded. For a remaining seed row r with odd
exponent choose e_r to be its smallest prime exponent divisor.
Factor r+1 and (r^e_r+1)/(r+1) as above, using assigned Mersenne
copies whenever available. This can be done by allocating the prime
copies of the full successor across the factors and the remaining
quotient. The two sets are disjoint, also across rows. The product of
all residuals UV divides W.

Let b count these rows with A nonempty. For each, t≤2 since r
divides 2^a+1 and cannot be 7 modulo 8. The distinct prime indices
k_r from (1) satisfy

    Σ k_r/e_r ≤ 6b+w.
    b² log(2+b) = O(E (b+w)) if every e_r ≤ E.               (2)

The second inequality uses the lower bound on the sum of b distinct
primes. Even without E,

    b³ log²(2+b) = O((a+1+w)(b+w)).                          (3)

Indeed (log₂ r) ≥ k_r−1 and ∏ r^e_r divides (2^a+1) W since the
bases are seed primes. Thus Σ e_r k_r ≤ 2(a+1+w). Apply Cauchy
to Σ k_r and use the distinct-prime lower bound again.

Rows with A empty have (r+1)/2^t paid entirely from W. Their number
is O(1+w/log(2+w)) since the r are distinct and 2^t≤4. For an even
exponent all odd output primes are 1 modulo 4 and therefore no
Mersenne assignments are possible in the retained rows. Their output
(r^exponent+1)/2 is entirely paid from W, giving the same count.
Finally every repeated nonseed base contributes at least one copy
to W, giving that count there too. In total the number of repeated
odd bases is at most

    N + b + O(1+w/log(2+w)).

For example, with bounded smallest odd exponent divisors the error
b in this formula is O_E(1+√(w/log(2+w))) by (2). The bound still
allows unbounded N and W. It is not a uniform proof of H2.

The exact script experiments/h2_mixed_outputs.py checks 4,755 mixed
assignments. None reaches equality in the polynomial congruence, so
560 synthetic evaluations separately check the strict comparison
with U^(e−1) and the exception at y=1.
