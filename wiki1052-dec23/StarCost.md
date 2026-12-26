# A factorial lower bound from just the first two steps

**Correction.** The proof below of R≠1 makes a false inference about
the parity of the number of leaves. For example 13=2·7−1 is 1 modulo
4 and has one leaf. The two-term calculation for even cardinalities
does not justify applying it to every group. Use the stronger
[replacement proof](ManySeed2.md) for the asymptotic cost bound.
It changes the grouping and uses a real estimate. The old proof is
retained for reference, including its scope and finite checks.

**Elementary written theorem.** Let n be unitary perfect, a=ν₂(n)=ku
with k a power of two and u odd. Let T=τ(u), the number of divisors
of u. Put Y=2^a+1 and let S be its s distinct prime divisors (seeds).
For odd primes p dividing n put X_p=p^e_p with e_p=ν_p(n),
t_p=ν₂(X_p+1) and h_p=(X_p+1)/2^t_p. Use binary logs. Define

    J = (∏_{p∈S} X_p)/Y,       H = ∏_{q∉S, q odd in n} h_q,
    c = Σ_{p∈S} t_p.

Then uniformly as T tends to infinity,

    log(JH) ≥ (2−o(1)) T log T,                                    (1)
    log(n/8^a) + c ≥ (2−o(1)) T log T.                            (2)

There is no assumption on k, the number of primes sharing suppliers,
or the height. No abc or geometric theorem is used. By the
[size identity](ScaleDensity.md#exact-size-identity-and-a-growth-alternative)
n/8^a = J H 2^(−c) (Y/2^a)^2 ∏_S(1+1/X_p), proving the implication.
In particular, for log(n/8^a)≤o(T log T) one needs at least
(2−o(1))T log T distinct seeds for even a and (1−o(1))T log T
for odd a. Indeed c=s for even a and c≤2s in general, since a
prime 7 mod 8 has odd order for 2. This does not control bounded T
or exclude the possibility of many seeds.

The counting argument adapts [BinaryProfiles](BinaryProfiles.md).
Here the trees are cut off after the simple children of seeds.
The change permits counting every divisor index, even those with no
path to a split prime. A second step converts the price of unused
payments to (1) without losing a factor at repeated nonseeds.

## The first two binary terms

For each d dividing u put

    F_d=Φ_(2d)(2^k),   N_d=kφ(d),   f_d=F_d/2^N_d,   g_d=kd/rad(d).

The following obstruction is exact. No F_d is a product of rows

    2 ∏_{i∈I}(2^i−1) − 1,

where each I has positive even size, all indices are odd ≥3 and
they are distinct across the entire product. To see it, call the
two smallest indices i<j. Expanding each row as 2∏(1−2^i)−1 gives

    product ≡ 1−2^(i+1)−2^(j+1)   mod 2^(j+3).

Indeed every cross term uses at least i and j, and the next possible
index is ≥j+2. The two smallest indices may be on the same row.
By the cyclotomic product, with g=g_d and μ the Möbius function,

    F_d = ∏_{l|rad(d)} (1+2^(gl))^μ(rad(d)/l).

All indices l other than 1 are at least 3. Thus ν₂(F_d−1)=g
and equality would require g=i+1≥4. If μ(rad(d))=1 the first
sign disagrees modulo 2^(g+2). Otherwise

    F_d ≡ 1−2^g+2^(2g)   mod 2^(2g+2).

Now comparison after subtracting 1−2^g forces j+1=2g, but the
sign is wrong modulo 2^(2g+2). An empty product cannot equal F_d>1.

## Groups and costs

Assign each seed p to d=ord_p(2^k)/2. At each d take these seeds
as roots. Include as leaves **only** the nonseed primes q with
e_q=1 and q dividing h_p for one of the roots. These leaves have a
unique supplier by the product identity, so the groups are disjoint.
For a group let A be its product of 1+1/X, let J_d multiply the
excess powers X_p/p^ν_p(Y) at its roots, and put

    V_d = (∏_{roots p} h_p / ∏_{leaves q} q) ∏_{leaves q} h_q.

Thus the first factor counts unused copies from roots and the second
all odd outputs from leaves. Write V for V_d locally. We have
Σ(A−1)≤1, and the J_d multiply to J.

For a factor q of the unused root payments which is itself a seed,
charge log q for every copy to log J. A nonseed factor there must
have e_q≥2. Charge each such copy

    λ_q = log q − t_q/e_q.

This is positive. For even exponent t_q=1, and for odd exponent
at least three, t_q≤log(q+1)≤log q+1. In either case
λ_q≥(log q)/3. The sum for q is at most log h_q since at most
e_q copies occur. Charge each leaf's log h_q in full. If C_d is
the resulting total for the group then

    Σ C_d ≤ log(JH),        C_d ≥ (log V_d)/3.                     (3)

## Reduction to whole roots

Suppose log(JH)≤3T log T, which suffices. For each fixed K≥10
discard at most 3T/K groups with J_d>T^K. There are o(T) indices
d≤T^K. Indeed for any α>0 the number of divisors of u up to T^K
is at most T^(Kα) ∏_{p|u}(1−p^(−α))^(−1). The product is T^o(1)
because ω(u)≤log T and the individual log factors tend to zero.
Take α=1/(2K). As each root p≥2d+1, the remaining groups have
J_d=1. Each seed now receives its full power from 2.

As in [the first index accounting](LayerPayments.md#assign-all-copies-by-first-index)
discard O(ω(u)) groups gaining extra copies or at the first loss
of a prime. Explicitly, by lifting, a seed p of first index i
appears first in F_i and then once at every i p^j dividing u,
j≥1. Each loss prime is the largest prime of its index since i
divides p−1. Thus the product of root powers is F_d/L where L=1
or a single prime at its second or later loss. In particular L≤g_d
and there are O(1+log T) choices for L. Discard also the at most
one group containing 3. We obtain

    R = A f_d = 2^t L V,       t=Σ_{group} t_p−N_d.                 (4)

Here R≠1. Otherwise L=V=1. Every leaf has h_q=1 and is a Mersenne
prime with odd prime index. Each root has X_p+1 equal to 2 or 4
times the product of its leaves. The factor 4 forces 3|X_p since
each leaf is 1 mod 3. The factor 2 with no leaves is impossible.
With factor 2 we have X_p≡1 mod 4, so the number of leaves is even.
Distinct leaves give distinct indices. The product of root powers
would contradict the two-term obstruction for F_d.

## What small V forces

Fix 0<η<1/4. Among the retained groups with V≤T^6, outside o(T)
exceptions, both of the following hold.

* V≥T^(2−η).
* Some leaf has h_q≥T^(1−η).

Here are details of the counting to make explicit its uniformity
in k. Write g=g_d and Z=ceil(50 log T). Partition by L and, for
g≤Z, also by g, parity of ω(d), and primes ≤Z dividing d. For
g>Z keep just L and that designation. There are T^o(1) classes
using π(Z)=O(Z/log Z). The formula for f is the same Möbius
product as above with 2^g replaced by 2^(−g). We have 1/2≤f≤2
by bounding the positive and negative log sums separately
(the product of 1+2^(−j) over odd j is at most
(3/2)exp(1/6)<2). The variation within a class is O(2^(−Z)).
For fixed g and parity, if the first differing prime is l, the
difference in f has size comparable to 2^(−gl). Indeed the term
at l in the natural log has size ≥(15/16)2^(−gl), whereas all
subsequent odd terms together cost at most (2/3)2^(−gl) even
allowing coefficient differences of two. At fixed g the support
determines d. These are the [profile estimates](BinaryProfiles.md#locating-terminals).

Discard the o(T) groups with A−1>T^(−1+η/4). First consider
A−1<T^(−20). All R here in any one class coincide, since their
quotients are within O(T^(−20)) of 1 and have denominator ≤2T^6
after cancelling L and normalising the binary power. Hence V and t
are fixed there. For g>Z the nonzero |R−1| is at least 1/(2gT^6)
since R≥1/2. This dominates |f−1|, so A−1 is comparable to |R−1|.
For g≤Z choose the member minimising |R−f|. The distances to R
are comparable with the maximum of this minimum and the distance
to that chosen f, by the triangle inequality and minimality.
Consequently positive A−1 occupy O(1+ω(u)) intervals [z,1000z]
per class, increasing the absolute ratio if needed. There is at
most one empty group per class.

Every nonempty group has a terminal, either a leaf or a root without
children. Its smallest terminal X satisfies

    1/(A−1) ≤ X ≤ 16(1+log V)/(A−1),      X+1=2^j h, h|V.

Indeed a root with a child is larger than that child. Sum the
reciprocals at terminals with h>1 using their count ≤log V.
For h=1 the integers j are distinct and the reciprocal tail
is at most 4/X. Assign each nonterminal root to a different
child to bound the full reciprocal sum by twice the terminal sum,
and use A−1≤2 ln A. In each interval
there are O(log T) possible j per h. As τ(V)=T^o(1) uniformly
for V≤T^6, and the terminals are distinct across groups, the
entire tiny-difference case costs o(T) groups.

In the remaining case the smallest terminal is ≤T^22 for large T.
Instead of the earlier cutoff T^K for d we may discard d≤T^(K+23)
by the same divisor estimate. Thus that terminal is a leaf.
There are only O(T^(1−η) log T) such terminals with h<T^(1−η).
For the first assertion, at fixed class the R lie in an interval
of length O(T^(−1+η/4)) bounded away from zero. There are O(log T)
possible t since L is fixed. With V≤T^(2−η) each t gives at most
O(1+T^(1−3η/4)) integer choices for V. Each V permits only T^o(1)
possible terminals ≤T^22 by the divisor bound. This proves both
assertions.

## Recovering the full coefficient despite repeated nonseeds

For repeated nonseeds with λ_q<(1−η) log T, replace λ_q in the
charges by log q. This adds at most Σ t_q over those bases,
including when many groups pay a single base. Since log q≤3 log T
there, t_q=O(log T), and

    (q+1)/2^t_q ≤ 2 q/2^t_q ≤ 2 T^(1−η),

the distinct pairs (t_q,(q+1)/2^t_q) show that the extra cost
totals O(T^(1−η) log² T)=o(T). Denote the modified charges by C'_d.

When V>T^6, (3) already gives C'_d≥2 log T. For smaller V take
a retained nonexceptional group as above. If no unreplaced repeated
nonseed copy occurs, C'_d=log V≥(2−η)log T. Otherwise one such
copy costs at least (1−η)log T and the separate leaf costs at least
as much. Thus in either case C'_d≥(2−2η)log T. Summing and then
letting K grow and η decrease proves (1).

## Separate large odd outputs in the bounded-cost case

Suppose log(JH)=O(T log T). For every fixed 0<η<1/4, all but
o(T) indices have a simple nonseed child with h_q≥T^(1−η).
Indeed the argument for small V works with T^K in place of T^6
for arbitrary fixed K≥10. Use Z=ceil((10K+50)log T), tiny
difference threshold T^(−3K−10), terminal cutoff T^(3K+12)
and discard d≤T^(4K+23). The quotient bound is now 2T^K.
The discarded groups with J_d>T^K or V_d>T^K number O(T/K)
by (3), with a constant independent of K. Let K grow after the
limit. In particular for log(n/8^a)≤o(T log T) and s=O(T log T),
one needs (1−o(1))T different such children with different seed
suppliers. The bound controls the size of their odd outputs,
without requiring any single prime factor of those outputs to be large.

## Scope

[Lean checks](StarCost.lean) cover six local algebraic and price
calculations ([output](StarCost.log)). [Finite controls](check_star_cost.py)
test the two-term congruence, cyclotomic signs, group accounting
and repeated prices ([output](star_cost.log)). The asymptotic argument
is written. In particular none of the five known examples tests the
large-T conclusion.
