# Iterating the cost of the smallest terminal

**Proposed elementary bound.** Let n be unitary perfect, a=ν₂(n)>0,
u its odd part, T=τ(u), and S the prime factors of Y=2^a+1.
At odd primes of n put X_p=p^ν_p(n), t_p=ν₂(X_p+1) and
h_p=(X_p+1)/2^t_p. Use binary logs. Let

    J = (∏_{p in S} X_p)/Y,      H = ∏_{q odd outside S} h_q.

As T tends to infinity,

    log(JH) ≫ T log T log log T,                                   (1)
    log(n/8^a) + Σ_{p in S} t_p ≫ T log T log log T.

The second statement follows from the [size identity](ScaleDensity.md).
There are no restrictions on the number, sizes or branching of children.
The result is a cost for many different divisor groups. It permits
arbitrarily many small payments on a single large seed and does not
rule out log n=3a+o(a). It is silent for bounded T.

The starting point is [StarCost](StarCost.md). We change the
cyclotomic decomposition to put every group very close to a power of
two, then delete the smallest remaining vertex repeatedly. The odd
output of a deleted leaf is replaced by the leaf itself in the cost
of the reduced group. This supplies a new prime that distinguishes
groups even after the reduced costs have grown.

## Choice of decomposition

Put L=log T, l=log L, and M=L l/1000. Write a=bc with c odd,
choosing b so that

    b ≥ L^5,        τ(c) ≥ 2^(−12) T.                              (2)

Indeed for each p^e exactly dividing u consider p^ceil(e/2).
Those values below √L together account for at most
O(√L log log L)=o(L) in log T since each e is O(log L).
If any value is at least L^5 move those ceil(e/2) copies into b.
Otherwise at least ten values are ≥√L, since fewer would account
for O(log log L) in log T. Move the corresponding half powers for
ten distinct primes. Each move loses at most a factor two in τ.
Include the entire power of two of a in b.

Use the elementary bound, for 1≤m≤2^D and D large,

    log τ(m) ≤ √D log(D+1) + 2D/log D.                              (3)

Split at √D, bounding the larger primes by 2 to the power of their
total multiplicity. Applying it with D=L l/5 shows c>2^(L l/5)
eventually. Thus at least 2^(−13)T divisors d of c satisfy
d≥√c>2^(100M). Applying (3) with D=M gives τ(m)≤T^(1/100)
whenever m≤2^M, for all sufficiently large T.

For each d|c write

    F_d=Φ_(2d)(2^b),   N_d=bφ(d),   f_d=F_d/2^N_d,   g_d=bd/rad(d).

Let x=2^(−g_d). The Möbius product gives uniformly

    f_d = (1+x)^μ(rad(d)) (1+O(x³)).                               (4)

Indeed the other terms are (1+x^j) to a signed unit power with
distinct odd indices j≥3. In particular g_d≥L^5.

## Roots, leaves and their costs

Use the [first index allocation](LayerPayments.md) with base 2^b.
A seed p is allocated to d=ord_p(2^b)/2, a divisor of c.
Its original copies occur in F_d, with one additional copy in
each F_(d p^j) for j≥1 with d p^j|c. This follows by lifting
and Möbius inversion. Discard each index gaining extra copies
and the first losing index d p for each p|c. This costs at most
2ω(c)≤2L indices. A lost prime is the largest prime divisor
of its losing index since d|p−1. At every remaining index
the product of the allocated seed powers from Y is F_d/P,
where P is 1 or a single prime at its second or later loss.
In the latter case P|g_d. There are at most 1+L choices for P.

Take those seeds as roots, and attach every simple odd nonseed
q (exponent one in n) with q|h_p for one of these roots p.
These leaves have a unique supplier since every odd prime copy
in n is accounted for by the successors of the other full powers.
All groups are disjoint. Define

    J_d = ∏_{roots p} X_p/p^ν_p(Y),
    V_d = (∏_{roots p} h_p / ∏_{leaves q} q) ∏_{leaves q} h_q.

The products extend over the original group. We have

    Σ log J_d ≤ log J,       Σ log V_d ≤ 3 log(JH).                (5)

For the second bound, unused root payments into seeds divide J.
Those to a repeated nonseed q of exponent e use at most e copies,
and e log q≤3 log h_q. Indeed for even e the binary cost is one,
and for odd e≥3 it is at most log(q+1). The simple leaves use
separate h_q. This proves (5) without a restriction on sharing.

We prove that all but o(T) remaining groups with d≥√c satisfy

    max(J_d,V_d)>2^M.                                              (6)

Together with (2) and (5) this implies (1). Work throughout with
the contrary groups. As each root p≥2d+1, the bound J_d≤2^M forces
J_d=1. Put V=V_d.

## The exact identity after deletions

Delete the smallest remaining full power one at a time, carrying
out the procedure separately in every group. A deleted vertex
is a terminal, meaning either a leaf or a root with no remaining
leaf. Indeed X_p≥2q−1>q for each leaf q of a root p.
Let A be the product of 1+1/X over the remaining vertices and put

    U = (∏_{removed roots} X_p)
        (∏_{remaining roots} h_p / ∏_{remaining leaves} q)
        ∏_{remaining leaves} h_q.

Initially U=V. The odd output h of the chosen terminal X divides U,
and deletion replaces U by UX/h. At every stage U is an odd
positive integer and cancellation gives

    R=A f_d = 2^t P U,       t=Σ_{remaining} t_p − N_d.            (7)

For verification, initially the product of the root powers is
F_d/P. Removing a terminal multiplies A by X/(2^t_p h) and U
by X/h, proving the formula inductively.

In particular after a nonempty set of deletions, U has a prime
divisor chosen from that group's deleted vertices. Use a removed
root, or if none, a deleted leaf whose copy remains in its root's
odd output. Its prime base is distinct across groups. The prime
need not be absent from the odd outputs of other groups.

At each stage R≠1. Indeed equality requires P=U=1, impossible
after the first deletion. Initially it would force every leaf
to be a Mersenne prime of odd prime index i, distinct across
the group. Every root has a leaf, since otherwise X_p≤3 by
t_p≤2, whereas p≥2d+1. The group is nonempty since F_d>1.
By (4), equality Af_d=1 requires μ(rad(d))=−1 and

    A−1=x+O(x³).

No index i≤g_d can occur since 1/(2^i−1)≥x+x² there.
Pair each root with one distinct leaf. Then, using natural logs
for this estimate only,

    ln A ≤ (3/2+o(1)) Σ_i 2^(−i).

Here each paired root is at least twice its leaf minus one.
Starting from the smallest odd integer ≥g_d+1, at least one of
the first three odd indices is divisible by 3 and too large to
be prime. Therefore Σ_i 2^(−i) ≤ (2/3−1/32)x. This contradicts
ln A=x+O(x²), proving the claim uniformly for large g_d.

This real comparison avoids a parity problem in the earlier
StarCost reduction. A full power 2∏(2^i−1)−1 congruent to
1 modulo 4 need not have an even number of factors. For example
13=2·7−1=Φ₆(4). The large g_d here is essential to our argument.

## Finding a small terminal at each round

Take r=0,...,r₀−1 where r₀=ceil(l/100). On entering round r
all surviving groups have log U ≤ D_r=10^r M. In particular
D_r≤L² for all these rounds once T is sufficiently large.
Write D=D_r. First put aside the groups with

    A−1 < 2^(−3D).                                                (8)

At fixed P all their R coincide. Indeed by (4) they lie within
O(2^(−3D)) of 1. The ratio of any two is 2^j U₁/U₂ for an
integer j; if unequal to 1 its distance from 1 is at least
2^(−D) by clearing the denominator (interchange the pair to
make j≥0). Thus U and t are fixed at that P by oddness.

For r≥1 there are at most D such groups per P by the distinct
prime divisors in U from the deleted vertices. For r=0 we
give the separate argument. The common R differs from 1 by
at least 1/(2P U), since R≥1/2. As P≤g_d and U≤2^M,
the error O(2^(−g_d)) in (4) is negligible compared with this
gap. Thus A−1 is positive and comparable to |R−1| throughout
the class. This also excludes an empty group.

For any nonempty remaining group let X be its smallest terminal.
Then

    1/(A−1) ≤ X ≤ 20(1+log U)/(A−1).                              (9)

Indeed at most log U terminals have h>1, since their h multiply
to a divisor of U. The others have distinct X=2^j−1, giving a
reciprocal sum at most 4/X. Pair roots still having a child with
distinct children. Their reciprocal sum is bounded by that of
the terminals. Now A≤2 by unitary perfection, hence A−1≤2 ln A.
This gives (9). At r=0, (9) puts X in a multiplicative interval
of ratio O(1+M) for each fixed P. As X+1=2^j h with h|U,
there are O((1+log(1+M)) τ(U)) possible distinct X. By (3)
this costs at most O((1+log(1+M)) T^(1/100)) groups per P.

Outside (8), (9) implies log(X+1)≤4D for large T. Exclude groups
where this terminal has h<√T. There are at most 4D√T such
groups per round since the pair (j,h) determines X and full
powers are distinct across groups. All other groups delete this
terminal. The update costs at most 4D additional bits, so
log U≤D_(r+1). Across all rounds both exclusions together cost

    O((1+L)(1+log(1+M))T^(1/100)
       + r₀((1+L)L² + 4L²√T)) = o(T).

## Charging the original outputs

A group surviving all rounds has deleted r₀ vertices. At least
r₀/2 are original terminals, since each deleted nonterminal
root can be paired with a separate already deleted child. The
odd outputs of these original terminals multiply to a divisor
of the **original** V, and each is at least √T. It follows that

    log V ≥ r₀ L/4 ≥ L l/400 > M,

a contradiction. This proves (6) and the proposed bound.

**Finite checks.** For a=1,...,100 and every odd c|a, factor the
binary row, use the actual seed powers and retain the indices where
their product divides F_d. This gave 494 groups. As synthetic leaves
use one copy per nonseed prime from the root successors, choosing
one supplier, then repeat with only the primes 3 modulo 4 and again
with no leaves. Exact fractions verified (7), the formula for U,
divisibility by terminal outputs, the surviving deleted prime and
the two-to-one charge at 6,938 stages, including 1,580 deletions
of previously nonterminal roots. These checks cover the cancellation
and deletion rules only, without assuming the synthetic rows make
a unitary perfect number. The asymptotic proof is written.
