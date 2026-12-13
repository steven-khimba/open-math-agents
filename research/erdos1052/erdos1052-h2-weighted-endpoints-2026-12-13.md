# A single transfer budget for all binary cutoffs

Use the notation of the [endpoint cut](erdos1052-h2-endpoint-cuts-2026-12-13.md).
All logs are binary. For j = 1,…,a use Y = 2^j and let R_j be the
reduced numerator of (∏low (1+1/X_p))/2. Let O_j be the product
sent from high successors to low bases. Set

    k_j = max(0, floor((Y/(R_j+1) − Y/(2^a+1))/4)),
    F_j = ∏_{0≤i<k_j} (2i+1).

There is one simultaneous inequality

    ∏_j max(1, F_j²/O_j) ≤ W⁴.                                  (1)

Here W is n divided by 2^a, by 2^a+1 and by one copy of each odd
nonseed prime. In fact the log of the left side is at most

    2 Σ_{r,q} min(1, X_q/(X_r−1), 2^a/(X_r−1)) log w_rq,         (2)

where r is odd, q an odd recipient with at least two suppliers and
w_rq the full q-part of X_r+1. Thus a large payment made far above
the recipient's size or above the binary power gets a discount.
The estimate applies to any number of rows and uses no abc input.

For example, for any real h>1 there are at most 4 log W / log h
indices with F_j² ≥ h O_j. The same holds with O_j replaced by the
more accessible 2^L I from the endpoint cut since O_j ≤ 2^L I.
This budget still allows every factor in (1) to equal one.

## Weighted endpoint packing

As in the endpoint cut, cover the odd high rows by disjoint paths
following unique-supplier high recipients. A path ending at x contributes
at most 2/(x−1) to the sum of reciprocals of successors. Give that
endpoint weight u = Y/(2(x−1)). The integer cut then gives

    4 Σ u ≥ Y/(R_j+1) − Y/(2^a+1).

Group endpoints by the odd part d of x+1. Within each group, distinct
successors are separated by factors of at least two. The smallest x−1
is at least Y since Y is even and x odd. As x+1 doubles, x−1 more than
doubles. Thus the group has total weight at most one. Since d ranges
over positive odd integers and the total weight is at least k_j, we get

    log F_j ≤ Σ u log d.

Indeed weight above or at 2i+1 is at least k_j−i for 0 ≤ i < k_j.
Sum against successive log increments, or fill the cheapest k_j places
first. This argument retains fractional weights across cutoffs.

## Charging each payment

Multiply by two. Each endpoint payment to a low base contributes with
coefficient Y/(x−1) ≤ 1, so these contributions total at most log O_j.
Every remaining payment goes to a high base with several suppliers,
by the endpoint condition. Consequently even the positive part of
2 log F_j − log O_j is bounded by the latter weighted contributions.

For a fixed such payment r→q, sum the weights Y/(X_r−1) over j at
which r is an endpoint and q high. Necessarily Y ≤ min(X_r−1,X_q,2^a).
The geometric sum gives (2). The unweighted product of all w_rq in
(2) divides W²: odd payments to a seed divide its residual power in W,
and a nonseed recipient with multiple suppliers has exponent e ≥ 2
with e ≤ 2(e−1). This proves (1).

The exact checks in experiments/h2_weighted_endpoints.py cover all 28
binary cutoffs of the five examples. In each example the left side
of (1) is one. Eleven additional dense synthetic sets of odd rows
exercise the nontrivial weighted packing step only, with repeated odd
parts and F greater than one at every tested scale. These synthetic
sets are not asserted to be unitary perfect.
