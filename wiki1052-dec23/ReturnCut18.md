# A simultaneous return bound including odd cycles

Assume the conditional inputs of [SeedPaths17](SeedPaths17.md).
Write a=ν₂(n) odd, Y=2^a+1, X_u=u^e_u, H_u=log₂ X_u,
H=Σ_{odd u} H_u, for a unitary perfect n. A seed r divides Y;
write d_r=ord_r(2)/2, an odd divisor of a. Call an odd payment
u→r forbidden here if

    ord_r(u) does not divide 2d_r.

This includes every payment from an even exponent. The word
forbidden describes the test in the proof, not an absolute
impossibility.

Fix δ>0. Let B_δ be the sum of log₂ r over **distinct seeds**
with log₂ r≥δ d_r receiving at least one forbidden payment.
Define S_η to be the sum of log₂ r over seeds with log₂ r<η d_r.
For odd edges write M_uv=ν_v(X_u+1) log₂ v. Retain the K largest
odd outgoing payments per odd vertex and let D_K be the sum of
the discarded payments. For all fixed 0<η≤δ, K≥1 and L≥1,

    B_δ ≤ S_η + D_K + H/(L+1) + o(a).                         (1)

Here a→∞; no cap on H is required. The argument counts the actual
payments, including any pieces circulating entirely among odd
vertices. There is no bound on the number of seeds or orders.

In particular when H=O(a),

    limsup B_δ/a ≤ lim_{η↓0} limsup S_η/a
                     + lim_{K→∞} limsup D_K/a.

For fixed η and K the same bound holds with those two fixed
errors and no depth term, by taking L arbitrarily large.
This leaves small seeds relative to their orders and large
outgoing tails open.

## A path between different orders

Let d,b be odd, b→∞, d=O(b). Take a fixed-length path

    p₁ | 2^d+1,    p_{j+1} | X_{p_j}+1,    r | X_{p_l}+1,
    r | 2^b+1,     log₂ r ≥ δ b,             H_{p_j}=O(b)

with odd primes, arbitrary positive exponents and possible
repeats. Then eventually ord_r(p_l) divides 2b.

Use the finite-list proof of SeedPaths17 at scale b. If d=o(b)
or any path prime has zero base rate, restart at the last such
prime. Its power has positive rate and is independent of 2^b
by disjoint support. The independent lines or fresh family
argument there rules out r. A fresh family after departure
from the binary line likewise cannot hit 2^b+1 in positive rate,
since the latter belongs to the initial field.

Otherwise p_l is a polynomial on a subdivision of 2^d as in
[Sources17](Sources17.md). If 2^d and 2^b are independent over
the small field, the marked product again excludes r. If dependent,
the torus input gives a nontrivial multiplicative relation up
to a small scalar. Thus b=λd+o(b) for fixed positive rational λ.
Refine the subdivision so that for T=2^floor(d/N) we have

    p_l=F(T),    2^b=2^s T^j,     j=λN integral,   s=o(b).

The sign of s is unrestricted. Write m=ord_r(p_l), fixed after
extraction since m divides 2e_{p_l}. A small nonzero resultant
is impossible, so Φ_m(F) and 2^s T^j+1 have a common root after
rational specialisation. At a root β of the latter, roots of
unity in ℚ(β) have order dividing 2gcd(j,s) by Sources17.
Indeed s can be reduced modulo j by rational rescaling and is
odd if j is even. Thus m divides 2b, as asserted.

## Cutting one copy before decomposing the flow

At each counted r choose one forbidden incoming edge and cut
exactly log₂ r of its weight. Replace that piece by an injection
at r and an equal withdrawal at its supplier, labelled by r.
View the original input from two as a separate injection at
each seed. Each odd vertex had incoming weight H_u and sends
less than H_u to odd vertices. Send its positive surplus to
an ordinary sink. These rules conserve flow including the new
injections and withdrawals. Decompose the finite network into
source-to-sink paths and cycles, keeping all labels separate.
A path ending in a labelled withdrawal can be completed by
its cut edge. Its start is a seed p, possibly r itself. Count
the completed edges from p through r, including the last one.
The sum of length times weight over all completed paths is
at most Σ M_uv ≤ H: each cut piece is used exactly once, and
all other edges use only the residual capacities. In particular
there is no loss from cutting a payment inside a circulation.

Starts with log₂ p<η d_p cost at most S_η+o(a): they cannot be
new injections, and the total repeated part of Y is o(a) by
rational abc. Length above L costs at most H/(L+1). A path
using any discarded edge, including its completion, costs in
aggregate at most D_K.

It suffices to work on H=O(a) since (1) is trivial when H
exceeds (L+1)(a+1). From a vertex u on a remaining path,
at most K+K²+…+K^L distinct final seeds r are possible.
Those with H_u>A log₂ r use at most H_u/A each, since just
one copy per r was cut. Summing over u and then taking A
arbitrarily large gives an arbitrarily small fraction of a.
For the remaining paths every H_u≤A log₂ r≤A(d_r+1) and
d_p≤H_p/η. Apply the different-order lemma with d=d_p,
b=d_r. It rules out the final edge uniformly as d_r grows.
Bounded d_r contributes O(1) from finitely many possible r.
Taking the upper limit and then A→∞ proves (1).

## All binary exponents, more copies and a smaller tail

The following three improvements hold together.

1. For arbitrary a replace the test by ord_r(u) not dividing
   2A(d_r), where A(b)=b for 4∤b and A(b)=2b for 4|b.
   Indeed the different-order proof does not otherwise need
   parity. Apply [Audit18](Audit18.md) at the root of 2^s T^j+1
   using s modulo j and j floor(d/N)+s=b. The field orders
   divide 2A(gcd(j,b)), hence divide 2A(b).

2. For every fixed J≥1 replace B_δ by

       Σ_{log₂ r ≥ δ d_r} min(J log₂ r, Σ_{forbidden u→r} M_ur).

   Cut that much over any available forbidden edges to each
   eligible seed. The proof only changes the final capacity
   per r to J log₂ r. For H≫a the bound is trivial as soon as
   H≥J(L+1)(a+1). This counts all forbidden copies on targets
   of bounded exponent.

3. When H=O(a) one may additionally retain **every** edge with
   H_v ≥ H_u/C for fixed C, alongside the K chosen edges at u.
   D_K then only charges the remaining edges. To see this,
   discard completed paths to r with e_r>E at cost ≤ JH/E.
   On the rest start with one final r and consider the paths
   backwards, of length ≤L. In the forward direction a step
   of bounded height ratio costs at most a factor C. A chosen
   edge may have arbitrarily large height ratio. The next
   argument handles these edges without requiring any bound
   on the number of comparable-height successors.

   Among the K chosen edges at u, those with H_v<H_u/F
   together have weight at most K H_u/F since M_uv≤H_v.
   Paths using these cost at most KH/F in total. Every other
   retained edge now has ratio at most max(C,F), so along
   every remaining path H_u ≤ max(C,F)^L E log₂ r. Apply
   the same different-order argument, then let E,F grow.
   The same proof works with only the comparable-height
   edges, K=0. As in (2) above, large H is trivial for fixed
   L,J, so this finite-L improvement also needs no size cap.

Equivalently, if H=O(a) write D(C) for the total M_uv with
H_u>C H_v. Then the upper limit of the capped sum divided by
a is at most

    lim_{η↓0} limsup S_η/a + lim_{C→∞} limsup D(C)/a.

This is independent of J. If the total of H_r on seeds with
e_r>E is uniformly o(a) as E→∞, the same statement holds
without any cap. Even without that assumption, taking J=1
and then δ↓0 shows that the upper limit of the log weight
divided by a of **all distinct seeds with a forbidden input**
is at most twice the first limit plus the second. One copy
of the first limit counts possible small targets, the other
counts possible small starts.

A sufficient condition for the second limit to vanish is

    Σ_{odd edges} M_uv log₂(H_u/M_uv)=O(a),

since each edge in D(C) costs at least M_uv log₂ C there.
This is a sufficient entropy condition only. None of the
arguments bounds the two limits by zero in general.

## Joint charge with the entire binary return

Here is a stronger form that removes S_η from the statement.
It uses [Path4](Path4.md) as well. For any a, define the
eligible seeds by log₂ r≥δ d_r and use the all-a test in item 1.
For each eligible r put F_r=Σ_{forbidden u→r} M_ur. Then for
fixed δ>0, J≥1, C≥1, L≥1,

    Σ_{eligible r} (log₂ r + min(J log₂ r,F_r))
        ≤ D(C) + H/(L+1) + o(a).                                  (2)

The depth term can again be removed for H=O(a) by taking L
arbitrarily large. This bound counts initial seed mass **plus**
the extra copies. Even if every seed is eligible, the right
side still has to fund a full unit of binary return before
covering any of the selected extra payments.

In the cut network take all paths from eligible starts, including
the new injections. They carry at least the left side of (2).
Their endpoints are either labelled withdrawals or ordinary
sinks. Complete the former as before and complete a sink path by
one final edge to two, with weight equal to the surplus at that
vertex

    τ_z=ν₂(X_z+1)−log₂(1+1/X_z).

Including these sink edges gives total length-weight at most H,
by conservation at each odd row. Remove long paths and paths
with any odd height drop exceeding C. When H≥(J+1)(L+1)(a+1)
the bound is trivial, so again assume H=O(a). The paths ending
at labelled withdrawals have weight o(a) by the proof above
(discard e_r>E, then let E grow).

For remaining paths stopping at z discard τ_z≤λ H_z at a
total cost ≤λH. If a surviving H_z tends to infinity, then
ν₂(z+1)≥λH_z (an even exponent would give only one bit).
Each earlier full height is ≤C^L H_z and the starting order
d_p≤C^L H_z/δ. Erase any loops. If d_p is comparable with
H_z this contradicts Path4 at scale d_p. If d_p=o(H_z),
restart at the last prime of log size o(H_z) as in
[OrderRouting4](OrderRouting4.md), using SaturatedPaths at
scale H_z. This likewise contradicts the positive binary
return. Thus for fixed λ only bounded H_z can survive, costing
O(1) from finitely many possible z. Let λ decrease to zero.
This proves (2). In particular all these charges use the
same odd drop budget, even in the presence of circulation.

Finally D(C)≤Σ M_uv=H−log₂ Y by the column equations. Hence

    log₂ n ≥ 2a + Σ_{eligible r} (log₂ r + min(J log₂ r,F_r)) − o(a).

Here one first restricts to H=O(a) since the sum is ≤(J+1)(a+1),
then takes L arbitrarily large. This last size estimate alone
can be weaker than estimates using other hypotheses. The location
of the required payments in (2) is the additional information.

[Finite flow checks](check_return_cut18.py) verify conservation
after cutting arbitrary pieces of odd-to-seed edges on the five
known examples and synthetic cycles. [Output](return_cut18.log)
includes 236 decompositions with positive residual circulation.
None of the five examples has a forbidden edge under the all-a
test. These checks test the bookkeeping, not the asymptotic
path arguments or their external inputs.

## Unboundedly many suppliers even at one target

There is a different strengthening at the cost of using D_K.
For every fixed δ,J,K and H=O(a),

    Σ_{eligible r} [log₂ r +
        Σ_{forbidden u→r} min(J,ν_r(X_u+1)) log₂ r] ≤ D_K + o(a).    (3)

Here the cap is **per edge**, with no cap per target. Even J=1
counts every distinct supplier separately. One may use the
right side H/(L+1)+D_K+o(a) for fixed L under the same size
bound.

Cut the indicated part of each edge. Paths using any discarded
edge, including their completion, cost at most D_K. Among retained
edges the total payment with H_u>A H_v is at most KH/A. At
a completing cut edge u→r additionally discard H_u>A log₂ r.
This costs at most JKH/A since there are at most K such retained
edges at each supplier. All earlier heights along short surviving
paths are therefore ≤A^L log₂ r with A≥1. For bounded d_r this
bounds the last supplier itself, so only finitely many such
edges remain, of bounded total weight even when e_r is unbounded.
For growing d_r the different-order lemma applies. For ordinary
sink endpoints use the proof of (2) with C=A. Take the upper
limit, then send A and finally L to infinity. The total cut mass
is at most H, so the fixed height assumption is sufficient here.

In particular if D_K/a vanishes in the iterated limit, almost
all seed log weight has log₂ r=o(d_r) in the weighted sense.
Moreover the log-weighted *number of distinct forbidden suppliers*
at all eligible targets is o(a), even with no control of their
incoming degrees. Formula (3) does not bound arbitrarily high
multiplicity on individual edges by itself.

## Removing the cap in (3)

In fact, for log₂ n=O(a) and every fixed δ>0 and K≥1,

    Σ_{eligible r} (log₂ r + F_r) ≤ D_K + o(a).                       (4)

Thus the total includes **all copies from every forbidden supplier**
at every eligible seed, even with no multiplicity or degree bound.
This improves the per-edge statement (3) above. The distinction
between D(C) and D_K still matters.

**Local observation.** Consider any fixed-length path from a seed p
of order parameter d through odd primes ending at u. Work at scale
h=H_u→∞ and suppose all preceding full heights and d are O(h).
For any moving prime r with log₂ r=o(h),

    ν_r(X_u+1) log₂ r = o(h).

Indeed restart at the last prime with base log o(h), if any.
Its full power has log comparable with h: it is either final or
pays the next positive-rate base. If it is final, rational abc
gives the claim directly, since the base costs o(h) and the
shift has negligible log repetition. With no restart the initial
binary source has positive rate. From either source apply the
finite-list argument of SeedPaths17. The last visible prime
is either a polynomial in a subdivision of the source power
or a polynomial in the fresh variable Z of some family A_Z
of Mixed9. In both cases its shift is a polynomial of fixed
degree over the small field with nonzero constant term, by
positivity along the path. On the source line each distinct
irreducible factor has negligible log repetition by the marked
line estimate. On the fresh line the same follows from the
full radical estimate of Mixed9 for that factor. Coefficients,
including the overall scalar, have height o(h). Multiplying by
the fixed polynomial multiplicities proves the claim. This also
works if r was the prime at the restart. In that case the
small-set statement of SaturatedPaths alone would not suffice.

**Application.** Cut every forbidden payment into eligible seeds
in full. All new injections originate at eligible seeds. Use
only paths starting at eligible seeds as before, and discard
long paths, discarded edges and retained height drops beyond
A, costing at most H/(L+1)+D_K+KH/A. The ordinary sinks are
handled as before. Discard paths ending in a retained cut
u→r of weight below εH_u, at total cost at most εKH. Along
a surviving path ending in such a cut of weight ≥εH_u, all
previous full heights are ≤A^L H_u. The starting order is
at most A^L H_u/δ. If H_u is unbounded, take a subsequence
tending to infinity. By the local observation log₂ r/H_u
cannot tend to zero even on a subsequence. Hence H_u=O(d_r)
by log₂ r≤d_r+1. The different-order lemma, with the all-a
extension, contradicts the forbidden test. Thus only bounded
H_u can occur and all these suppliers together cost O(1).
First take the upper limit in a with all other quantities fixed,
then let ε decrease to zero, A grow and finally L grow. This
proves (4). In particular it is legitimate to take the supremum
over all choices of K retained edges per vertex since none of
the bounds depended on their identities.

For odd a the conclusion includes every copy supplied by even
exponents. More generally the order test is exactly the part of
the supplier's output outside the reduced exponent test at the
target's own half-order. The proof gives no upper estimate on
D_K uniformly small compared with a and leaves the small seeds
uncontrolled.

## The same cut also pays for high multiplicities away from seeds

For every odd edge u→v put m_uv=ν_v(X_u+1). For integer J let
P_J be the total weight M_uv of edges with m_uv≥J, excluding
those already in the F_r terms of (4). Then if H=O(a),

    lim_{J→∞} limsup_{a→∞}
        (Σ_{eligible r} (log₂ r + F_r) + P_J − D_K)/a ≤ 0.          (5)

To see this take any J tending to infinity along a proposed
violating sequence, and cut these additional edges in full.
A new starting point v has e_v≥J. Keep paths from all such
injections as well as from eligible seeds. At the final supplier
u of a short retained path with bounded height ratios, a new
start v has log₂ v ≤ A^L H_u/J. If H_u→∞, the zero-base restart
in the local observation therefore applies even without any
bound on the starting binary order. A heavy final payment of
multiplicity ≥J is impossible by that observation since
log₂ r≤H_u/J. For a heavy forbidden payment into an eligible
seed with log₂ r comparable to H_u, the independent odd source
after restarting excludes the overlap with 2^d_r+1 exactly as
in SeedPaths17. The source and binary powers are independent,
even if the source prime varies. For a sink endpoint use the
same restart with H_z in place of H_u, and SaturatedPaths with
the prime set {2}. Thus the proof of (4) applies to these paths
as well. The diagonal assertion implies (5) by monotonicity in J.

**Disjoint version.** Partition the odd payments into the cut
edges of (5) and the rest. Retain up to K largest edges of
each class separately at each vertex. The proof permits these
2K choices in place of the largest 2K overall (the discarded
weight only increases). Subtract the discarded cut edges from
both sides. Thus the initial eligible seed weight **plus the
retained cut payments** is bounded by the discarded weight
of the other class alone, with the same limiting error as (5).
This prevents a discarded cut edge from appearing as evidence
of branching needed to support its own weight.
