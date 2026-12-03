# Collision-aware core packing for binary charge 34

Consider the \(q=5,\ v_2(e)=2,\ w=34\) branch in the [high binary-height split](q5-two-packet-cut.md). The [mandatory binary labels](q5-frontier-paths.md) include \(7,19,31,499\). Every non-inherited terminal at or below \(2^{20}\) in the [core terminal census](q5-s2-core-terminal-roots.md) has at least one of those binary labels in its forced subtree. Thus \(313\) is the only core seed terminal at or below \(2^{20}\). The exponent is at least 92 by the same census, since the alternative \(e=4\) is smaller than the binary charge.

The [small-cut projection](q5-projected-core-cuts.out) reports 14 possible sets of open core vertices at \(2^{14}\), with \(313\) already fixed as a terminal. The packing replay below rules out the set \(\{127,397\}\). The other 13 sets still have relaxed continuations. For three of them the checks force additional ordinary core labels above \(2^{14}\).

| Open labels at \(2^{14}\) | Additional labels forced in the core at \(2^{20}\) |
| --- | --- |
| \(397,10159\) | \(31249\) |
| \(127,12703\) | \(20479,31249\) |
| \(127,397,12799\) | \(20479,31249\) |

## Exact bounds for the packing

Write \(D=78\), \(T=2^{79}/5^{34}\), and let \(g\) be the gain of the ordinary core part through \(2^{14}\). The needed logarithmic gain outside this part is
\[
 \log(T/g)-\log(1+5^{-e}).
\]
To bound this interval, use
\[
 z-z^2/2\le\log(1+z)\le z-z^2/2+z^3/3\qquad(0\le z<1)
\]
with \(z=T/g-1\), and subtract at most \(5^{-92}\) at the lower end. Use the same inequalities with \(z=1/p\) for each ordinary label \(p>2^{14}\), rounding lower bounds down and upper bounds up on the grid with denominator \(2^{80}\).

A component visible through \(2^{20}\) has its forced full descendant subtree there. Its part below \(2^{14}\) must be a union of whole open subtrees from the given projection. A fixed terminal cannot be included. Recursively factoring the ordinary shifts tests this condition and the exclusion of mandatory binary leaves. As the components are disjoint, their leaf masks are disjoint. The tree search chooses any collection of these components with disjoint masks and within the unspent dyadic span. It adds logarithmic gain and span only for their labels above \(2^{14}\). An old open root not covered by a chosen component remains open at \(2^{20}\). The search accepts any compatible cut with disjoint masks, including cuts whose true upper continuation might be smaller than the one used here.

Above \(2^{20}\), each unseen vertex belongs to an upward path from a current open root or from a new ordinary leaf. The first parent of an open root \(p\) has label \(mp-1\), where \(m\equiv2\pmod6\). For the smallest such \(m\) that puts the parent above the cutoff, the rest of the reciprocal path sum is bounded by \(2/(mp-2)\) using doubling of labels minus one. The contributions from unseen leaves use the [sieved geometric tail](check_q257_two_packet_cut.py). When a component replaces several open roots, replace their path caps by the single cap at the new root. Dynamic programming maximizes the sum of the added upper logs and these path-cap changes over disjoint masks within the remaining span. This lets the replay reject incomplete packings if their best total upper bound misses the target.

The terminal tests also use two independent upper bounds for the omitted gain. The first bounds the number of omitted vertices by the unspent dyadic span and their individual logarithmic gain by \(1/(2^{20}+1)\). The second [refines the path caps through \(2^{22}\)](q5-frontier-paths.md), enforcing compatibility with the actual current set of open roots and continuing beyond the outer cutoff with the geometric bound. Summing path bounds allows overlap and so gives an upper bound even when the ordinary forest forks. All discarded packings violate at least one necessary condition.

For \(\{127,397\}\), the scaled required lower logarithmic gain is \(301013263494126264494\). The maximum from the dynamic disjoint packing with its unseen tail is at most \(280104741063662455828\), so the entire projected case is excluded at the initial state.

Run `python3 results/cyclotomic/check_q5_w34_core_packing.py` from the repository root. [Source](check_q5_w34_core_packing.py) · [Output](q5-w34-core-packing.out)
