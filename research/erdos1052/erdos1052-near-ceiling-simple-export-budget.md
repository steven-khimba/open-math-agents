# Returning simple subtrees near the dyadic ceiling

Let \(D>1\) be the binary transfer, \(b\) the residual dyadic cost,
\(G=2^b-D>0\), \(h=\log(D/G)>0\), and \(\Delta=\log(1+G/D)\).
All logarithms are natural. Every residual physical row \(x\) has
\(x\ge e^h\), because \(1+1/x\le1+G/D\).

Use the [compressed supplier decomposition](erdos1052-compressed-suppliers.md)
and the strongly connected components of its directed graph of repeated
groups. Transfer edges carry the log weight of the actual odd payment.
For a union of components, write \(I,O\) for the products of its
external odd inputs and outputs, \(K\) for its dyadic cost, and \(A\)
for its abundance. The cut gives
\[
  \log I=K\log2+\log O-\log A .
\]
Every nonempty union dissipates odd log weight, since \(K\ge1\)
and \(A\le e^\Delta<2\).

## The input budget for a component antichain

Let \(\mathcal Q\) be an antichain in the condensation DAG.
Its strict predecessors form a predecessor-closed set disjoint
from \(\mathcal Q\). The odd output from that predecessor set is
at most its share of binary transfer, and includes every nonbinary
input to \(\mathcal Q\). Binary transfer directly assigned to
\(\mathcal Q\) uses disjoint valuation units. Thus
\[
  \sum_{Q\in\mathcal Q}\log I_Q\le\log D .
\]
The bound also applies to a single component, irrespective of how
much odd weight it recycles internally. Integrality gives
\(I_Q\ge e^h\), since \(A_Q-1=(2^{K_Q}O_Q-I_Q)/I_Q\le G/D\)
and the numerator is a positive integer.

## Disjoint physical subtrees

Select pairwise disjoint rooted simple subtrees in the groups of
\(\mathcal Q\). Each subtree contains its root \(x_j\) and its simple
descendants through every branch, ending at any payment to a repeated
row. Let \(R_j\) be its log payment to repeated rows inside its own
component and \(U_j\) the log payment outside. If the subtree has
dyadic cost \(C_j\) and abundance \(A_j\), its exact cut gives
\[
   \log x_j-R_j=C_j\log 2+U_j-\log A_j>0 .
\]
Within a component the subtrees draw on disjoint dyadic costs and
cross-output valuation units. Summing and applying the component input
budget gives
\[
   \sum_j(\log x_j-R_j)
   \le \sum_{Q\in\mathcal Q}(\log I_Q+\log A_Q)
   \le \log D+\Delta .
\]
In particular at most \((\log D+\Delta)/h\) of the roots can have no
return to their own component. For \(0<\eta<1\), at most
\((\log D+\Delta)/[(1-\eta)h]\) can have \(R_j<\eta\log x_j\).
This charges distinct physical subtrees even if their repeated targets
coincide.

For example, take \(L>4(\log D+\Delta)/h\) disjoint roots from one
component with \(k\) repeated donors. More than \(L/2\) of the subtrees
return at least \(h/2\) in odd log weight. At most \(L/4\) subtrees
can have more than \(4b/L\) simple rows by the dyadic budget. At least
\(L/4\) distinct subtrees therefore each contain an actual simple-row
payment to one repeated prime of log weight at least \(hL/(8kb)\).
Indeed, in a subtree with at most \(4b/L\) simple rows there are at
most \(4kb/L\) row-and-target pairs among which to split the return.
