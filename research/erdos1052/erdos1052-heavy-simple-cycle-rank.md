# Large simple-mediated circulation and its independent cycle count

Use complete repeated-donor groups in a unitary perfect number. Let \(D\) denote binary transfer, \(G=2^b-D\) its residual integer gap, and \(g=\log(D/G)\). Assume \(g\ge\gamma a\) and that the downstream closure \(Q\) of a polylogarithmic indirectly fed base \(p_0\) has all repeated bases at most \(P\le a^\theta\), for fixed \(\theta<1\). Such a \(p_0\) is furnished in the near-ceiling range by the [local receiver sieve](erdos1052-local-receiver-sieve.md), but the cap on its closure is a separate hypothesis. All logarithms are natural. Put \(r=|Q|\), let \(d_p=e_p-V_{pp}\) be the valuation left after all self-return, put \(B_p=d_p\log p\), and let \(H=\max_p B_p\).

The terminal-component determinant and its downstream extension give \(g\ll\log p_0(1+\sum_{p\in Q}\log d_p)\), using the valuation matrix with the self-return subtracted from the diagonal. Thus
\[
 \log H\gg_{\gamma,\theta} a^{1-\theta}\log a/\log\log a.
\]
The direct repeated feedback bound (3) in the [multiway direct budget](erdos1052-multiway-direct-cross-budget.md) gives a polynomial bound in \(a\) on the total direct internal weight, without any bound on \(e_p\). Exterior input and output and the sum of group losses are \(O(a)\). By the small-receiver SCC escape cut, some cycle of simple-mediated cross edges, followed by a path of such edges to a maximizer of \(B_p\), has every edge of weight \(>H/(4r^2)\), for large \(a\). Indeed, otherwise the heavy predecessor set of that maximizer is acyclic and its incoming mass is at most \(O(a)+\text{direct log mass}+r(r-1)H/(4r^2)\), a contradiction. Each aggregate edge contains an actual physical packet of weight at least its weight divided by \(a+1\).

## Low odd parts force many independent cycle directions

Take any set \(U\) of vertices with \(B_p\ge H/(4r^2)\) and with the odd part of \(d_p\) at most \(\exp(a^{(1-\theta)/10})\). In particular one may take the vertices of the cycle just found if their odd parts satisfy this bound. Let
\[
 T=H\exp[-a^{(1-\theta)/2}],
\]
and form the graph of internal simple-mediated cross edges of log weight \(>T\). For each directed simple cycle \(\Gamma\) in this graph take its vertex indicator \({\bf 1}_\Gamma\), then restrict that indicator to \(U\). There is an absolute \(c>0\) such that these restricted indicators have rank at least
\[
 \min\!\left\{|U|,
   \left\lfloor c(1-\theta)\frac{\log a}{\log\log a}\right\rfloor\right\}
\]
over \(\mathbf Q\), for sufficiently large \(a\) (depending on the fixed hypotheses).

To prove the assertion, balance actual log flow at each group. Its outside-self input is \(B_p\). Its cross-output is smaller by \(K_p\log2-\log A_p>0\), with total loss \(O(a)\). Deleting exterior and direct traffic and all simple-mediated edges of weight at most \(T\) leaves total imbalance \(O(r^2 T+\operatorname{poly}(a))\). Decompose the remaining nonnegative edge flow into directed simple cycles and paths, with total path weight at most half the sum of absolute imbalances. For example, attach a source and sink to account for imbalances, put their common flow on the sink-to-source edge, and decompose the resulting balanced network into simple cycles. Cycles using the artificial edge give the paths. It follows that
\[
 B_p=\sum_{\Gamma\ni p}\lambda_\Gamma+O(r^2 T+\operatorname{poly}(a)),
 \qquad\lambda_\Gamma\ge0.
\]
The error includes both omitted incoming weight and path flow, bounded by the same aggregate order.

If the claimed rank fails for an integer \(t\) up to the displayed bound, select \(t\) rows indexed by vertices of \(U\). There is an integer row relation \(c_p\), of length \(u\le t\), among the restricted cycle-incidence vectors, with \(\sum_p|c_p|\le t^{1+t/2}\). For this choose a minimal dependent subset of rows and use integer cofactors of an independent column submatrix; Hadamard gives the bound because all entries are zero or one. A zero row allows the coefficient one. This produces a nonzero logarithmic form
\[
 \Lambda=\sum_p c_p B_p
\]
bounded in absolute value by \(t^{1+t/2}O(r^2 T+\operatorname{poly}(a))\). It is nonzero by unique factorisation of the distinct primes.

Factor \(2^s\), where \(s\) is the smallest \(v_2(d_p)\) among the relation's nonzero coefficients. For \(M=\exp(a^{(1-\theta)/10})\), all the corresponding \(B_p\) lie between \(H/(4r^2)\) and \(H\), so
\[
 2^s\ge H/(4r^2 M\log P),\qquad
 |c_p|d_p/2^s\le O(t^{t/2}r^2 M\log P).
\]
Apply the rational [Matveev bound](https://www.mathnet.ru/eng/im314) to the normalised form in these at most \(t\) prime logarithms. Its negative logarithm is at most
\[
 C^t (\log(3P))^t
 \bigl(\log M+\log(3r)+t\log(3t)+\log\log(3P)\bigr).
\]
The constant is absolute and absorbs the dimension polynomial. For sufficiently small absolute \(c\), the displayed value and the cost of extracting \(2^s\) are together at most \(a^{(1-\theta)/3}\). This yields \(|\Lambda|\ge H\exp[-a^{(1-\theta)/3}]\) for large \(a\). It contradicts the preceding upper bound at \(T\), since \(\log H\gg a^{1-\theta}\log a/\log\log a\). This proves the rank assertion.

The rank of these vertex indicators is at most the ordinary directed cycle-space dimension of the heavy graph, because taking a circulation to its vector of weighted vertex visits is linear. Therefore low odd parts on many comparably high outside-self rows force many independent simple-mediated cycle directions, not merely one large loop. The condition on the number of comparable high rows is essential to this particular linear-form argument; it does not bound the odd parts or ensure many such rows unconditionally.
