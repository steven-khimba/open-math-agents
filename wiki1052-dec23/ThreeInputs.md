# A limit on repeated transfers with three incoming payments

Use [RadicalTail](RadicalTail.md), including its rational abc input,
notation, size condition (2) and P≤CA. Take all transfers from the
S-trees into S before any deletion. Count individual payments, so
different sending rows of one tree are separate. At each receiving
prime keep its three largest such payments (or all if fewer), and
let L be the total discarded log weight. Put p=3/2.

Then

    ||(H_s)||_p ≪ P + 1 + J + M_out + L.

In particular, if J+M_out+L=O(A), at most O_C(λ^(−3/2)) roots
have height ≥λA, with constants also depending on the O(A) bound.
No hypothesis on the binary tail is needed. This bounds the size
of repeated transfers even when the network contains cycles.

## Proof

Write w for the vector of kept payments. For each tree and k=1,...,5 take the k largest
kept payments from this tree, padding with zeros. Delete their
sending rows in RadicalTail (1). The total z before deletion is
at most H_s+j_s+1 by cancellation. Therefore the sum of those k
payments is at most

    (1−2^(−k))H_s + ηH_s + e_s,

where e_s=o_s+4j_s+D_S+log(2a+2)+O_η(1) with a sufficiently
large positive constant. The full kept sum is ≤H_s+j_s+1.
Use the following removal rule.

For sorted original entries x_i, set X_k=Σ_{i≤k}x_i and let Y_k
be the cumulative sum of H_s times

    (1/2,1/4,1/8,1/16,1/32,1/32,0,...).

Take D_k=max(0,max_{i≤k}(X_i−Y_i)), D_0=0. Remove D_k−D_{k−1}
from entry k. The remainder is min(x_k,Y_k−X_{k−1}+D_{k−1}).
It is nonnegative and decreasing, as follows. If entry
k was reduced, the new prefix equals Y_k, so the next remainder
is at most the next increment of Y, at most the kth increment,
itself at most the kth remainder. Otherwise use x_{k+1}≤x_k.
The total removed is ≤ηH_s+e_s by the prefix bounds and the full
sum bound. Pad lists to equal length throughout.

The remaining vector is weakly majorised by the displayed vector
scaled by H_s. Thus its sum of pth powers is at most q H_s^p where

    q = Σ_{i=1}^5 2^(−ip) + 2^(−5p) < 1/√3.

Indeed the prefix inequalities bound the sum of positive parts
above every threshold u by taking the maximum prefix sum minus
its length times u. Integrate against p(p−1)u^(p−2) du.
Minkowski now gives

    ||w||_p ≤ (q^(1/p)+η)||H||_p + Σ e_s.

Here Σe_s ≤ J+5M_out+o_η(A) by RadicalTail. On the receiving
side, write h_r for the sum kept at r. Hölder gives
||h||_p ≤ 3^(1−1/p)||w||_p.

It remains to bound Σ(H_r−h_r). The outside sources 2 and U
send at most P+1 into R by cancelling the selected path edges
and terminal binary payments, using total log abundance one.
Let Z consist of R vertices outside all S-trees. Every payment
from an S-tree into Z is unkept in the original forest and so
costs part of M_out. Odd output from Z into S is bounded by all
input into Z from outside Z, by cancellation and the fact each
odd row sends at least one bit to 2. Hence direct external inputs
into S and those via Z together cost at most P+1+M_out. Adding
L bounds the claimed deficit. Combining the two norm inequalities
and absorbing the coefficient for sufficiently small fixed η
proves the result, since A=O(P) by SharedFlow.

This is a written proof. It allows arbitrarily many small roots,
and the argument loses its strict contraction for four inputs.
It gives no general bound on L or P.

[Finite checks](check_three_inputs.py) cover 125,970 sorted lists and verify the numerical margin by rational bounds ([output](three_inputs.log)).
