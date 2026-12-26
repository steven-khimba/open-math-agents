# Four separate factors force more than 175 bits

Let n be unitary perfect, a=ν₂(n)=2m with m odd and composite,
s=ω(2^a+1). Use binary logs. For all sufficiently large such a,

    s + log(n/8^a) ≥ log(VH) > 175.

Thus **if n≤8^a then s≥176** in this case. Here V is the product
of the full seed blocks divided by Y=2^a+1, and H is the product
of h(X)=oddpart(X+1) over all odd nonseed blocks. The first
inequality is the exact size identity in [Gims53](Gims53.md).
This is a computer-assisted argument subject to review, using the
[GIMPS table](https://www.mersenne.org/primes/) as complete
through index 20,996,011. It gives no effective cutoff for a.

Assume log(VH)≤175 on a sequence with a growing. Use the four
groups of [Split54](Split54.md) and its P,U,J,t notation.
Each has infinitely many fixed ordinary leaves. We show that
there must be at least 41 fixed exceptional leaves in total,
then bound their cost including payments to other primes.

## Combining the four capacities

Suppose there are r≤40 fixed exceptional leaves, r_i per group.
Let b_i count fixed roots with no leaves. Use initial capacities

    C_i = log(P_i U_i J_i) + b_i + 2 + log(2r_i+4).

As in [Gims53](Gims53.md), process the fixed leaves by increasing
z=log(q+1) in each group and include every fixed root as soon
as all its leaves are included. Before processing a leaf,

    z+1 ≤ C_i + Σ_previous (z_q+1).

Indeed the prefix reciprocal abundance exceeds the limit
J_i/(2^t P_i U_i) by at most (2r_i+4)2^(−z) by charging the
omitted roots to distinct omitted leaves. A common denominator
divides P_i U_i times two to the maximum of t and the sum of
previous binary valuations plus the number of included roots.
The latter count is at most b_i plus the number of previous
leaves, and t≤1+log J_i. Integer spacing gives the claim.

Thus every step at most doubles capacity. An ordinary index
j adds j+1. Stop each group when its capacity first reaches
K=20,996,011. This happens using only indices below K since
there are infinitely many fixed ordinary leaves. The first 12
ordinary indices (through 127) can add at most 493 in total.
There are just 27 more indices below K, each used at most once.
If i uses n_i steps other than the first 12 indices, then

    Σ C_i + 493 ≥ K Σ 2^(−n_i),       Σ n_i ≤ 27+r.

This follows by allowing the early additions before any doubling.
The minimum on the right is obtained by balancing the integers
n_i, by convexity. For r≤39 we obtain Σ C_i>468, and for r=40
we obtain Σ C_i>307.

But Σ log(P_i U_i J_i) ≤ 2 log(VH)+log 25 <361, and
Σ(2+log(2r_i+4))≤8+4 log 24<27 by concavity. Childless roots
have distinct odd u_p=(X_p+1)/2≥3, whose product is bounded by
∏ U_i≤2^356. Thus Σ b_i≤65 by multiplying consecutive odd
integers. This excludes r≤39.

## The last doubling

For r=40 let D be the product of the fixed exceptional leaf
outputs h(q), and D_* the part of these payments going to seeds
or repeated nonseeds. Then

    ∏ U_i ≤ VH²/(D D_*).

Indeed the root remainders u_p together with D_* divide V times
the product of repeated nonseed blocks, since these payments are
separate. Each repeated block X satisfies X≤h(X)² as in Gims53.
The product of all leaf outputs divides the simple nonseed part
of H and contains D, saving at least D against its square.

Each exceptional leaf contributes at least nine to D D_* unless
its output is 3 or 7 going to a simple nonseed. Five is a seed.
Each exception can occur only once by simplicity. Hence
D D_*≥21·9^38. It follows that Σ log(P_i U_i J_i)<236.
Also ∏ U_i includes at least 3^40 from the leaves separately
from all childless root contributions, so Σ b_i≤36 by the
same odd product test. Now Σ C_i<236+36+27=299, impossible.

## Charging the selected exceptional leaves

Select one prime factor from the output of each of r=41 fixed
exceptional leaves in a sufficiently late solution. Write k,l
for the counts of selected threes and sevens, and e,f for the
exponents of 3,7 in n, zero if absent. Both are nonseeds. Put

    w(p)=p for p=5, and h(p) for other odd primes p,
    G(x)=∏_{p^j ∥ h(x), p≠3,7} w(p)^j.

Every incoming copy at p outside 3 and 7 from an odd block
can be charged w(p) in VH. At a seed this uses V. Otherwise
h(p^j)≥h(p)^j by convexity applied to (p+1)/2, since the binary
valuation of p^j+1 is at most that of p+1. These charges can
therefore be used simultaneously. Payments from selected leaves
and from 3 and 7 cannot land on an attached leaf, which is simple
and has its unique supplier at a seed. The blocks of 3 and 7
cannot themselves be selected exceptional leaves since when
simple they have output one. We deliberately ignore the output
of five, which could reach a selected leaf.

Each selected prime p outside 3 and 7 gives p w(p)≥25, counting
the selected leaf output as well. Check primes below 25 directly.
Also charge the outgoing copies of the blocks of 3 and 7. Thus

    VH ≥ 3^k 7^l 25^(r−k−l) h(3^e) h(7^f) G(3^e) G(7^f),
    k≤e,    l+ν₇(h(3^e))≤f.

For e≥79 replace e by 79 and drop its G, and for f≥44 replace
f by 44 and drop its G. Drop the additional seven requirement
if either is truncated. This relaxes the bound since h(p^i)
is increasing (from even i to odd i+1 use 2(p^(i+1)+1)≥
(p+1)(p^i+1)), and k,l≤41. For given e,f,k take the largest
permitted l since 7<25.

[Exact calculation](costcalc54.py) checks the finite minimum
exceeds 2^175, impossible. Each prime factor in the calculation
has an order certificate modulo that prime with order p−1,
recursively checking all factors of p−1. The same calculation
for r=13 gives VH>2^51. [Output](costcalc54.log).
