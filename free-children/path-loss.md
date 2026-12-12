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

## Integer prices

Write U = 2^32 and D = 1−a/L > 0. For a path satisfying
(1−r)b ≤ n with b > 0 and n ≥ 0, the search uses

    f = ceil(U/D)
    demand = min(U, ceil(n f/b)).

The cap is safe only in conjunction with the strict pruning test. If
total < U and the path is covered then demand < U. Thus the cap did
not reduce the price, and round_loss gives (1−r) U ≤ demand D.
Multiplying prices by D/U now puts the budget in the units of prune.

When the price already paid is below demand, let t be the number of
inputs counted with multiplicity. For t > 0 the solver raises each
participating price by (demand−paid+t−1) div t. The lemma raise_price
checks that the new payment covers the demand. If a charge price is
raised, the total budget includes the increase for all available
charges. An input-free start is paid directly from the total.

These lemmas concern exact arithmetic. Lean has not checked the C++
implementation, machine word bounds, generation of rows, partition
into paths, multiplier exclusions or resource incidences. The lemmas
alone do not certify an exhaustive search.
