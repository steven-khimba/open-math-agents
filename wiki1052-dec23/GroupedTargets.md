# A superlogarithmic matching among odd suppliers

Use the hypotheses and the external [truncated Vojta input](SaturatedPaths.md)
of [BoundaryCovers](BoundaryCovers.md). Let n be unitary perfect,
a = ν₂(n) → ∞, h = Ω(oddpart(a)) counting multiplicities,
m = ω(n)−1. Assume log₂ a = O(h) and m = O(h). Fix 0 < δ < 1.
In the graph of **odd** suppliers v paying odd primes q with
log₂ q ≥ a^(1−δ) and at least two suppliers (including 2 if
applicable), let t be the maximum matching size. Then

    t / log₂ h → ∞.                                                   (1)

This is about distinct odd suppliers as well as distinct recipients.
The earlier square-root bound in [LayerPatterns](LayerPatterns.md)
matches layers, which may all use the same supplier 2. That bound
by itself gives no such conclusion for odd suppliers.

There is a refinement if t = o(h). Along a further subsequence
one can select at least γh odd suppliers of **one fixed exponent**,
for some γ>0, such that every subfamily of size at least ηh for
fixed η>0 has matching size divided by log₂ h tending to infinity.
Also their minimum number w of distinct targets satisfies

    w log₂(2 + t/log₂ h) / log₂ h → ∞.                                (2)

For example, if t is at most a fixed power of log h this requires
w divided by (log h)/(log log h) to tend to infinity. This
conclusion only concerns the selected suppliers.

## Ordered sets of targets

Suppose N rows have neighbourhoods R_i, ordered so that no R_i
is contained in the union of any at most K earlier neighbourhoods,
K ≥ 1. This includes the empty union. If a maximal matching has
size b, put L = ⌈b/K⌉. Then

    N ≤ b + K 2^L.                                                    (3)

Remove its b matched rows. Every remaining row uses only matched
targets by maximality. Partition those b targets into K blocks of
size at most L. Each remaining row has a block whose intersection
with that row is contained in no earlier remaining row. Otherwise
one earlier row per block would cover it. Record the index of
one such block and the intersection. No two rows can have the
same record. There are at most K 2^L records. The same proof
works if the rows are all supported on a prescribed set of b
targets, in which case there is no need to remove any rows.

For a degree bound w₀ on the rows, partition each individual
row into K pieces of size at most r = ⌈w₀/K⌉ instead. Each row
has a piece contained in no earlier row. The piece alone identifies
the row, so on b prescribed targets

    N ≤ ∑_{j=0}^{min(b,r)} binom(b,j).                                 (4)

## Applying the count to trees

If (1) fails, pass to a subsequence with t = O(log h), in particular
t = o(h). Use the disjoint trimmed trees of [BoundaryCovers,
equation (6)](BoundaryCovers.md#consequence-for-the-exceptional-matching-case-of-1052)
ordered by nondecreasing virtual root height H_i. There are at
least γ₀ h of them for a fixed γ₀>0. All their graph targets U_i
lie in the set T of t right endpoints of a maximum matching.
For every fixed K, (6) implies the ordered condition on U_i for
all large h, since an earlier tree has height at most H_i.
Thus γ₀ h ≤ K 2^⌈t/K⌉. Choosing K larger than the fixed upper
bound on t/log₂ h contradicts this inequality. This proves (1).

## Keeping just one exponent

Assume t=o(h) and take the same trees and ordering, with sizes
bounded by B. For each nonroot row v in tree i let R_v be its
targets in U_i paid by that row. Define c_v as the smallest
number of earlier trees whose target sets cover R_v, setting
c_v=∞ if impossible and c_v=0 for an empty set.

For some fixed exponent e and some γ>0, there is a subsequence
with at least γh different trees each containing a nonroot row
of exponent e and c_v tending uniformly to infinity. Otherwise
for each e the limsup fraction (count divided by h) of trees
with such a row of exponent e and c_v>K tends to zero as K→∞.
Choose fixed K_e making these fractions eventually below
γ₀/2^(e+3). At stage j enforce the first j bounds and select
one tree avoiding their exceptions and having direct virtual
root radical to T divided by H_i tending to zero. This last
restriction is possible by [the direct overlap estimate](VirtualPairs.md#controlling-reuse-of-a-direct-factor)
summed over the o(h) elements of T.

Pass to limits of the bounded list of relative row heights.
Every positive-limit nonroot has bounded exponent by
[the small-support argument](BoundaryCovers.md#the-suppliers-of-high-degree-can-have-bounded-exponent).
Consequently there is a fixed D bounding these exponents along
the subsequence. All their targets together are covered by
at most B max_{1≤e≤D} K_e earlier trees (zero witnesses if
there are no such rows). The other nonroots contribute o(H_i)
bits in total, and the root contributes o(H_i) bits of radical.
This contradicts (6) with that fixed witness bound.

Choose one indicated row per tree, in the same order. For every
fixed K, eventually no row can be covered by K earlier rows,
since those rows occur in K earlier trees. This property persists
in any subfamily. These are actual graph edges since nonroots
were untrimmed. Applying (3) to any subfamily of at least ηh
rows proves the claimed matching conclusion.

## How many targets per row

Write x=log₂ h and z=log₂(2+t/x). For every fixed C>0, only o(h)
of the chosen rows can have degree ≤ Cx/z. Otherwise apply (4)
to a subfamily of at least ηh such rows, all supported on T.
For fixed K, eventually their degrees are greater than K except
possibly for the first users of a target. There are at most t=o(h)
first users, since any other row of degree at most K is covered
by at most K earlier trees. In particular along the supposed
subsequence Cx/z tends to infinity. Then r=⌈Cx/(Kz)⌉ ≤ 2Cx/(Kz)
eventually and r<t by (1).

For 1≤r≤t, the sum in (4) is at most (exp(1)t/r)^r by using
the binomial expansion at r/t. Taking binary logs gives

    x + log₂ η ≤ r log₂(exp(1)t/r)
               ≤ (2Cx/(Kz)) [ z + log₂ z + log₂(exp(1)K/C) ].

Since z→∞ by (1), any fixed K>2C gives a contradiction.
Discarding rows below a sufficiently slowly increasing sequence
of cutoffs C leaves a positive fraction of h rows satisfying
(2) uniformly. The subfamily conclusion persists.

## Scope and checks

The proof gives no linear bound in (1). Even a linear matching
would still need an arithmetic contradiction. Large m/h and
bounded h remain outside this result. The estimate applies for
each fixed K separately, with no uniform rate of onset.

[Lean](GroupedTargets.lean) checks the fresh block, record count
and final addition of matched rows ([axioms](GroupedTargets.log)).
[Finite tests](check_grouped_targets.py) check 1,200 ordered
families and four systems of quadratic graphs modulo primes
([results](grouped_targets.log)). The geometric input, passage
to subsequences and application to unitary perfect numbers are
written arguments. No claim of independent verification of the
external proof is made.
