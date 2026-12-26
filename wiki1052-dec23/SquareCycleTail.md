# The two remaining return patterns have a uniformly small tail

Write e_p=ν_p(n) in a unitary perfect n. All logarithms are natural.
Use the reciprocal pairs of [IndirectSquareCycles](IndirectSquareCycles.md).
For the two residual configurations there, **without any condition
on the number of suppliers**, we have

    Σ_{pairs with p≥T in those configurations} (1/p+1/q) ≪ 1/log T.   (1)

Here p<q. This applies even to every reciprocal pair for which some
forward path starts with a multiplier having no odd factor. The
number or size of odd factors on the reverse path is immaterial.

For **all** reciprocal pairs, counting each pair once, let S be
the set of their smaller bases. Put

    d_S(r) = #{p in S : r divides p²+1},
    H(M) = Σ_{r odd prime, d_S(r)≥M} 1/r.

For any fixed 0<b<1,

    Σ_{pairs with p≥T} (1/p+1/q) ≪_b exp(2H(T^b))/log T.             (2)

Thus if the sum on the left stays above δ>0 along a sequence
with T→∞, the primes receiving at least T^b payments **directly
from the smaller squares of these very pairs** satisfy

    H(T^b) ≥ (1/2) log log T − O_{b,δ}(1).

They are all 1 modulo 4 and have exponent at least T^b. None can
itself be a square row for large T. By the prime harmonic estimate
in that progression there must be at least T^c such primes for
some c=c(b,δ)>0. This localises the obstruction to payments
out of the squares themselves, without charging all suppliers in n.
The same proof of (2) works for any family of bases with e_p=2
if one counts each base once and defines d_S accordingly.

## A square sieve

In X≤p<2X put z=X^κ for a sufficiently small fixed κ>0.
For any subset R of primes r≤z congruent to 1 modulo 4, the number
of primes p for which no r in R divides p²+1 is at most

    O(X/log X) exp(−Σ_{r in R} 2/r) + O(√X).                        (3)

Indeed forbid 0 at odd primes through z and additionally the two
square roots of −1 for r in R. Apply the [Selberg upper bound](../uniform1052/Ancestry.md#a-uniform-sieve-for-the-chain)
with squarefree moduli ≤X^(1/8). There are at most three forbidden
classes at each prime, fewer than the modulus, and the mean log
modulus under the untruncated denominator weights is at most
3 Σ_{r≤z} (log r)/r ≤ (3κ+o(1))log X. Hence at least half the
weight remains for κ<1/48. The residue error is O(√X) as in
the linked quadratic form. The Euler product contributes the
ordinary prime factor O(1/log X) and an additional factor
∏_{r in R}(1−2/(r−1)), proving (3).

For the full set R the exponential is O(1/log X) by Mertens
in the fixed progression. One can also derive the estimate
Σ_{r≤z, r≡1 mod 4} 2/r = log log z+O(1) from the Euler product
of the character modulo four at 1+1/log z. Its L-value stays
bounded away from zero by the alternating series, the terms of
degree at least two are bounded, the change below z costs
O(Σ_{r≤z} (log r)/r / log z), and the tail beyond z costs
O(1) by the ordinary prime upper bound and partial summation.

## Proofs of the tail estimates

Every reciprocal partner sends a copy through its own disjoint
whole tree, so each p has at most two partners. It suffices to
bound four times the reciprocal sum of the smaller bases.

For (1) the first multiplier must equal two because ν₂(p²+1)=1.
Thus (p²+1)/2 is a prime power, either a whole intermediate or q.
If its base exceeds z use (3) with the full set. Otherwise,
for each candidate base r≤z and exponent i≤log₂(4X²+1), the
equation p²=2r^i−1 has at most one positive solution. This costs
O(z log X) more. The band therefore costs O(1/log² X) in
reciprocal weight. Sum over X=T·2^j, j≥0.

For (2) take κ<min(1/48,(1−b)/2) and R the primes in the full
set with d_S(r)<T^b. At most zT^b smaller bases pay any r in R.
All others are counted by (3), with the exponential increased
from the full-set value by at most exp(2H(T^b)). The reciprocal
cost of the exceptions summed over bands is O(T^(κ+b−1)).
This proves (2). In this argument one may even count d_S using
only p≥T. Moreover for large T every r in a band's sieve range
is smaller than the paired q and every forward intermediate.
It can only occur in the first multiplier, unless the first
intermediate is itself a power of r. In that case the first
power r^j>X divides p²+1, so p lies in at most two classes
modulo r^j>X by lifting the roots of −1. This costs at most
two p per r. Thus (2) even holds with d_S counting solely the
distinct smaller bases paying r as a side factor of a chosen
forward path (one path per smaller base).
