# A choice between lost payments and many suppliers at one root

Use [FractionAll](FractionAll.md), including its draft hypotheses on
the underlying mathematics. We can dispense with the relative height
cap in an actual network. The number of selected trees and the size
of n can both be unrestricted.

Keep S, L_p, d_p, V_p, A_p as in that note, choosing at most k
odd recipients at each seed. Assume Σ log V_p=o(a). For each
**distinct** chosen recipient q choose one tree of at most k
actual odd rows rooted at q. A child represents a positive payment
to that row. At each vertex use the full outgoing payment to
each child, counting that child only once. The cost at the vertex
is the log of the omitted odd outputs plus the log of the incoming
payments other than the parent payment. Ignore all incoming payments
at the tree root. Assume the sum of costs over the chosen trees
is o(a), counting a shared tree once and charging repeated internal
occurrences separately. Write H_q=log Q_q and m_q for the number
of seeds that chose q. Put W=Σ_{p∈S} L_p²/d_p.

**Claim.** For each fixed M, the odd payments made by S that are
either unselected or selected with m_q>M have total log at least
W−o(a). In particular if all but o(a) bits are selected and W≥δa,
then a collection of o(a) distinct targets each selected by a
diverging number of suppliers receives at least W−o(a) bits from
those selections. Each such target has diverging exponent.

## Proof

First the total log of the **distinct** roots satisfies

    Σ_q H_q ≤ k(a+1)+o(a).                                      (1)

At depth j take the union D_j of all rows there, with roots at
zero. At each distinct row retain the children of one occurrence.
The sum of the binary payments there is at most a+1 by unitary
perfection. All retained payments go to D_(j+1). The total entering
any one child is at most its full log height, since the incoming
product is its full power and each supplier at depth j was used
only once. Thus

    Σ_{v∈D_j} H_v ≤ a+1 + Σ_{w∈D_(j+1)} H_w + omitted cost at j.

Here log X_v≤log(X_v+1). Sum through depth k−1. This works even
when rows occur at different depths in different trees.

For m_q≤M the total cost of the tree representations counted **per
incidence** is o(a). Their child values in FractionAll are precisely
the parent payments, with I_v the remaining input. For any fixed
C retain only incidences with H_q≤C L_p. The sum of L_p over
discarded incidences with m_q≤M is at most MΣ H_q/C. Their total
payment is at most this plus o(a) by Σ log V_p=o(a), the bound k
and the o(a) seed count. Apply (2) of FractionAll to the retained
list, take the upper limit after division by a, then let C tend to
infinity. This proves the claim. A slow diagonal choice M→∞ gives
the stated consequence by (1) and Q_q≥q^m_q.

## A stronger restriction when few bits escape

Suppose W≥δa and only o(a) bits are unselected. The targets in the
conclusion can be required to have H_q/L_p tending to infinity
on every retained incidence, alongside m_q→∞, **if** the
per-incidence cost sum is o(a) even before imposing m_q≤M.
Indeed at any fixed C the union of m_q≤M and H_q≤C L_p satisfies
the same estimate by truncating the first part at an arbitrarily
large second cap. Diagonalise both thresholds. On these retained
incidences the payment fraction tends uniformly to zero after
discarding seeds with log V_p>L_p, whose total height is o(a).

A leaf alone cannot serve as one of these oversized targets at
negligible relative cost. For an odd prime q and e≥2,
ν₂(q^e+1)≤log(q+1), so the omitted odd output costs at least
H_q/2−1. The total height of all selected leaf roots with e≥2
is o(a), since the cost is at least a fixed positive multiple
of H_q for q≥3. Thus repeated powers carrying a positive fraction
of the exceptional mass must pass it onwards. The argument allows
that possibility and does not settle finiteness.

## Removing the alternative via the truncated Vojta input

Assume in addition [SaturatedPaths](SaturatedPaths.md), based on
[Theorem A of the OpenAI manuscript](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L249).
This is a conditional deduction using the local written application
of that theorem. **No relative height or supplier count restriction
is needed in (2) of FractionAll for the actual trees above.** Even
the cost hypothesis is needed only once per distinct root. Thus

    Σ_{p∈S} [ A_p−L_p+L_p²/d_p ]₊ = o(a).                          (2)

To see this, write b_q for the cost of the tree at q. There exist
absolute constants E_k and c_k>0 depending only on the tree size
such that

    e_q≥E_k  implies  b_q ≥ c_k H_q.                               (3)

Otherwise there would be a sequence with e_q→∞ and b_q=o(H_q).
Summing the row equations cancels the internal payments and gives

    H_q ≤ Σ_{v in tree} ν₂(X_v+1) + b_q.

One row therefore pays at least H_q/(2k) bits to 2. Take its path
from q, passing to fixed length. At every step X_next divides
I_next (X_current+1) with log I_next≤b_q, so all heights are
O(H_q) by induction. The starting power is the entire Q_q. No
condition on its suppliers enters the path. SaturatedPaths with
prime set {2} and B=1 makes the selected binary payment o(H_q),
a contradiction. This proves (3) by the sequence criterion.

All roots with e_q≥E_k therefore have total height o(a), and the
sum of all selected payments to them is o(a) by the incoming
product identity. Every remaining root has m_q≤e_q<E_k, so repeating the costs once
per incidence still costs o(a). Discard selections at seeds with
log V_p>L_p, whose total height is o(a). At every other remaining
incidence q divides Z_p+1, hence

    H_q ≤ E_k log(Z_p+1) ≤ E_k(2L_p+1) ≤ 3E_k L_p.

Now apply FractionAll directly. Restoring any deleted payment
increases the sum of positive parts by at most its log. This proves
(2) independently of the depth-union count (1).

In particular, suppose some fixed h seeds carry a−o(a) bits and
Σ log V_p=o(a) on them. Whatever bounded lists of actual bounded
trees one chooses at these seeds, if their total cost is o(a),
at least a/h−o(a) bits must go elsewhere. For many small seeds the
stronger order-by-order expression W is essential. The diversion
can be sublinear when W=o(a). The argument supplies neither a
bounded representation of arbitrary outflows nor concentration
of the factorisation of 2^a+1.

[Finite checks](check_shared_forest.py) of the incoming products,
multiplicity counts and one-layer inequality in (1) covered 67,121
pairs of layers on the five known examples ([output](shared_forest.log)).
For a given current and next layer keeping all available payments
minimises the omitted cost. These checks do not test the asymptotic
inputs.
