# Large split payments in arbitrary odd cuts

This is a written extension of [SpineMatching](SpineMatching.md)
using the same [differential estimates](SpineFields.md) and
[positive expansion](PrefixPaths.md). It is conditional on
the truncated Vojta and finite-cover inputs in
[PrefixTorus](PrefixTorus.md). The external proof and the
geometric deductions have not been independently verified.
Logs are binary.

Let n be unitary perfect and G any nonempty set of odd
prime rows. Write X_v=v^ν_v(n), b_v=log X_v, y_v=log v.
Let I be the product of payments from outside G into G,
including the binary source. Put

    H=log I,      E=max_{v∈G} b_v,      L=log E.

Assume E→∞ and |G|≤C L. Call q in G shared if two
different rows of G pay it. There is no assumption on
the exponent of any prime or on the number of its odd
factors.

**Local conclusion.** Fix 0<α<β<1 and η>0. Among integers
j in [αL,βL] satisfying H≤2^j/L, all but at most ηL
have an edge v→q within G with q shared and

    2^j/B ≤ y_q ≤ b_v ≤ B·2^j                               (1)

for a fixed B depending only on C,α,β,η, for large E.
The multiplicity is at most B².

In particular, when H≤E^(1−δ) for fixed 0<δ<1,
there are ≫_{C,δ} L disjoint pairs, with log q≥E^(1−δ)
and both incoming payments at q at least this large in
log size. Use the interval [1−δ/2,1−δ/4] for j/L.
Separate the chosen bands by taking one residue class
modulo an integer greater than 2 log B. The resulting
edges have distinct suppliers and distinct recipients.
The graph has maximum degree two, so greedy deletion
retains at least a third with no repeated endpoint.

For the sparse odd cuts of [LayerMatching](LayerMatching.md)
with H=O(h) and h growing, this gives the linear matching
even when the direct recipients have unbounded exponents.
Indeed |G|≤H+1 and h≤log E, and the argument also works
with E replaced by the log height of any designated row
tending to infinity. In that version one uses only that
there is a row of height E above every fixed multiple of
the selected scale. The supplier is different from the
designated row, but the row could be a target. Delete that
one pair if necessary.

## What changes in the proof

The following checks give the reduction to SpineMatching,
including the potential changes in the numerator support
and in the selection of whole edges.

Write O for the product leaving G, including payments to
2. Cancellation gives

    1 < O/I = ∏_{v∈G}(1+1/X_v) < 2,      log O < H+1.

Thus |G|≤H+1. A whole edge is one to a row with a unique
supplier in the entire graph, that supplier lying in G.
Whole edges form a forest since full powers strictly
decrease, and the sum of their child counts is at most
|G|. An edge within G to a row that is not shared in G
and is not whole has a target receiving a payment from
outside G. All the bases of such targets together cost
at most H in log size. Likewise all bases outside G
paid by G cost at most H+1. These two types of exceptions
will have negligible radical at the selected scale.

Suppose the local conclusion fails along a sequence for
band factors tending to infinity. Use the scale selection
in SpineMatching with L in place of log a, restricting
to the failed indices. Its regularity argument counts
rows and whole degrees, with total O(L), and bounds
the normalised lower sums of b_v and y_v by geometric
summation. The exclusions of two long branches and of
restricted roots use only the whole forest and the same
O(L) count. The discard allowances can be scaled to
sum to less than ηL. In particular all these selections
apply to this subset of indices without any density
assumption on the complementary indices. Write Z=2^j
for the selected scale. Then H=o(Z), |G|=o(Z) and
E/Z→∞.

At any row with b_v/Z of finite positive limit, a paid
target of positive limiting y_q/Z must be whole.
For an internal shared target this would violate the
band exclusion, since y_q≤b_v for odd payments.
The other exceptions have total log base o(Z) by the
preceding cut estimate. All the shared targets of
these rows together have log radical o(Z), using the
lower-sum regularity bound as in PrefixPaths. Thus
the row equations of SpineMatching (1) hold with
exactly the same retained children and with the
other factor in the group of small-radical elements.
The restrictions on descending paths, including the
existence of a retained parent at every infinite
vertex, follow from the same forest exclusions.

## The prefix at an odd cut

For a cutoff s>0 outside the limiting height set use

    C_s = (O/I) ∏_{v∈G, b_v≤sZ} X_v/(X_v+1)
        = ∏_{v∈G, b_v>sZ} (1+1/X_v).

The first expression gives height O(Z) by regularity.
Its reduced denominator has log radical o(Z). Indeed
the I factor costs H, and each whole payment from a
row below the cutoff cancels its child's full power.
The other payments near the cutoff have small radical
as just proved. For the rows below τZ their total log
output is bounded by the lower sum of b_v plus |G|,
so one can then let τ decrease to zero. For t>s
outside the same limiting set we have exactly

    C_t=C_s/F_{s,t},    0<C_t−1≤2|G|·2^(−tZ).

The product F_{s,t} is the abundance on (sZ,tZ].
Strict positivity follows from the row of height E.
This supplies the entire approximation input to
SpineMatching (2), and also the strict inequality
required by the positive expansion when all trees
in a fixed band are finite.

The numerator check is essential here. The extra
factor O/I has no support at any prime of positive
limiting log base divided by Z, since both heights
are o(Z). A frontier prime below s with whole parent
above s therefore survives in the numerator of C_s.
Its incoming payment is unique. More generally a
positive-rate prime in this numerator must come from
a row below the cutoff. If it receives a payment from
below, that payment is whole and cancels its entire
power. Otherwise the entire power survives. An
infinite row of the latter type has a retained parent
above s, hence is a frontier row. After removing the
infinite frontier factors the positive-rate support
consists only of finite tree roots. It is disjoint
from the side roots below the frontier. The remaining
small-base numerator factors and the denominator
have precisely the approximation properties used
in SpineMatching (6), by the same lower-sum bound.

These are the only places where the binary origin
and the full odd list were used. The remainder of
SpineMatching, from the paths crossing one cutoff
through its two derivative contradictions, applies
to the resulting sequence field with scale Z.
It rules out the failed indices and proves (1).

The argument gives no bound on E for groups with
|G|/log E unbounded. It also leaves open how to
exclude the linear matching itself.
