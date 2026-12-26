# Strict improvement beyond the two disjoint counts

Use [Return42](Return42.md), including its notation for an odd
hub, and binary logs. For some absolute c>0 and all sufficiently
large D the forest size satisfies

    m ≥ (2+c)D,             D=log(E/W).

Thus in (6) there the exponent 1/2+o(1) may be replaced by an
absolute constant strictly less than 1/2. This is a proposed
unconditional proof. It yields no numerical value for c.

## Two losses at near equality

Suppose to the contrary m=(2+o(1))D along a sequence with D
tending to infinity. Such a sequence would exist by (1) there
if no strict improvement were possible. Strengthen (4) there
by taking S(t) to be the sum of B_v only on the **roots of
the large prefix vertices**. Indeed those roots are exactly
the large roots of the absorbed forest A. A parent of a large
vertex must itself be large, so the bound for log U and the
rest of that proof are unchanged.

For each fixed K, ε the strengthened (4) fails on length o(D).
Choose K increasing to infinity and ε decreasing to zero
sufficiently slowly that this still holds. Explicitly at stage
j≥5 take K=j, ε=1/j and wait until the exceptional fraction is
below 1/j for all subsequent sequence indices. Only the resulting
inequality is used with varying parameters.

At each positive crossing B_v=T for a large vertex insert
children before parents in case of ties. The increment of S
is B_v(1−r_v) where

    r_v = Σ_{large children w} B_w / B_v ∈ [0,1].

Take r_v=0 for B_v=0. Thus the growth of log Z from that jump
is at most log(1+(1−r_v)/(1−ε)), at most
log(1+1/(1−ε))−r_v/(2 ln 2) by concavity. We may include all
large vertices even outside the integration range since the
upper bound is nonnegative. Integration as in Return42 gives

    D−o(D) ≤ (m−l)(1+o(1)) − Σ_large r_v/(2 ln 2).

By (3) there l≥D−o(D). Consequently both l and m−l equal
D+o(D), and Σ_large r_v=o(D).

Now choose one child at every small non-leaf. All these children
are small. The selected edges form disjoint paths. If there are
u small non-leaves, alternating edges give a matching of size
at least u/2. On each matched pair an antichain has at most
three choices instead of four. The upper bound on log N in (3)
there improves by subtracting (u/2)log(4/3). Hence u=o(D).

## Expanding the whole intermediate band

Choose t in [D/3,2D/3], T=W 2^t, and a small fixed τ>0.
We can simultaneously arrange

* Σ_{B_v<τT} B_v ≤ T/4,
* bounded vertex count and bounded sum of child counts in
  the band τT≤B_v<T,
* no small non-leaf in the band or among its immediate children,
* r_v=o(1) uniformly on the large vertices in the band.

For the first two use the averaging in Return42, including
the sum of child counts which is at most m over the forest.
Choose τ first and then the two fixed upper bounds, leaving
positive proportion. The third excludes length o(D) since
there are at most 2u offending vertices counting the parents.
For the fourth choose a positive threshold tending to zero
slowly enough that only o(D) vertices exceed it. Each excluded
vertex costs at most log(1/τ) in length.

Absorb exactly the vertices with B_v<τT. Then log U≤T/4+2W,
and the active vertices are the whole band. Each of their
large children has B_w=o(T) and each small child is a leaf.
After taking a subsequence, retain the active vertices and
their leaf children of positive limiting B_w/T. Stop at
every other direct child. There are boundedly many stops and
each has log P_w=o(T). The bounded expansion of Return42
therefore applies with fixed truncation order, irrespective of
the size of the stopped subtrees. Equation (5) and the shift
again give a contradiction. This proves the strict gap.
