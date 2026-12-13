# Distinct exponents for disjoint Mersenne outputs

Let p range over distinct odd primes with exponents e_p ≥ 2. Suppose
the odd parts of p^e_p+1 are squarefree products of Mersenne primes,
pairwise coprime across the rows. Then **the exponents are distinct
odd primes**. This includes rows with p=3 and with an output of 3.

## Separation

Even exponents and bases 1 modulo 4 are excluded by the
[single-row obstruction](erdos1052-h2-mersenne-obstruction-2026-12-13.md).
The [adjacent layers](erdos1052-h2-adjacent-layers-2026-12-13.md)
exclude composite odd exponents. Write ℓ for an exponent,
t=v₂(p+1) ≥ 2, D=(p+1)/2^t and C(p)=(p^ℓ+1)/(p+1).
The factors D,C(p) are coprime, and C(p)>1. By the single-step
calculation in the adjacent layers proof, ℓ is 3 modulo 4 and
the smallest index i of a Mersenne factor of C(p) satisfies

    i = v₂(C(p)+1),      ℓ | 2^(i−1)−1.

In particular i is an odd prime. Also t=v₂(ℓ+1): in the expansion
C(p)+1 ≡ ℓ+1 − binom(ℓ,2)(p+1) modulo 2^(2t), the binomial
coefficient is odd. If the valuations differed, i would be their
minimum, too small for the displayed divisibility.

Suppose two rows p,p' have the same ℓ. They have the same t and
different i,i' by disjointness. Hence

    min(i,i') = v₂(C(p)−C(p')) = v₂(p−p') = t + v₂(D−D').

For the middle equality, the divided difference of the integer
polynomial C at two odd integers is odd: modulo two it equals the
derivative at one, namely binom(ℓ,2) modulo two.

If D and D' have different numbers of factors modulo two,
v₂(D−D')=1. Otherwise it is the smallest index occurring in either
product, by expansion and disjointness. The two products cannot
both be empty since p and p' differ.

For odd t this forces v₂(D−D')=2 by parity, as 2 is the only even
prime index. But then ℓ divides 2^(t+1)−1 and ℓ ≥ 2^t−1. Every proper
divisor is at most (2^(t+1)−1)/3 < 2^t−1, and equality with the
whole number contradicts v₂(ℓ+1)=t.

For even t at most one D contains 3. A row without 3 in D has
D ≡ 1 modulo 3 since every Mersenne prime above 3 is 1 modulo 3.
Then p=2^t D−1 is divisible by 3, forcing p=3, t=2 and D=1.
The other D' must contain 3. Thus v₂(D−D') is 1 or 2, and the
odd minimum index must be 3. It follows that ℓ=3. But 3 divides
both D' and C(p') since p' ≡ −1 modulo 3, a contradiction.

## A cubic cost for repeated rows

For an even unitary perfect n use the
[weighted assignment](erdos1052-h2-weighted-size-2026-12-13.md).
Consider repeated odd rows whose odd successor parts consist only of
assigned primes q with q+1 = 2^t_q. Call their number b. These
outputs are disjoint squarefree Mersenne products by assignment.
For b>0 put j=ceil(b/4) and let P be the j-th prime starting at 2.
Then

    (b−3j+3) ((P−1)²−1) ≤ a+1,
    (b−3j+2) (P−1)² ≤ log₂ W.

Indeed each row has a distinct exponent ℓ. Also each row has an
index k with p ≥ 2^k−1: take an index in D if D>1 and otherwise
use p=2^t−1 itself, with k=t prime. Indices chosen from D are
distinct, as are those from the bases.
An index can occur in both classes, hence at most twice overall.
Discarding rows with k<P or ℓ<P leaves at least b−3(j−1) rows.

For each retained row, all factors of C(p) are assigned and their
combined dyadic cost is at least log₂ C(p) ≥ (ℓ−1) log₂ p − 1
by p+1 ≤ 2p. This is at least (P−1)²−1. Summing uses at most
a+1 since assignments are disjoint. Also all but at most one row
are nonseed: an odd t ≥ 3 gives p ≡ 7 modulo 8, impossible in
2^a+1, and an even t without 3 in D gives p=3. If one row has
3 in D and another is p=3, there could be two seed rows. However
an assigned 3 is necessarily nonseed, so in that case p=3 is not
a seed. Each retained nonseed contributes p^(ℓ−1) to W, proving
the second bound.

In particular b³ log²(2+b) = O(1+min(a,log W)) by the elementary
prime counting upper bound. The unrestricted number of repeated odd
rows is at most b+N+Ω(W), since each other row consumes an assigned
prime outside the Mersenne class counted by M or an unassigned copy.
The argument leaves N and W uncontrolled and does not settle H2.

The script experiments/h2_pure_collision.py checks the divided
difference and disjoint-index identities on 10,710 synthetic pairs
and the necessary valuation equality on small primes. These are
checks of intermediate claims, not examples of unitary perfection.
