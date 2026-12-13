# A cost recurrence on the entire transfer tree

Use any [spanning transfer tree](erdos1052-h2-transfer-tree-rank-2026-12-13.md)
of an even unitary perfect number. Let m be its number of odd vertices,
w the number of leaves and T_v the subtree at v including v. Write
B_v=Σ_{p in T_v} t_p for odd v, where t_p=v₂(X_p+1) and X_p is the
full prime power. The tree root is 2 and a=v₂(n). For off-tree
payments p→q of weight q^v_q(X_p+1) set

    D = product of weights with q outside T_p,
    E = product of weights with p outside T_{parent(q)},
    h = floor(log₂(2 D (4w E+2))).

For every odd vertex v one has the elementary inequality

    t_v ≤ h + Σ_{B_p < B_v, p outside T_v} t_p.                  (1)

The sum uses only earlier incomparable vertices. In particular with

    f_0 = 0,    f_i = 1 + Σ_{j=max(1,i−w)}^{i−1} f_j   (i≥1),

we have

    a+1 ≤ h (f_{m+1}−1) ≤ h (2^m−1).                          (2)

The multiplier f_{m+1}−1 equals m for a chain. For width two it
is F_{m+3}−2 with F_1=F_2=1. The earlier rank bound had multiplier
m w^m and included the number of antichains in its logarithmic cost.
No abc or bounded-support hypothesis is used here.

## Cutting by subtree cost

Fix k=B_v. Call odd vertices with B_p<k low, all others high, with
2 high. Low vertices form whole subtrees. Let s be their total cost
and F the product of odd payments from low to high. Every such edge
is off-tree and its recipient is outside the sender's subtree, so F
divides D. By the [integer cut](erdos1052-h2-integer-cuts-2026-12-13.md)
the reduced numerator of half the low abundance is R=max(1,2^(s−1) F)
and

    1 ≤ (R+1) Σ_{high} 1/(X_p+1).

The cancellation giving R works for an arbitrary partition with 2
high. All odd payments into low bases cancel against their full
powers, and one binary copy cancels precisely when low is nonempty.

For an odd high vertex p, multiply all successor equations in T_p.
Write A_p for the product of 1+1/X_r there. Then

    2^B_p / (X_p A_p)
      = (off-tree payments into strict descendants of p)
        / (off-tree payments from T_p).

After cancellation the numerator divides E, since a remaining sender
must lie outside T_p and thus outside the recipient parent's subtree.
As A_p ≤ 2 we have 1/(X_p+1) ≤ 2 E 2^(−B_p).
Vertices at a common B value are incomparable, so they number at
most w. Summing the geometric series and using k≤a+1 gives

    2^k Σ_{high} 1/(X_p+1) ≤ 4w E + 2.

Since R+1 ≤ 2·2^s D this proves k ≤ s+h. All strict descendants of v
belong to low. Subtract their costs from both sides to obtain (1).

## Counting paths through incomparable vertices

Set P(v)=1+Σ P(p) over the same earlier incomparable vertices as in
(1). This counts paths ending at v, including the singleton path,
when an edge means strict B increase and incomparability. Induction
gives t_v ≤ h P(v). For a bound independent of the order, partition
the odd vertices into w chains by continuing one child at each
internal odd vertex. Process vertices in increasing B with arbitrary
tie-breaking. Keep the sum of P in each chain. A new vertex can use
at most all the sums outside its own chain. Thus the updated sum of
its chain is at most one plus the previous total over all chains.

After i steps each chain's sum is bounded by f_j for the step j of
its last update, or zero if untouched. Indeed the last updates before
step i are distinct and the nondecreasing f sequence bounds their sum
by the last w entries before i. This proves the induction and (2).
Replacing the last w entries by all earlier ones gives the final
power-of-two bound. The exact path count can be smaller, particularly
when many subtree sums coincide.

For a tree containing all binary edges, both D and E divide the
product of off-tree weights, which divides W from the
[weighted assignment](erdos1052-h2-weighted-size-2026-12-13.md).
Such a tree exists by breadth-first search. The bound still permits
growing width, long chains and unbounded off-tree payments.

The exact checks in experiments/h2_tree_rank.py verify the crossing
divisibility, both rational tail estimates, (1), the path counts and
(2) at every vertex of all seven trees from the five example numbers.
