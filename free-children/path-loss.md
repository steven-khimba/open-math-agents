# Path loss and the fractional cover

In the ascending search a completion is split into upward paths. If p
is the first vertex and r is the product of x/(x+1) along the path,
call 1−r its loss. H2PathLoss.lean uses rational arithmetic so that a
prime row and its reciprocal factor embed without approximation.

For a first vertex p and tail reciprocal u the identity

    (1 − p u/(p+1))(p+1) = 1 + p(1−u)

reduces every bound to a bound at the parent q. If q+1 ≥ 2p, the
inductive bound (1−u)(q+1) ≤ 2 gives the same bound at p.
If q+1 ≥ kp the bound at p improves from 2 to (k+2)/k.
For q+1 = kp and next vertex s with s+1 ≥ mq, the two-step
bound is (km+m+2)/(km). When k is only a possible first multiplier,
the next even alternative is at least k+2. The maximum in split_bound
covers both alternatives. A path ending before s has no greater loss
than an extension, since each additional reciprocal factor is at most
one. The simple bound covers the untested multiplier cutoff.

For paths i in P with reciprocals rᵢ, their combined loss is at most
the sum of individual losses. Assign each path amounts from resources
j in S. If the assigned amounts cover each loss and each resource
stays within its budget, the sum of budgets bounds the combined loss.
Given current abundance a and positive target L, a budget total below
1−a/L implies a < L times the product of the rᵢ. Thus even including
all the paths the final abundance is strictly below L.

These lemmas verify the inequalities used in deep.cpp and its reserved
variant. Applying them to the executable also requires complete row
generation, a valid partition into paths, correct multiplier exclusions,
valid resource incidences, and outward rounding. These requirements
have not been certified by Lean. The checks do not prove the result
of any exhaustive run on their own.
