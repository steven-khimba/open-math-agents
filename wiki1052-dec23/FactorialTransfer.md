# A factorial lower bound for unused odd payments

Let n be unitary perfect. Write a=ν₂(n)=km with k a power of
two and m odd. Put h=Ω(m), counting prime factors with multiplicity.
Use the payment selection in [LayerFork](LayerFork.md), including
its convention that Q counts only unselected odd payments from
2 and reached vertices. No bound on Q is assumed. All logs are
binary.

**Result.** Put W=1 except in the single case m=ℓ^h with ℓ an
odd prime dividing 2^k+1, in which case put W=m. As h tends to
infinity, uniformly in the choice of payments,

    3 log Q + 2 log W ≥ 2h log h − O(h log log h).                 (1)

For the convention stopping at every split odd prime, as well as
the one stopping at every repeated odd prime, we get the stronger

    log Q + log W ≥ h log h − O(h log log h).                      (2)

In particular **Q exceeds every fixed power of a** whenever
h log h / log a tends to infinity. For a=ℓ^s with ℓ a fixed odd
prime this gives Q≥s^((2/3−o(1))s), or Q≥s^((1−o(1))s) with
either stopping convention. The same superpolynomial conclusion
holds for the product over odd primes of their full powers divided
by their largest incoming payments, by selecting those payments.
The contribution from outside the reached forest need not be counted.
In particular the product of q^(ν_q(n)−1) over split odd q has
the same lower bound as in (1). Indeed selecting the largest input
leaves nothing at nonsplit q, and removes at least one copy at every
split q. This consequence is independent of the selected forest.

For odd a the correction is harmless even for a power of 3,
and the proof below is elementary without a large finite search.
For even a we use the local result in [LongStem](LongStem.md).
These estimates do not require a fixed set of receiving primes.
They do not control exponents with few odd prime factors and
allow arbitrarily large Q.

## 1. The identities

As in [LayerDensity](LayerDensity.md) use any a=bc with c odd,
F_d=Φ_(2d)(2^b), N_d=bφ(d), g_d=bd/rad(d), d|c. Write
Λ_d=2^N_d/F_d and group the reached vertices by their root's
index ord_r(2^b)/2. Write A_d for the product of 1+1/X_v in
that group, S_d for the sum of its binary costs and J_d for the
product of the full powers divided by their selected incoming
payments. Here each root uses the entire selected payment from
2. Empty products are 1. We have

    Σ (A_d−1) ≤ 1,      ∏ J_d < 2Q,      gcd(J_d,J_e)=1 for d≠e.

The first follows by expanding the total abundance, the second
by cancellation in Section 1 of LayerFork, and the third from the
disjoint vertex bases. The coprimality is important.

To get the actual product of root payments, a selected prime r
of the seed moves its later copies back to its first index i.
They are at i r^j|c for j≥1, one each, by lifting. Unselected
seed payments are left in their original factors. Discard indices
that gain copies. At every remaining index let δ_d be the product
of copies lost to earlier indices. Let V_d count all unselected
odd payments from this group's rows and its unselected seed
portion in F_d. Thus ∏ V_d divides Q. The root payment product
is F_d divided by δ_d and the unselected seed portion. Cancelling
the selected outgoing payments inside the group gives

    A_d = Λ_d R_d,    R_d = 2^(S_d−N_d) O_d/J_d,   O_d=δ_d V_d.   (3)

All O_d and J_d are odd. In both stopping conventions every
selected payment is whole, so J_d=1.

## 2. Finding h−o(h) usable indices

Let w=ω(m), the number of distinct prime factors. We choose at
least h−O(√h log log h) indices in one decomposition with

    g_d ≥ max(13,000,000, 4 log h),      ∏ δ_d ≤ W,

at which R_d=1 with J_d=1 is impossible. We can truncate the
list at h. The construction is asymptotic.

* If w≥√h, multiply k by one copy of each of floor(w/2) distinct
  primes of m to form b. The remaining c has at least ceil(w/2)
  distinct primes. Use squarefree d|c with an even number of prime
  factors, including d=1. There are at least 2^(ceil(w/2)−1)
  candidates. At most 2w indices can be affected by moves among
  these candidates, since for each r|c there is at most one
  gaining index and only i r can be a squarefree losing index.
  Discard affected candidates first, then choose h from those
  remaining, possible since 2^(ceil(w/2)−1)−2w≥h eventually.
  Here g_d=b is large.

* If w<√h take b=k. For each ℓ|m use j=2,...,ν_ℓ(m), discarding
  j with kℓ^(j−1) below the displayed threshold. This discards
  O(w(1+log log h)) choices including the first powers. Normally
  take d=ℓ^j. Its only possible lost copy is ℓ, requiring
  ord_ℓ(2^k)=2, that is, ℓ|2^k+1. If this happens and w≥2,
  take d=ℓ^j r instead, for any one other prime r|m fixed for ℓ.
  This cannot lose ℓ, whose first index is 1. It can lose r
  only if the first index of r is ℓ^j. Discard all such losses,
  at most w indices in total. The chosen d are distinct because
  ℓ is the unique base with exponent at least two. In all cases
  discard gaining indices, at most w. The only possible remaining
  losses are powers of the sole base in the exceptional case
  defining W. Their product divides W. In this construction
  g_d=kℓ^(j−1).

For even ω(d), the Möbius expansion in LayerFork gives
F_d/2^N_d=1+2^(−g_d)+O(2^(−2g_d))>1. Hence R_d=1 would imply
A_d<1. The remaining indices are pure prime powers d=ℓ^j. If
J_d=R_d=1 then O_d=1 by oddness. Every supplied vertex in the
group receives a whole power, all its odd outputs go to its
children and the product at the roots is exactly F_d. Exclude
the at most 12,600,000 groups containing a prime base that small.
The local claim in LongStem now requires g_d to have at least
77,926 different odd prime factors. It has only one.

For odd a there is a short direct argument for these last indices.
Write x=2^g_d. Then A_d=(1+1/x)/(1+x^(−ℓ)), and every row
exceeds x. Terminal powers must be Mersenne primes. Their indices
are odd primes greater than g_d, hence start no earlier than
g_d+2 since g_d is odd. Choose one child of each nonterminal.
The chosen edges partition the vertices into paths ending at
distinct terminals. Moving up from a child y the parent is at
least 2y−1, so a path ending at y has reciprocal sum at most
2/(y−1). Thus ln A_d≤(2/3+o(1))/x by the geometric series over
indices g_d+2,g_d+4,..., contradicting ln A_d∼1/x.

## 3. Counting near powers of two

Put K=floor(h/(log h)^3). Discard indices with
A_d−1>1/(16K), losing at most 16K. The uniform expansion for
Λ_d and the size of g_d imply

    |2^t O/J − 1| ≤ 1/(4K),     t=S_d−N_d, O=O_d, J=J_d.         (4)

When J=1 we must have O≥K. Indeed the ratio is not exactly one,
and if t<0 the denominator 2^(−t) is at most 2O. If t≥0 the
ratio is integral.

Among indices with J>1, all but O(K log K) have either O≥K or
OJ≥K². To see this, fix 1≤O<K and consider J<K²/O. Then
1/2≤2^t O≤2K²/O, allowing O(log K) integers t. For each, the
integer J lies in an interval of length at most K/O by (4),
since |2^t O−J|≤J/(4K). Thus the number of possible J for this
O is O((1+K/O) log K) by a crude bound. To save one logarithm,
use instead |2^t O−J|≤2^t O/(2K). Summing the lengths over t
costs O(K/O) by geometric summation, plus O(log K) for rounding.
Sum over O<K. Each J>1 can occur at most once by coprimality.
This proves the assertion, including when the ratio is exactly 1.

Consequently O²J≥K² at h−O(h/log h) indices. Summing logs gives

    2h log h − O(h log log h)
        ≤ Σ (2 log O_d + log J_d)
        ≤ 2 log(WQ) + log(2Q).

This proves (1). When all J_d=1 the last term can be omitted,
giving (2). The key point is that even with changing, arbitrarily
large prime bases, the extra factors in J cannot be reused across
the separate indices.

## 4. A separate bound for many distinct prime factors

As w=ω(m) tends to infinity, we also have

    log Q ≥ (1/3−o(1)) w 2^w,                                    (5)

with 1/2 in place of 1/3 under either stopping convention.
Indeed let p be the largest prime divisor of m, take b=kp and
c=m/p. Use any w−1 distinct primes in c and their 2^(w−1)
squarefree products. Here g_d=kp throughout. Since p/w tends
to infinity by the elementary prime counting bound, the scale
condition in Section 2 holds with h replaced by t=2^(w−1).
Discard at most 2w indices for later copies and the bounded
number of small-base groups. All other indices exclude J_d=R_d=1
by the same two sign tests, since g_d has only one odd prime
factor. Use the counting argument of Section 3 with t in place
of h and no correction cost. This gives
3 log Q ≥ (2−o(1)) t log t and proves (5).

For example if Q≤a^K with K fixed, (1) and (5) require both

    h log h ≪_K log a,     w 2^w ≪_K log a.

These implications use log W≤log a. When w stays bounded the
second inequality is automatic. For odd a the version of (5)
also uses only the elementary odd-g test. At a squarefree index
of negative sign the exact formula for the prime-power index is
replaced by A_d=1+1/x+O(1/x³), x=2^g_d, by Möbius inversion.
This still excludes every odd X≤x−1 since 1+1/(x−1) is larger.
The same terminal sum then gives the contradiction.

## Checks and scope

[Exact tests](check_factorial_transfer.py) cover the identities,
index selection and counting step ([results](factorial_transfer.log)).
The five actual examples cover 2,051 identities and have no
moved copies. A separate
synthetic case using 2^9+1=27·19 tests both gains and losses. The
tests also enumerate 54,867 dyadic intervals with K up to 2,048.
[Lean](FactorialTransfer.lean) checks removal of the cyclotomic
factor from the tolerance, the interval width, uniqueness and the
per-index cost ([axioms](FactorialTransfer.log)). The general
estimates are written arguments. The negative-layer
input for even exponents inherits the verification scope of LongStem.
