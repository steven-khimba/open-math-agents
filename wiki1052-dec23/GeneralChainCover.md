# A fixed number of general divisibility paths forces a large radical

Write X_p=p^ν_p(n) for a unitary perfect n, a=ν₂(n), and use binary
logs. An odd path lists distinct odd full powers with each next value
dividing the previous value plus one. Multipliers are arbitrary.
This reverses the general chains of
[lania980's research note](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960).
That note prompted this question. Its enumerations and Lean results
are not used here.

**Conditional draft.** For any fixed path count, along any unbounded
sequence admitting a partition of the odd rows into that many paths,

    log rad(n) / a → ∞.

Allowing the even row in the partition only costs one extra path upon
deletion. At bounded a there are only finitely many solutions by the fixed
row count and successive abundance gaps.

In fact fix C and h. Assume log rad(n) ≤ Ca. Select at most h odd recipients
and cover every payment to them from any supplier, including 2.
In addition choose any matching of odd-to-odd payments, at most one
per supplier and one per recipient. For all sufficiently large a,

    total log weight of uncovered payments to odd recipients ≥ ε(C,h) a

for some ε(C,h)>0. A payment p→q has weight log gcd(X_p+1,X_q).
The product entering odd q is X_q. A path partition covers everything by
taking the first recipient of each path and matching along the paths.
The strengthening over [InfiniteFlows](InfiniteFlows.md) is that
each exceptional recipient can have arbitrarily many suppliers.

The proof assumes the fixed-depth small-support result (2) of
[SaturatedPaths](SaturatedPaths.md), based on the rational-point
[truncated Vojta input](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L249),
and the list estimate (2) of InfiniteFlows. For the radical version
use also the [rational abc input](ArtinForest.md#inputs-and-provenance).
With log n ≤ Ca the separate abc step is unnecessary. The underlying
geometric deductions and list argument remain written proofs.

## Reduction to finitely many lists

Suppose uncovered weight E=o(a) along a sequence. Erase matching links
entering exceptional recipients, still covered. Start a list at each
exceptional recipient and follow the remaining matching. They are
disjoint finite paths because their starts have no matching predecessor
and indegree and outdegree are at most one. Let W be all other odd rows,
including any remaining matching cycles. Total incoming weight to W from
outside W is ≤E. Total outgoing weight, including binary payments, is
≤E+1 by multiplying the abundance factors of W, whose product is ≤2.
Binary payments from odd rows mean t_p=ν₂(X_p+1).

In fact log n ≤ Ka for a fixed K. Indeed abc at increment one
bounds log X_p by twice the sum of log p and the log radical of X_p+1,
plus O(1), so individually log X_p=O_C(a). Sum this inequality over odd
rows. The supplier logs and the matched recipient base logs each cost
at most Ca. Exceptional base q is charged at most ν_q(n) times, costing
at most log X_q=O_C(a) in total. Other odd output costs at most E.
The binary base and constant terms cost O(a) since at most a+1 rows
pay into 2. This proves the size cap.

## No loss at the ends of the lists

Consider any suffix of any list with initial full power X. All receipts
of its rows after the first from outside their matching predecessors
are uncovered. Cancelling just the matching links inside the suffix gives

    sum of binary and all nonmatching outgoing weights on this suffix
        ≤ log X + E + 1.

Even nonmatching payments internal to the suffix are counted on both
sides before applying the bound. The extra one comes from abundance.
Among the first N positions if present one height is at most Ka/N.
Thus all off-link output after N costs at most Ka/N+E+1 per list.

Pass to a subsequence fixing list lengths or letting them tend to
infinity, and taking limits of all heights, base logs and payments
divided by a at each fixed position, and of total transfers between
lists. Every positive limiting total to 2 or to a specified exceptional
recipient from a list includes a positive limiting payment at a fixed
position by the tail estimate. All preceding matching links to that
position have positive limiting weight, since each link supplies the
entire next height up to E.

## A finite circulation

Contract each list to one vertex, keeping 2 as another vertex.
Keep just the limiting total payments between vertices, omitting
loops. Incoming and outgoing weights agree at each vertex by
cancellation, as W costs o(a), each abundance contributes at most
one bit and the binary row has only a one-bit discrepancy up to
its abundance. The outgoing total at 2 is one. All positive edges
into an odd list enter its first row up to negligible error.

Every vertex reachable from 2 by positive edges has a path back to 2.
Indeed the set reachable from any such vertex has zero outgoing flow,
so it has zero incoming flow too. This excludes one-way transfers
into disconnected cycles.

Each reachable list starts at a prime of positive limiting base log
divided by a. Otherwise follow a simple positive path back to 2 and
expand its edges using the fixed positions above. This gives a fixed
finite sequence of odd rows of positive limiting full height ending
in a positive binary payment. Restart at the last row with zero
limiting base log. Its exponent diverges. All subsequent rows have
bounded exponents. Since each next base divides the preceding successor,

    X_next | (X_previous + 1)^B

for some fixed B. The initial height is comparable to a. Apply
SaturatedPaths (2) with S={2}. This forbids the last positive binary
payment, including when there are no subsequent rows.

## Returning to the list estimate

Keep the reachable lists. Total payments to omitted odd rows from
2 and the kept rows have weight o(a), by reachability and the bound
on W. Every kept exceptional recipient has bounded exponent, so
there are only boundedly many payments into all of them. Cut the
matching link immediately after each supplier of such a payment
on a kept list, whenever present. The suppliers now end lists.
Every remaining internal link has only uncovered additional inputs
and either uncovered or omitted-target additional odd outputs.
These errors together cost o(a), counting each payment at most
twice. This contradicts InfiniteFlows (2).

The argument leaves both unbounded path count and unrestricted radical
growth open. In particular it gives no absolute upper bound on a.

## Finite accounting checks

[The checker](check_general_chain_cover.py) enumerates all choices of
exceptional recipients and compatible positive matchings on the five
known examples. It checks the suffix inequality, exact omitted-set
abundance and entrance bound, including cases with matching cycles.
[Results](general_chain_cover.log) cover 81,701 choices and 447,855
suffixes, with 649 choices containing omitted cycles. These checks do
not verify the limiting argument or its external inputs.

## Explicit loss at the minimum size, without the geometric input

Here is a separate consequence of [FactorStrip](FactorStrip.md) and
[TwinStrip](TwinStrip.md), subject to those draft strip proofs.
Assume log n=3a+o(a). Retain at most h payments from 2 and at most
k odd payments out of each of the h selected recipients. Allow **every
other odd supplier** to retain its entire output. For fixed h,k the
missed log weight to odd targets divided by a is at least

    1−o(1) if h=0,    3/4−o(1) if h=1,    1/h−o(1) if h≥2.

This applies to the matching and h exceptional recipients above with
k=h+1. It also permits any fixed number of outgoing links per selected
recipient with no matching constraint.

Indeed pass to limits and let z_i be the normalised full log heights
of the selected recipients. Their sum x≤1 equals the retained share
of the binary output because extra inputs to seeds cost o(a) in total.
Each selected seed pays at most two binary units. Thus in units of a
the binary row misses 1−x and these seeds together have x to send
to odd targets. Every retained odd payment of positive rate must go
outside the seed set since extra inputs there cost o(a). Its recipient
has full log height equal to its binary cost up to o(a), as the product
of odd successor parts outside the seeds has log o(a). Hence by the
reduction in TwinStrip the recipient is a simple prime and the payment
rate equals its binary rate. FactorStrip (1) with D=1 bounds the retained
rate from seed i by z_i(1−z_i), independent of k. Thus for h≥1 the loss
is at least

    1−x + Σ z_i² ≥ 1−x+x²/h.

Minimise on [0,1]. In particular equality for h≥2 requires all h
selected seed rates to be 1/h and all other seeds together to be
negligible. This last assertion concerns logarithmic weights only.
