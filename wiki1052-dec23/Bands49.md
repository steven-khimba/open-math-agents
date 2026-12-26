# Many active paths when divisor levels have comparable sizes

Let a=ν₂(n)=2^v u with u odd, and let b be the number of active
heads of a unitary perfect n in the notation of [Core39](Core39.md).
Use binary logs. Assume the base-two Artin density input of
[Mass39](Mass39.md). There is no bound on b or on n/8^a.
No abc, Vojta or finite-cover input is used.

For each m dividing u put d=2^v m and L_m=φ(2d)=2^v φ(m).
For all sufficiently large D, take any set S of these divisors
with D≤L_m<2D. Then

    Σ_{active initial heads x} min(1,log x / D) ≫ |S|.           (1)

In particular, writing u=∏ r^j over its exact prime powers,

    b+1 ≫ τ(u) / (1 + √(Σ j² (log r)²)).                        (2)

The divisor count concerns only the odd part. A possibly enormous
common power of two does not enter the denominator. One may freeze
some prime-power coordinates and apply (2) to the varying part.
For a product of k distinct odd primes each ≤P the right side is
at least 2^k/(1+√k log P). The estimate can be weak for a prime power.

## Capacity of one path

Use maximal odd chains and the companion arrows of
[Spine33](Spine33.md#paths-and-their-total-size). For each m count
only primes p of exact order 2d in Φ_{2d}(2), with weight their full
valuation there times log p. These supports are disjoint, and the
weights are available in the binary payment 2^a+1. In particular
each p is a chain end base, and its weight is at most the log of
that end. The weight for each m is L_m+O(log(2d)) by lifting as
in [Levels46](Levels46.md). The cost at Mersenne starts is
O(d/(log d)^(3/2)) by Mass39 at exponent d. Other positions
on inactive paths and cycles have bounded sizes by Core39.
Since φ(2d)≫d/log log(3d), the active paths therefore carry
at least (1−o(1))Σ L_m uniformly.

On a contributing active path take the first selected base p.
Its contribution is at most log Φ_{2d}(2)≤2D+O(1) even if the
power in n is much larger. Also log p≤2D+O(1). The total log of
all repeated ends strictly after p is O(1+log p), by the geometric
decrease of nonterminal base logs every two steps and the repeated
end estimate of Spine33. Concretely a repeated q^e with preceding
base r satisfies q^e−1=2^k(r−1), 2^k≤e(q+1) by lifting, hence
e log q≪log r. The only possible simple end is terminal, and
its selected contribution is again at most 2D+O(1) by exact order.
This proves an O(D) cap per path without any Artin input.
A selected prime cannot recur at another m.

For the other cap, a path starting with head x has total end log
O(log x) by the same argument from its start, now using the
[Artin length bound](Defect30.md) for the first and any simple
terminal end. Taking the smaller cap proves (1).

## Concentrating divisors

Choose m uniformly among divisors of u. The exponent at each r is
independently uniform in {0,...,j}. Thus log L_m is v plus a sum
of independent variables log φ(r^i), each in [0,j log r]. Its
variance is at most Σ j²(log r)²/4. Chebyshev places at least
three quarters of the levels in an interval of length at most
2√(Σ j²(log r)²), with the constant case immediate. Partition
into unit intervals. Only absolutely boundedly many m have L_m
below the threshold for (1), since φ(m) tends to infinity.
Pigeonholing the remaining levels proves (2), allowing the
additive one for bounded counts.

## Unconditional version

Let M_long count Mersenne heads whose chain has more than H steps,
for any fixed H. Then b+M_long+1 satisfies (2) in place of b+1,
with constants depending on H. Indeed the bounded-length part
of Mass39 uses no density input. Each remaining Mersenne start
contributes at most 2D+O(1) directly, and all its companions are
already covered by Core39. Use only the O(D) cap on active paths.
This alternative does not assert that the long Mersenne starts
are rare.

The argument gives a lower bound, with no upper bound forcing
a contradiction when the active count grows.

## Closely spaced prime factors

Suppose k distinct odd primes r_i in [P,2P] divide u, with
no restrictions on multiplicity or other factors. Then

    b+1 ≫ 2^k/(1+k).

This also holds for b+M_long+1 under the unconditional alternative.
Indeed take squarefree products of subsets of these primes. In a
uniform random subset let J count the selected primes and let Z
sum log((r_i−1)/P) over them. Both have variance O(k), since
the summands of Z are bounded absolutely. A simultaneous Chebyshev
bound places at least half the subsets in O(1+√k) possible values
of J and O(1+√k) unit intervals for Z. Fix the most populated pair.
Then log L_m=v+J log P+Z lies in one unit interval, proving the
claim by (1) after discarding the bounded small levels.

If all r_i−1 lie within a multiplicative factor 2^(1/√k) of
each other, centre the logs at the least r_i−1 instead of P.
Now Z has bounded variance, improving the denominator to 1+√k.
The same proofs work when multiplying every selected m by a
common divisor of u coprime to all the r_i, subject to divisibility.
