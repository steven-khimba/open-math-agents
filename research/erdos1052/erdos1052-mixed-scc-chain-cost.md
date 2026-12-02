# Cost of chains inside a mixed residual component

In the direct residual supply graph, let \(C\) be a strongly connected component with at least two rows. A row is a singleton high repeated row if it is repeated, its dyadic cost is at least two, and it has exactly one odd recipient in the full direct residual graph. This last condition is global: a row that also sends outside \(C\) is excluded from this class.

Let \(s\) be the count of these singleton rows in \(C\), let \(c_s\) be their total dyadic cost, and write \(E\) for the other rows in \(C\). Let \(K\) be the number of internal directed edges leaving vertices of \(E\), including edges from \(E\) back to \(E\). For \(s>0\), write \(s=Ku+r\) with \(0\le r<K\). If \(P_j\) denotes the \(j\)-th prime and \(S(u)=\sum_{j=1}^u P_j\), then

\[
 c_s\ge K S(u)+rP_{u+1},\qquad s^2+3Ks\le 2Kc_s.   \tag{1}
\]

A singleton high repeated row is Mersenne with prime dyadic cost by the [primitive-divisor argument](erdos1052-k3-all-repeated-exclusion.md). Two consecutive singleton rows have strictly increasing costs by the same [Mersenne-index argument](erdos1052-k3-all-repeated-exclusion.md#three-two-or-zero-high-rows). Thus their chains cannot contain cycles. Each singleton row has its unique arrow inside \(C\) by strong connectivity, and \(E\) is nonempty since the component itself has a cycle.

Start a traversal at each edge from \(E\) into a singleton row. Continue along the unique outgoing arrow, stopping at \(E\) or at a previously visited singleton. Strong connectivity ensures these traversals cover all the singleton rows, by taking the last occurrence of \(E\) on a path to any given singleton. The newly visited segments are disjoint, even if paths merge. Their lengths, padded by zeros to \(K\) entries, sum to \(s\). A segment of length \(m\) costs at least \(S(m)\). Because the increments of \(S\) strictly increase, the smallest sum across \(K\) nonnegative integer lengths of total \(s\) occurs when their lengths differ by at most one. That gives the first inequality of (1). The bound \(P_j\ge j+1\) and Cauchy–Schwarz give the second.

If \(C\) contains \(S_0\) simple rows and \(L_0\) low-cost repeated rows, and its total excess recipient count is \(B=\sum_{v\in C}(d(v)-1)\), where \(d(v)\) counts all odd recipients of \(v\), then

\[
 |E|\le S_0+L_0+B,\qquad K\le |E|+B\le S_0+L_0+2B.
\]

Every row of a nontrivial strongly connected component has at least one internal recipient, so each summand in \(B\) is nonnegative. In addition \(c_s\) is bounded by the bit length of the binary transfer, by the [total residual cost identity](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite). Thus an unusually wide cyclic component requires simple rows, cost-one repeated rows or surplus recipient edges. A bound on those resources would be an additional step toward a uniform width bound.
