# A path bound for the binary exponent without off-tree weights

Use **all** full prime powers X_p=p^e_p of an even unitary perfect n,
including X₂=2^a. Draw p→q with weight q^v_q(X_p+1) for every prime
divisor q of X_p+1. The incoming product at q is X_q times 2 if q=2,
and X_q otherwise. Work in increasing order of X_p. Put

    U_p = product of payments from p to strictly larger powers,
    H_v = {p : X_p ≥ X_v},   L_v = complement of H_v,
    k_v = Σ_{p in H_v} (X_v+1)/(X_p+1).

For v let S_v consist of the low vertices reached as follows. Begin
with any edge from H_v excluding v into L_v. Continue for zero or
more edges along strictly decreasing powers. This uses the actual
transfer graph, with no choice of spanning tree.

**For every row**

    U_v ≤ 2 k_v ∏_{i in S_v} U_i.                              (1)

Thus the recurrence depends on the earlier suppliers accessible from
*other* high rows. Unlike the [subtree order](erdos1052-h2-subtree-order-2026-12-13.md),
it charges no global off-tree product. It also covers primary powers
larger than the binary power.

## Proof

For any set J of rows, let b(J)=2 when 2 belongs to J and 1 otherwise.
If O(J), I(J) are the outgoing and incoming products across the cut,
cancelling the internal weights gives

    ∏_{p in J} (1+1/X_p) = b(J) O(J) / I(J).

For H=H_v this product exceeds one. Integrality and the reciprocal
product bound give

    1/(b(H) O(H)) ≤ 1−I(H)/(b(H) O(H)) ≤ k_v/(X_v+1).

Write O(H)=(X_v+1) O'/U_v, where O' comes only from H excluding v.
Every factor of O' enters S=S_v. Its outgoing edges to the complement
can only go upwards by the decreasing-path closure. Hence

    O' ≤ I(S) ≤ b(S) O(S) ≤ b(S) ∏_{i in S} U_i.

This includes S empty. Since H and S are disjoint, b(H)b(S)≤2,
proving (1).

## Counting only paths used by the binary row

Keep the rows with U_i>1. Add an auxiliary edge i→v if i belongs
to S_v and both are kept. Set P_v=1+Σ_{i in S_v, U_i>1} P_i on
kept rows in ascending order. This counts directed paths ending at v,
including its singleton. With m the total number of rows, (1) gives

    log₂ U_v ≤ P_v log₂(2m).

For any v let T_v be the low suppliers with an edge into H_v. Since
the abundance of H_v is at most two, the same cut gives

    X_v+1 ≤ 2 k_v I(H_v) ≤ 2 k_v ∏_{i in T_v} U_i.

In particular put P=1+Σ_{i in T₂} P_i. Then

    a < P log₂(2m) ≤ P log₂(2a+4),
    a < 4 P log₂(4P).                                         (2)

The second inequality follows since m≤a+2 by the total binary cost.
For the explicit inversion write y=log₂(4P)≥2. At x=4Py we have
2x+4 ≤ 12Py < 2^(4y), using y≤2^y. Then x/P−log₂(2x+4) is
positive and increasing for x≥4Py.

Only vertices below X₂ occur on the counted paths. All such rows
are kept since their successors are even, and in fact each belongs
to T₂. If there are l of them, P≤2^l by the strict ordering.
The graph can reduce this substantially: in a single decreasing
chain with no bypasses or other downward edges into the low prefix,
the corresponding S_v are empty. Formula (2) forces the number of
these paths to diverge in any escaping family. It does not bound
that number uniformly.

The exact script experiments/h2_downhill.py tests each cut, the
intermediate product inequalities and the path bound on all five
example numbers. Their binary P values are 1, 2, 1, 9 and 452.
The last value compares with 2^11=2048 from the size order alone.
