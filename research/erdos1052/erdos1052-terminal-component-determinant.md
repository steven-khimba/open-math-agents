# A two-logarithm bound in a terminal transfer component

Let \(S\) be a terminal strongly connected component of the repeated-prime graph of a unitary perfect number. Use the [compressed supplier decomposition](erdos1052-compressed-suppliers.md), so the group at \(p\in S\) consists of \(p^{e_p}\) and its simple descendants. Write \(A_p\) for the group abundance, \(c_p\) for its dyadic cost, and \(D_p\) for its odd transfer product. Terminality means that every \(D_p\) is supported on \(S\). Let \(X\) be the least physical row value among the groups in \(S\), including their simple rows.

Set \(V_{pq}=v_q(D_p)\), with sources as rows and recipients as columns, and write

\[
 M=\operatorname{diag}(e_p)-V,
 \qquad \Delta=\det M,
 \qquad d_q=e_q-V_{qq}.
\]

Then \(\Delta\) is a positive integer and \(\Delta\le\prod_{q\in S}d_q\). For each \(p\in S\), define \(b_p=(\operatorname{adj}(M)c)_p\) and

\[
 h_p=\frac{\Delta}{\gcd(\Delta,b_p)}.
\]

There is an absolute effective constant \(K\) such that, for every \(p\in S\),

\[
 \log X\le K\log p\,(1+\log h_p).
 \tag{1}
\]

If \(h_p=1\), an elementary estimate gives \(X<p^2\). Taking the least base \(p\) in \(S\), a component whose groups contain only repeated rows therefore satisfies

\[
 \min_{q\in S}e_q\le K(1+\log h_p)
 \le K\left(1+\sum_{q\in S}\log d_q\right),
 \qquad h_p\ge2.
\]

The bound uses the valuations left after self-return. Its constant is independent of the number and heights of the receiving primes.

## The valuation matrix and its inverse

The residual demand after internal supply is \(u_q=e_q-\sum_{p\in S}V_{pq}\ge0\). At least one \(u_q\) is positive. Otherwise \(\prod_{p\in S}D_p=\prod_{p\in S}p^{e_p}\), contradicting \(D_p<p^{e_p}\) for each repeated origin. Now \(d_q=u_q+\sum_{p\ne q}V_{pq}\). It is positive at each \(q\) by strong connectivity if \(S\) has more than one vertex, and by the positive external demand if it has one.

Set \(Q_{pq}=V_{pq}/d_q\) for \(p\ne q\), with zero diagonal. Then \(M=(I-Q)\operatorname{diag}(d_q)\). In the transition convention for \(Q\), a column is the current state and a row is the next state. Thus the transitions follow supply edges backwards, and the missing column mass \(u_q/d_q\) is the absorption probability at \(q\). Every state can reach one with positive absorption probability. Finiteness therefore gives some power \(Q^m\) with all column sums strictly below one. It follows that \(I-Q\) is invertible, that \((I-Q)^{-1}=\sum_{j\ge0}Q^j\) is entrywise nonnegative, and that \(M^{-1}=\operatorname{diag}(d_q^{-1})(I-Q)^{-1}\).

For \(0\le t\le1\), the real determinant \(\det(I-tQ)\) is positive by continuity and invertibility. It decreases since

\[
 \frac{d}{dt}\log\det(I-tQ)
   =-\operatorname{tr}((I-tQ)^{-1}Q)\le0.
\]

The inverse is nonnegative by the same series. Hence \(0<\det(I-Q)\le1\) and \(0<\Delta\le\prod_{q\in S}d_q\). The adjugate \(H=\Delta M^{-1}\) is nonnegative and \(H_{pp}>0\).

The coefficient bounds can also be taken row by row. One has
\[
 0\le H_{pq}\le H_{pp}\le\prod_{r\in S,\ r\ne p}d_r.
\]
The entry \(((I-Q)^{-1})_{pq}\) counts expected visits to \(p\) from a start at \(q\) before absorption. Conditional on the first visit to \(p\), the remaining expected count including that first visit is the same as when starting at \(p\). This gives \(H_{pq}\le H_{pp}\) since \(M^{-1}\) scales the entire row by \(d_p^{-1}\). The diagonal cofactor is the determinant of the principal submatrix with \(p\) removed. Restricting \(Q\) to the remaining indices adds absorption on exiting them, so the same determinant argument bounds this cofactor by the product of the remaining \(d_r\).

## Eliminating the other prime bases

With column vectors \(\ell_q=\log A_q\) and \(z_q=\log q\), the group identity is \(Mz=c\log2-\ell\). Multiplying by \(H\) gives the exact equality

\[
 b_p\log2-\Delta\log p
   =\sum_{q\in S}H_{pq}\log A_q>0.
 \tag{2}
\]

All rows in a repeated origin group are odd and contribute at least one unit of dyadic cost. Thus \(\log A_q<c_q/X\), giving

\[
 0<b_p\log2-\Delta\log p<\frac{b_p}{X}.
 \tag{3}
\]

Divide (3) by \(g=\gcd(\Delta,b_p)\), and let \(m_p=b_p/g\). Since \(X\ge3\) and \(\log2>2/3\),

\[
 m_p<3h_p\log p,
 \qquad
 \frac{m_p\log2}{\log p}<2h_p.
\]

Apply Corollary 2.3 of [Matveev](https://www.mathnet.ru/eng/im314) to the positive linear form \(m_p\log2-h_p\log p\) over \(\mathbb Q\). Use heights \(\log2,\log p\), with \(p\) last, so the weighted parameter (1.3) is \(\max(1,h_p,m_p\log2/\log p)\le2h_p\). Consequently the negative logarithm of the form is at most \(K_0\log p(1+\log h_p)\) for an absolute effective constant \(K_0\). By (3), \(\log X\) is smaller than this quantity plus \(\log m_p\). The bound on \(m_p\) above absorbs the latter term into (1).

If \(h_p=1\), positivity gives \(2^{m_p}\ge p+1\). Suppose \(X\ge p^2\). Then (3) and \(\log(1+1/p)>1/(p+1)\) give

\[
 \frac{1}{p+1}<m_p\log2-\log p<\frac{m_p}{p^2},
 \qquad
 m_p<\frac{\log p}{\log2-1/p^2}.
\]

These inequalities require \((p+1)\log p>p^2\log2-1\). The reverse strict inequality holds at \(p=3\) because \(512/81>e\). The difference \(p^2\log2-1-(p+1)\log p\) increases for real \(p\ge3\), since its derivative is at least \((2\log2-1)p-1/p>0\) by \(\log p\le p-1\). Thus \(X<p^2\).

## Leaving a fixed set of small rows in the linear form

Fix an integer \(T\ge2\) and suppose some physical row in the component exceeds \(T\). Let \(X_T\) be the least such row. Set

\[
 \Lambda_{p,T}=b_p\log2-\Delta\log p
  -\sum_{q\in S}H_{pq}
        \sum_{\substack{x\text{ in group }q\\x\le T}}\log(1+1/x).
\]

Every \(H_{pq}\) is positive by strong connectivity and the inverse formula. Equation (2) therefore gives \(0<\Lambda_{p,T}<b_p/X_T\). The additional logarithms use rational numbers \((x+1)/x\) supported on primes at most \(T+1\). Write the form in those fixed prime logarithms together with \(\log p\), merging occurrences when \(p\le T+1\). For each small prime \(r\le T+1\), the contribution of the frozen part to the absolute coefficient of \(\log r\), times \(\log r\), is at most \(b_p\log(T+1)\). Indeed, each such physical row contributes at most \(\log(T+1)\) before the adjugate weight, and the count in each group is bounded by its cost.

From (3) before dividing by \(g\), one has \(b_p<3\Delta\log p\). Place \(\log p\) last in Matveev's form, with height \(\log p\), retaining that height even if its coefficient is zero. The weighted parameter is then at most \(K_T'\Delta\). All other height factors are bounded in terms of \(T\), so the same comparison yields

\[
 \log X_T\le K_T\log p\,(1+\log\Delta).
\]

With \(T\) fixed, the inequality locates a row above the entire frozen prefix without introducing heights of the other receiving bases into the bound.

## Extending the bound across several components

For an arbitrary repeated origin \(p\), let \(S_p\) contain \(p\) and all repeated origins reachable from it by supply edges. By construction every odd transfer from a group in \(S_p\) stays in \(S_p\). Each state in the backwards chain can reach an absorbing state. Otherwise the states reachable backwards from that state would form a nonempty set \(U\) with no supply from outside \(U\). Every demand of the bases in \(U\) would then be filled by the groups in \(U\), giving \(\prod_{q\in U}q^{e_q}\le\prod_{q\in U}D_q\). This contradicts \(D_q<q^{e_q}\). Thus the same matrix proof and (1) apply with \(X\) the least physical row in the downstream groups of \(p\). The row of the inverse at \(p\) is strictly positive on all of \(S_p\), so the frozen-prefix estimate also applies there.

The denominator in (1) can be bounded along component paths. On the condensation graph of \(S_p\), let \(M_C\) be the internal valuation matrix of a component \(C\), and set \(\delta_C=\det M_C>0\). Every block is invertible by the preceding absorption argument or by invertibility of the full block triangular matrix. For a path starting in the component of \(p\), form the product of \(\delta_C\) over its vertices, including both endpoints. Let \(L_p\) be the least common multiple of these products over all such paths, including the path containing just the component of \(p\). Then \(h_p\mid L_p\).

Indeed, the rational coefficient of \(\log 2\) in the eliminated equation for \(\log p\) is the coordinate of \(M^{-1}c\) at \(p\). For a component \(C\), the vector of these coefficients is \(M_C^{-1}\) applied to \(c_C\) plus the sum of integer transfer blocks times the downstream coefficient vectors. Iterating this equality on the acyclic condensation graph gives one matrix product for each path. The path's denominator divides the product of its block determinants, since each \(M_C^{-1}=\operatorname{adj}(M_C)/\delta_C\). Adding the path terms proves the divisibility. For example, if every path from \(p\) has at most \(b\) vertices and every \(\delta_C\) divides a fixed integer \(D_0\), then \(L_p\mid D_0^b\), independently of the number of components. The bound remains conditional on controlling the determinants along those paths.

## Exact checks in small components

For \(90=2\cdot3^2\cdot5\), the sole repeated origin is 3 with simple child 5. The group has \(M=[1]\), \(c=[2]\), and \(A_3=4/3\). Equation (2) is \(2^2/3=4/3\). For Wall's number the sole repeated origin is 5, with simple descendants \(79,157,313\), giving \(M=[3]\), \(c=[7]\), and \(2^7/5^3=128/125=A_5\).

As a local terminal balance, take \(5^2\to13\to7\) and \(7^2\to5^2\), with one external copy of 7. In order \((5,7)\),

\[
 M=\begin{pmatrix}2&-1\\-2&2\end{pmatrix},\quad
 H=\begin{pmatrix}2&1\\2&2\end{pmatrix},\quad
 \Delta=2,\quad c=\begin{pmatrix}2\\1\end{pmatrix},\quad
 A=\begin{pmatrix}28/25\\50/49\end{pmatrix}.
\]

The two identities are \((28/25)^2(50/49)=2^5/5^2\) and \((28/25)^2(50/49)^2=2^6/7^2\). The reduced denominator at 7 is one, consistent with \(X=13<7^2\). This component is a local example with specified external input.

The determinant can grow as new repeated bases and new transfer edges appear. A uniform bound on the binary exponent remains open when the determinants and the component paths can grow.
