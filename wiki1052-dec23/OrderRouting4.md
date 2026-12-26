# Diffusion simultaneously over moving binary orders

**Conditional draft.** Use [Path4](Path4.md) and its geometric
inputs, including the final argument still requiring independent
review. Here is a consequence for a growing number of terminal
lists, without a tree assumption. Use binary logs.

Write a=ν₂(n) for unitary perfect n, X_v=v^ν_v(n), H_v=log X_v
and t_v=ν₂(X_v+1) for odd v. Start L_p=ν_p(2^a+1) log p units
at each seed p dividing 2^a+1. At every odd v route arriving
mass proportionally to the factors of X_v+1. Thus the probability
of moving to odd w is ν_w(X_v+1) log w / log(X_v+1). The probability
of stopping and recording terminal v is t_v/log(X_v+1). Use the
same rule at each visit, regardless of origin. This is a choice of
routing for measuring the arithmetic graph.

Partition the seeds into arbitrary groups G. Assign a positive
integer d_G to each group with every p in G dividing 2^d_G+1.
For each G choose up to k terminal primes in advance, with k
fixed. Assume as a→∞ that

    Σ_G d_G = O(a).

**Claim.** For any fixed depth l the total mass stopping within
l odd visits at a terminal chosen for its originating group is
o(a). No restriction on the size of n or any intermediate power
is needed. If log n=O(a), the same is true with **no depth limit**.

For instance group by exact half-order d_p=ord_p(2)/2 when
Σ_{u|a, u odd} 1/u is bounded. An unbounded number of groups
and of different chosen terminals is allowed. Alternatively use
separate lists for each seed with log p≥δ d_p (δ fixed positive),
placing the rest in one group at d=a with empty list. This works
for arbitrary a since Σ log p≤a+o(1) over seeds. The lists may
be selected after examining the entire graph, including the
routing probabilities.

## Two capacity inequalities

Let Q be the substochastic matrix on odd vertices, L the row vector
of initial masses and H the row vector of full heights. The incoming
product identity gives L+HQ≤H entrywise, since H_v≤log(X_v+1).
Iteration gives

    Σ_{j≥0} L Q^j ≤ H.

Thus all starts together stop at z with mass at most t_z. Total
mass still travelling after l visits is at most Σ H_v/l, by
monotonicity of surviving mass. For a single start of one unit at
v, domination by H/H_v and HQ≤H give another useful bound,

    Pr_v(stop at z within l visits) ≤ l t_z/H_v.                   (1)

These estimates do not require disjoint paths or exclusion of
repeated visits.

## Stopping before an oversized row

Fix λ>0. For a seed p dividing 2^d+1 and a terminal z with
t_z≥λd, we claim, uniformly as d→∞,

    Pr_p(stop at z within l visits) = o(1).                         (2)

Suppose this probability is at least β>0. Stop at the first
visited odd v with H_v>2l t_z/β, before making its decision.
By (1) and the memoryless rule the total probability of success
through all such first crossings together is at most β/2.
So an actual path exists with all H_v≤2l t_z/β. Erase cycles,
retaining p and z. Pass to a fixed length and subsequential
limits of heights normalised by t_z. The final prime has log
at least t_z−1 and ν₂(z+1)=t_z for large d.

If t_z/d is bounded, this contradicts Path4 at scale d.
Otherwise take t_z/d→∞. The first prime has log at most d+1,
so there is a last prime on the path with log o(t_z). Its full
height is comparable with t_z since it pays at least one copy
of the next prime. Its exponent diverges and all subsequent
exponents are bounded. Apply [SaturatedPaths](SaturatedPaths.md)
with prime set {2} from that power, ending with the prime z.
Every next power divides a bounded power of the preceding shift.
This contradicts ν₂(z+1)=t_z, proving (2).

## Summing the selected masses

For t_z<λ d_G, charge the full capacity t_z once per selection.
The total is ≤kλΣ d_G. For the other choices use (2), fixing λ
and first excluding groups with d_G below a fixed large cutoff.
Seeds in these groups belong to a fixed finite set and have total
L_p=O(log a) by lifting. The remaining probabilities are uniformly
small as the cutoff grows, and Σ L_p=log(2^a+1). Take the upper
limit, grow the cutoff, then let λ tend to zero. This proves the
fixed depth result. The survival bound proves the other assertion
by sending l to infinity after taking the upper limit.

## A branching consequence

Under log n=O(a), for any fixed K and δ>0, all but o(a) mass
from seeds with log p≥δ d_p encounters a row with more than K
odd recipients before stopping (including its stopping row).
Indeed for a fixed l the reachable terminal list through rows
of outdegree at most K has size at most 1+K+…+K^(l−1) per seed.
Use the separate-list version, then the survival bound. More
strongly, even retaining the K largest outgoing odd payments at
each row and allowing stopping everywhere, paths using only
retained odd edges carry o(a) of this mass. Any deterministic
choice of at most K edges per vertex works.

The conclusion concerns proportional routing. It does not bound
the number of paths passing through high-degree rows or exclude
the possibility that almost all mass uses such rows. Seeds tiny
compared with their orders can also evade the separate-list test.

[Finite checks](check_routing4.py) on the five known examples
verify 10,624 terminal probability bounds to floating-point tolerance
10^(−10) and 15 exact integer layer inequalities from DiffuseReturn4
([output](routing4.log)). They check the accounting only.
