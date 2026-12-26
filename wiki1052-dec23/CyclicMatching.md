# Large shared payments with return paths at the same scale

Use the hypotheses and conditional geometric inputs of
[CutMatching](CutMatching.md). In particular G is a set of
odd rows in a unitary perfect number, E is the largest binary
log of a full power in G, L=log₂ E, |G|≤C L, and H is the
log of the incoming product from outside. Write b_v=log₂ X_v
and y_q=log₂ q. Let M count **all distinct internal payments**
v→q, one per ordered pair, and put

    D=max(1,M/L).

Fix 0<α<β<1 and η>0. There is a fixed B depending only on
C,α,β,η such that, for large E, all but at most ηL of the
integers j in [αL,βL] with H≤2^j/L have the following property.
Write Z=2^j. Keep only the internal payments of log size
at least Z/(BD). In the strongly connected component of the
largest row there is a payment v→q satisfying

    Z/B ≤ y_q ≤ b_v ≤ B Z,                                      (1)

and q receives at least two payments from different rows
of this component. In fact **every** supplier of q belongs
to the component. Each such incoming edge lies on a cycle
of payments of log size at least Z/(BD), and the chosen
payment has multiplicity at most B².

The threshold is of order Z/L without a restriction on
the number of internal payments, since M≤|G|². If M=O(L)
it is of order Z. The constant is uniform over the allowed
groups. The result is a written deduction using the same
unverified geometric arguments as CutMatching.

## Accounting for discarded edges

For a prospective constant B₀≥1 write

    R_j=∑_{w<2^j/(B₀D)} w,

where w ranges over the log sizes of the internal
payments. For a fixed payment the sum of w/2^j over
these indices is at most 2/(B₀D) by a geometric series.
Thus even over the full range of integer scales

    ∑_j R_j/2^j ≤ 2M/(B₀D) ≤ 2L/B₀.                       (2)

Discarding one payment means replacing its contribution
by an external supply to its target and a loss at its
origin. The incoming log weight of any strongly connected
component of the remaining graph is at most H+R_j.
Indeed every row pays strictly less in odd outputs than
its full log height, and the incoming log weights sum to
that height at each row. Traverse the components in a
topological order, retaining the original external
supplies and replacements in the available budget.
Processing a component cannot increase this budget.
The original incoming weight to the component is no
larger than the modified one, as in [Feedback](Feedback.md).

## Using the local proof on different components

If the assertion fails, take a sequence with B₀→∞ and
more than ηL failures for B₀. By (2) we can discard
indices with R_j/2^j>B₀^(−1/2), losing o(L) of them.
At each remaining scale the peak component G_j has
incoming weight o(2^j), uniformly along this sequence.
It contains the largest row, of height E.

We need a single scale selection, since the components
depend on j. Use the regularity and restricted-forest
exclusions of CutMatching on the **original** G, inside
the remaining failed indices, with discard allowance
less than ηL/2. These bounds depend only on the total
number of rows and whole edges, both O(L). They continue
to hold for the selected component at the resulting
scale Z. For the restricted-forest exclusions there
is one point to check.

At a positive limiting scale, every whole edge with
both its supplying height and receiving log base of
finite positive rate has log weight ≫Z. No such edge
can cross the selected component's boundary, since
both the incoming and outgoing weights of G_j are
o(Z) by cancellation. This applies also to the fixed
finite paths and parent edges used in the exclusions.
In particular a vertex with an infinite retained path
in the component has the retained parent given by
the original selection. The parent lies in the same
component. The upper bounds on branching and number
of children are inherited from G.

For this selected component the absence of (1) is
the absence of positive-rate payments to shared
primes at the scale Z. The cut proof applies verbatim
from its row equations onwards. Its prefix uses
the original payments across the boundary of G_j,
not the replacement accounting. Both sides of that
boundary have log weight o(Z). The proof gives a
contradiction, establishing (1).

Finally the incoming bound alone may be only
O(Z/B) for a fixed B. To ensure that all suppliers
are internal, first obtain a band constant B₁ with
exceptional allowance ηL/2. Increase the threshold
denominator to B≥B₁ so large that by (2) at most
ηL/2 scales have R_j≥Z/(2B₁). The peak component
can only grow when the threshold is lowered. On
the surviving scales its incoming weight is less
than Z/B₁, so every payment to q, of size at least
y_q≥Z/B₁, is internal. Each edge has a return path
by strong connectivity.

## Consequence for the sparse case

If H≤E^(1−δ), use the same interval and disjoint
band selection as in CutMatching. There are order L
disjoint supplier–recipient pairs satisfying (1).
For each pair every supplier of the recipient lies
on a directed cycle returning through the component
of the largest row at that scale. The choices need
not have disjoint return paths. In particular a
single high row can still supply many recipients,
which is the remaining concentration issue.
