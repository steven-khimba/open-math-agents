# Any fixed number of suppliers forces a loss in fractional moments

Use the fixed-loss rational abc assumption and tree partition of
[GlobalSupplierEntropy](GlobalSupplierEntropy.md). This is a written
conditional argument. Logs are binary. Take 0<p<1 and write
M_p(x)=Σ x_i^p, without taking a root.

## Statement for any region of the network

Take any subset R of roots of the partition. Choose any internal
payments from trees rooted in R to targets in R, at most k individual
payments per target. Let l_s be the total weight of **all** other
payments from tree s to the root set, including exits from R. Put

    H_s=log(s^e_s),    d_s=log s,    β=1−(2^p−1) k^(1−p).

For each fixed λ>0, with C_λ≥1 from the geometric prefix bound,

    (β−λ^p) M_p(H) ≤ M_p(l) + (C_λ^p+k) M_p(d) + (2^p−1) k^(1−p) [2∈R].  (1)

All three vectors range over R. For every fixed k there is a p
giving β>0, since β tends to 1 as p decreases to zero. For k=4,
p=1/2 gives β=3−2√2. In particular as M_p(d)/M_p(H) tends to zero,

    Σ √l_s ≥ (3−2√2−o(1)) Σ √H_s                                  (2)

for four retained arrivals. Equal shares are not required. This is
a bound on the distribution of lost weight across **source trees**.
It does not say a positive fraction of total height is always lost.

For example, if the heights all lie in [t,2t], Cauchy gives
Σ l_s ≥ ((3−2√2)^2/2−o(1)) Σ H_s in the same regime. If R consists
of all odd roots, each having at most four suppliers, then Σ l_s≤a+1,
a=e₂, by retaining all internal arrivals. Hence

    Σ_{s∈R} √H_s ≪ Σ_{s∈R} √d_s + √(|R|(a+1)).                     (3)

In particular one can take just the split odd primes. For general k
the analogous error is |R|^(1−p)(a+1)^p by Jensen.

## Sharp fractional cost of deleting a geometric tail

Suppose z is a decreasing finite nonnegative list whose first i
entries sum to at most (1−2^(−i))A. Write Z=Σ z, r=A−Z. Then

    (2^p−1) Σ z_i^p ≥ A^p−r^p.                                    (4)

Fill the geometric list A/2,A/4,... from the start until mass Z
has been used, shortening the final entry if needed. The resulting
list majorises z, since its prefixes are the minimum of Z and the
geometric prefixes. Its concave sum is therefore no larger. At a
full entry b the remaining mass decreases from 2b to b, so the
drop of its pth power is (2^p−1)b^p. At a partial entry v≤b,

    (2b−v)^p + (2^p−1)v^p ≥ (2b)^p

by concavity and equality at both endpoints. Summation gives (4).
Equality holds after any exact geometric prefix.

## Proof of (1)

For each retained payment w to q use z=w−d_q. In each source tree
these z satisfy the prefix inequality with A_s=(1+λ)H_s+C_λ d_s
by (3) of GlobalSupplierEntropy, which allows any sublist. Since
the total output of the tree is at least H_s, its residual r_s is
at most λH_s+C_λ d_s+l_s plus one d_q per retained payment.
Subadditivity of the pth power therefore gives

    M_p(r) ≤ λ^p M_p(H)+(C_λ^p+k) M_p(d)+M_p(l).

At a target, Jensen bounds the sum of retained
z^p by k^(1−p)(H_q+[q=2])^p. Sum (4) over the trees and substitute
these bounds, using A_s≥H_s. This proves (1).

## A count version independent of the height range

Suppose all roots in R have exponent tending uniformly to infinity,
and retain only internal payments with multiplicity at least M→∞.
Even with just **average** retained indegree at most k,

    (1/|R|) Σ_{s∈R} l_s/H_s ≥ 2^(−k)−o(1).                         (5)

Indeed if tree s sends b_s retained payments, their sum of z is
at most (1−2^(−b_s))A_s, and each z≥(1−1/M)w. Divide by H_s,
take the uniform limit for fixed λ, then let λ tend to zero.
Average and use convexity of 2^(−b). In particular four balanced
arrivals per target, each at least a fixed fraction of its height,
force average relative loss at least 1/16. This applies to internal
arrivals only, and the losses include all payments to 2 if 2 is
outside R. For arbitrary multiplicities the same calculation allows
one to count all low-multiplicity payments as losses.

## Scope

Unlike [GlobalFive](GlobalFive.md), (1) gives a weaker weight to
very tall roots and charges omitted outputs at their sources. It
does not supersede that result. Many small trees, dispersed payments
to 2, small exponents, and unbounded numbers of suppliers remain
possible. The [checks](concave_suppliers.log) verify finite arithmetic
and the moment comparison, not the external abc input.
