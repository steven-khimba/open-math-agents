# Almost one outside copy per divisor at an odd prime

Let n be unitary perfect, so ∏(X_q+1)=2n with X_q the full prime
power at q. Fix any odd prime p in n, put X_p=p^e, let u be the
odd part of e, T=τ(u), w=ω(u). All logs are binary except log_p.

**First returns.** Suppose p has multiple suppliers. Start at p,
follow odd payments through primes with a single supplier, and stop
at 2 or any prime with multiple suppliers. Count j copies of p on
the returns to p, with multiplicity. Then

    e−j ≥ T−w−floor(log_p u),
    e−j ≥ T−O(1+w) ≥ T−O(log(2T)).                              (1)

The first bound can be much more precise if restricted to actual
corrections as below. The second is uniform as p varies. In particular
almost T copies must come from outside these paths as T grows.
For large p this improves on the log log p dependence in the bit
bound of [ReturnLayers](ReturnLayers.md). For fixed p that earlier
estimate is asymptotically stronger.

**Shared inputs.** More generally choose any forest as in
[ChainWidth](ChainWidth.md#a-general-version-at-any-prime), starting
at p, on odd vertices other than p. Each vertex receives one selected
payment P_v, the entire payment from its parent to that prime. Put
I_v=X_v/P_v and I=∏ I_v. At each vertex keep any h_v≥0 copies of p
from X_v+1, counting j=∑h_v in all. Define

    D=(e−j) log p + 2 log I.

Then for every choice, including an incomplete forest,

    D ≥ T log(p/56) − 2 log u − 1,
    D ≥ (1−o(1)) T log p                 as T→∞, uniformly in p.  (2)

With no extra inputs I=1 the sharper (1) holds. The second term in D
pays for other suppliers of reached primes. Neither estimate limits
the total amount these suppliers can provide. For u prime, T is just
two. These are restrictions on returns, not a proof of finiteness.

## One group at a time

For any e=bc with c odd, use [the correction rule](ReturnLayers.md#why-the-groups-do-not-overlap).
At each d|c put

    N=bφ(d),   g=bd/rad(d),   F=Φ_(2d)(p^b),   f=F/p^N.

Assign the entire q-part of p^e+1 to the first index ord_q(p^b)/2
for odd q, and the binary part to 1. The assigned product is Fγ/δ.
Indeed lifting the exponent moves one copy of q from each later
index i q^k|c, k≥1, back to i. Thus ∏γ=∏δ divides c, and at most
ω(c) groups have γ>1. All γ,δ are odd. Also

    2/3 < f < 3/2,       |f−1| ≤ 2 p^(−g).

For the first inequalities both f and its inverse are bounded by
exp(z/(1−z²))≤exp(3/8)<3/2 with z=p^(−g), by the Möbius product.
The last strict inequality follows by integrating 1/(1+x)>1−x
from 0 to 1/2. The same exponential bound is ≤1+2z for z≤1/3.

Assign each selected root and all of its descendants to that root's
index. Within a group let J=∏I_v, A=∏(1+1/X_v), m be its vertex
count and r its retained return exponent. Let M multiply the part
of the assigned initial product left over after selected root payments
and the parts of each X_v+1 left after selected children and p^h_v.
Cancellation gives

    M δ p^(r−N) = A f γ J,        M≥2^m,      1≤A<2.               (3)

Here every vertex pays at least a factor 2 and the abundance over
any subset of odd vertices is strictly below 2. Multiplying gives

    ∏M = p^(e−j) I (1+p^(−e)) ∏A ≤ 2 p^(e−j) I.

In fact the inequality is strict since the binary row is omitted.
Put K=MδγJ, so ∑log K ≤ D+1+2 log c.

## Counting whole copies

When r≥N there is at least one vertex. Thus A/M≤(2/3)^m≤2/3
since every X_v≥3. By (3),

    p^(r−N) < γ J.                                               (4)

Consequently at J=1 every uncorrected or losing group has r≤N−1.
At a gaining group one loses at most ceil(log_p γ) copies relative
to that bound. Summing and taking b=e/u gives

    e−j ≥ T−∑_{γ>1} ceil(log_p γ) ≥ T−w−floor(log_p u)

for I=1. The usual first-return forest has I=1 by uniqueness of
suppliers. The argument allows arbitrary branching and depth.

## Shared inputs in the balanced case

We prove p≤56 K in every group. If r>N use (4). If r<N, (3)
gives Mδ≥(2/3)p. Only r=N needs more work.

Prune vertices having no retained return in their subtree. This
can only reduce J and M. In fact deleting a leaf with h_v=0
replaces its factor X_v+1 in M by P_v≤X_v. Keep the same letters
for the pruned quantities. At least one vertex survives. Every
leaf now pays p and has X_v≥2p−1. For a parent v of t,

    X_v ≥ (3/2) X_t / I_t

since X_v+1≥2X_t/I_t and X_v≥3. Let k be the length in edges
of a longest path from v to a leaf and J_v the product of I_t
on its subtree. Iteration gives 1/X_v ≤ (2/3)^k J_v/p. At a fixed
height the subtrees are disjoint, so the sum of their J_v is
at most J+m, using ∑(x_i−1)≤∏x_i−1 for x_i≥1. Consequently

    ∑ 1/X_v ≤ 3(J+m)/p,       A−1 ≤ 2∑ 1/X_v.

The second inequality follows by telescoping the product for A.
Set Q=Mδ and B=γJ. Then Q/B=Af, with Q even and B odd, so

    1/B ≤ |Af−1| ≤ (6(J+m)+4)/p.

Also B≤2Q, J≤B and m≤M≤Q<3B. Hence p≤28 B²≤56 QB.
This proves the claim before pruning too. Summing log K gives
the explicit bound in (2) for c=u.

## Uniformity in the size of the prime

Here is the extension of the earlier prefix bound to arbitrary J.
For R=Mδ p^(r−N)/(γJ)=Af, the reduced denominator is at most
2K. For r≥N it divides γJ, otherwise use R>2/3 and numerator
at most Mδ. A proper prefix of the rows in increasing X has
strictly smaller binary valuation than R since omitted rows
each pay 2 and γ,J,δ,p are odd. The full prefix differs since
F≠p^N modulo p. With G=g log p, the prefix through i rows of
total log size S_i therefore satisfies

    1/(2K·2^S_i) ≤ |A_i−R| ≤ 2m/X_(i+1) + 4·2^(−G),

omitting the next-row term at i=m. Here K≥2, since K=1 would
give m=r=0 and F=1, impossible. As in ReturnLayers the bound
min(log X_(i+1),G)≤S_i+log(24(m+1)K) doubles the accumulated
size plus this last constant at most m times. Thus log G≤4 log K
and for every such c,

    ∑_{d|c} log((bd/rad(d)) log p) ≤ 4(D+1+2 log c).

With c=1 this gives log(e log p)≤4(D+1). Now take the largest
among the binary part of e and its w exact odd prime powers.
Include the binary part in b, and if the chosen power is odd
also include its prime to half its exponent rounded up. Then
τ(c)≥T/2 and log b≥log e/(2(1+w)). It follows that

    T log e ≤ 144(1+w)(D+1).                                     (5)

If D≥T log p both asymptotic conclusions are immediate. Otherwise
log_p u ≤ 288(1+w), proving the second bound of (1). For (2),
along any putative countersequence with D<(1−ε)T log p, (5)
forces p→∞ since log e/(1+w)→∞ as T→∞. Indeed for growing w
use e≥w!, and for bounded w use e→∞. Now divide the explicit
bound in (2) by T log p. The loss is at most

    log_p 56 + 576(1+w)/T + 1/(T log p) = o(1)

since 2^w≤T. This proves uniformity.

## Verification

[Lean](OddLayerCost.lean) checks the strict degree comparison,
parity gap, parent inequality and balanced-case arithmetic
([axioms](OddLayerCost.log)). [Exact tests](check_odd_layer_cost.py)
enumerate selected odd-origin forests and retained returns in the
five known examples, then exercise additional local layers, including
cases with r>N ([counts](odd_layer_cost.log)). The local layers
need not extend to a perfect number. The general proof is written.
