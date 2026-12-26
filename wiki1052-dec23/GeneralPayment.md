# A size bound from every odd row

For unitary perfect n let a=ν₂(n), m be the number of distinct odd
prime factors and e_p=ν_p(n). All logs are binary. Put

    N=m²/(a+1),   L=max(0,log N),   H=L+log(1+L).

**Unconditional bound.** With an absolute constant,

    log n ≥ 3a + m H − O(m).                                         (1)

This raises the coefficient of m L in [Diffuse](Diffuse.md) from
2/3 to 1, saves a further m log(1+L), and removes dependence of
the error on the divisors of a. No bound on path count, multiplicity,
number of suppliers or size of n is assumed.

There is a stronger form. Split the odd primes into O and E
according as e_p is odd or even. For each p in O, split p^e_p+1
into the factors Φ_(2d)(p) for d dividing e_p. Let J_(p,d) be the
set of nonseed primes assigned to this factor by choosing one copy
of each nonseed prime from any supplier, as specified below. Set

    W = Σ_{p in O} Σ_{d|e_p} max(1, |J_(p,d)|).

Then

    log n ≥ 3a + Σ_{p in E} e_p log p + W H − O(m).                  (2)

In particular W≥Σ_{p in O} τ(e_p). The excess W−Στ(e_p) counts
additional children assigned to the same factors. The weighted
bound applies for every assignment, so the load may be concentrated
in whichever way gives the largest lower bound.

For example, if m∼c a/log a for fixed c>0 then (1) gives
log n ≥ (3+c−o(1))a. If equality holds to o(a), only o(m) odd
primes have exponent greater than one, and for **every** assignment
the total excess of assigned children beyond one per odd-exponent
factor is o(m). Indeed H∼log a, and apart from o(m) primes with
p<m/log m, each even exponent contributes at least (2−o(1))log a.
For odd e_p>1 use τ(e_p)≥2. The bound still permits arbitrarily
many large primes on very long paths.

## Packing the small odd parts

Write t_p=ν₂(p^e_p+1), b_p=(p+1)/2^t_p. The latter is integral
since t_p=1 for even e_p and t_p=ν₂(p+1) for odd e_p. We claim

    Σ_{odd p|n} (H−log b_p)₊ ≪ m.                                   (3)

For fixed t≥1, the number of b≤B with 2^t b−1 prime is
O(B/log(2B)) uniformly for B≥1. Apply the [one-residue upper
sieve](../uniform1052/Suppliers.md#obtaining-the-medium-prime-factors)
to b, forbidding the inverse of 2^t at each odd prime up to B^κ.
The primes below the sieve limit add at most B^κ. The coefficient
has no odd prime factors and need not be bounded.

Since Σ t_p=a+1, the number of b_p≤B is at most

    O(R B/log(2B) + (a+1)/R) ≪ √((a+1) B/log(2B))

by splitting at t_p=R and optimising over positive real R.
For L bounded the claim is immediate. Otherwise take B=2^(H−j)
for integral 0≤j≤H. Up to H/2 the last bound is O(m 2^(−j/2))
since 2^H=N(1+L). The remaining indices cost at most
O(H m 2^(−H/4)) together by monotonicity. Summing proves (3).
Omitting the sieve, the trivial count B proves the same result
with H replaced by L throughout.

## A charge even when there is no assigned child

Seeds are primes dividing 2^a+1. Assign one copy of each odd
nonseed prime q to one factor containing it. This is possible
because ∏_{p|n}(p^e_p+1)=2n. Use the factors above for p in O
and a single factor for p in E, stripping all powers of two.
For each such odd factor F put

    C(F) = F ∏_{q assigned to F} b_q/q.

It is integral. With A=∏_{odd p|n}(1+p^(−e_p)) and c the sum
of t_p over seeds, [the exact ledger](Diffuse.md#assign-exactly-one-copy)
gives

    n A 2^c = 2^(3a+2) ∏_F C(F) ∏_{q nonseed} q/(q+1).

Here A≤2 and c≤2m because primes 7 modulo 8 have odd order for 2
and hence cannot be seeds. Therefore log n≥3a+Σ log C(F)−O(m).

* At p in E every assigned q is 1 modulo 4 since −1 is a square
  modulo q. Thus t_q=1 and b_q/q≥1/2. This factor contributes
  at least e_p log p−1 minus its number of assigned children.
  All such losses sum to O(m).
* At p in O every occupied factor contributes at least the sum
  of log b_q over its assigned children. An empty initial factor
  d=1 contributes log b_p itself. Thus (3) allows H per child and
  H per empty initial factor at cost O(m), since no prime is
  charged more than twice.
* An empty factor at d>1 contributes at least φ(2d) log(p−1)
  by distances from the primitive roots of unity. It is odd since
  p^e_p+1 and p+1 have the same dyadic valuation. The total deficit
  below H is O(m) even though there may be many divisors per row.
  Indeed φ(2d)=φ(d)≥2 and φ(d)≥√d for odd d, by multiplying
  the prime-power bounds. A deficit requires p≤1+2^(H/2) and
  d≤H². So all deficits together are O((1+2^(H/2))H³)=O(m),
  using N≤m and H≤log m+log(1+log m).

This proves (2). For (1), every p in E contributes at least H
up to a total deficit O(m), again because only p≤2^(H/2) can
fail. Each odd-exponent row contributes at least one unit of W.

## A separate refinement for many seeds

With s seeds and k other odd primes paid by at least one seed,
choose a seed supplier for each of those k. At the coarser scale
of one factor per row, each nonseed row contributes H up to O(m)
total loss by (3), using its own b_p if empty. The seed estimate
of [Diffuse](Diffuse.md#why-a-seed-costs-twice) therefore gives

    log n ≥ 3a + (m−s) H + max(2s,k)L − O(m log(2D(1+L))),

where D=τ(oddpart(a)). Consequently in the equality example above,
s and k are both o(m), since log D=o(log a) by the divisor bound.

## Checks

The [integer controls](check_general_payment.py) replay the exact
factor ledger and the factorwise lower bounds on the five known
examples. They also test the odd cyclotomic inequalities on small
prime powers. See [output](general_payment.log). The asymptotic
bounds are written arguments.

## Charging binary returns beyond the seeds at the same time

Let S be the seed set, T the other odd primes, V=∏_{p in S}p^e_p/(2^a+1)
and R* the set of q in T dividing p^e_p+1 for **some** p in T.
This includes mixed supply from a seed and a nonseed. Then

    log n ≥ 3a + log V + (m−s)H + Σ_{q in R*} t_q − O(m).             (4)

In fact if h_p is the odd part of p^e_p+1, the exact identity is

    log n = 3a + log V + Σ_{p in T} log h_p + O(m).

To see this multiply ∏_T p^e_p by the binary row and ∏_S p^e_p,
using Σ_T t_p=a+1−c and the bounded abundance product. Assign
each q in R* to a supplier in T, once. For each p in T with
assigned children, h_p is divisible by their product, and

    log q ≥ t_q + log b_q − 1.

Without assigned children h_p≥b_p. Thus (3) gives (4).

Consequently at the equality scale m∼c₀ a/log a,
log n=(3+c₀+o(1))a with fixed c₀>0 we have log V=o(a) and
Σ_{R*} t_q=o(a). The seeds supply at most 2s binary units.
Hence a−o(a) binary units come from nonseeds whose **only**
suppliers are seeds. There are o(m) such nonseeds by the seed
refinement. For every fixed C>0 we can therefore require t_q>C log a
on these nonseeds with the same conclusion.

These large returns must moreover come almost entirely from simple
primes. Indeed Σ_T log h_p=(m−s)H+o(a) by the exact identity,
whereas Σ_T log b_p≥(m−s)H−O(m). Their difference is

    Σ_T log((p^e_p+1)/(p+1)) ≥ Σ_T (e_p−1)log p − O(m).

Thus repeated nonseeds have o(a) total log height, and their total
binary contribution is o(a). A simple prime has only one supplier,
so the remaining returns have a unique seed parent. This argument
does not require any geometric hypothesis.
