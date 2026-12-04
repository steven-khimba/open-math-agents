# Support gaps for unclustered returns in narrow forests

Fix an odd prime-power row \(p^e\) in a unitary perfect number. An odd payment from a row is an odd factor of its successor. Select a nonempty collection of returning simple vertices in the supplier forest of \(p^e\), and retain their simple ancestors. A vertex is simple when its prime occurs to exponent one. Write \(x_v\) for a retained row, \(h_v\) for its selected valuation at \(p\) (zero at unselected vertices), and \(m_v\ge2\) for the even integer in

\[
 x_v+1=m_v p^{h_v}\prod_{u\text{ retained child of }v} x_u.
\]

Let \(N\) be the number of retained vertices, \(L\) the number of leaves of the retained forest, \(H=\sum_v h_v\), \(b=e-H\), and \(A=\prod_v m_v\). Write \(P\) for the product of the retained roots and \(C=(p^e+1)/P\). Each retained root is a distinct odd simple prime dividing \(p^e+1\), so \(C\) is an even integer. If \(W\mid C\) is odd, put \(w=\log_p W\).

Multiplying the row identities cancels each nonroot once and gives the retained abundance \(Ap^H/P\). Including the original row multiplies that ratio by \(1+p^{-e}\). The combined abundance is strictly below 2 since it omits the binary row, which has abundance greater than 1. Thus

\[
 CA=p^b(1+p^{-e})\frac{Ap^H}{P}<2p^b.
\]

Since \(2W\mid C\), this implies \(A<p^b/W\), and \(2^N\le A\) gives \(N<(b-w)\log_2p\). In particular \(b\ge1\).

## Polynomial coefficients controlled by leaf width

Define \(F_v(X)=m_v X^{h_v}\prod_u F_u(X)-1\), and let \(F\) be the product of these polynomials at all retained roots. Then \(F(p)=P\) and \(CF(p)=p^e+1\). Its degree is \(H\). Indeed, each recursive product is nonzero and has the sum of the child degrees plus \(h_v\); subtracting one cannot change a positive degree, and a degree-zero subtree evaluates to its positive row \(x_v\). Each \(F_v\) has an odd constant coefficient by reduction modulo 2. Thus the support of \(F\) begins at degree zero and ends at \(H\).

For the subtree at \(v\), let \(A_v\) be its multiplier product, \(L_v\) its leaf count, and \(B_v=\lVert F_v\rVert_1/A_v\). Then

\[
 B_v\le 2^{L_v}-1/A_v.
\]

At a leaf, \(B_v\le1+1/m_v\le 2-1/m_v\), since \(m_v\ge2\). At a nonleaf, recursion gives \(B_v\le\prod_u B_u+1/A_v\). Choose one child \(u_0\) and use the full induction bound on that child and the coarser \(B_u\le2^{L_u}\) on all others. Then

\[
 \prod_u B_u\le 2^{L_v}-\frac{1}{A_{u_0}}\prod_{u\ne u_0}2^{L_u}\le 2^{L_v}-2/A_v,
\]

because \(A_v=m_v\prod_u A_u\ge2A_{u_0}\). This proves the claimed induction. Multiplying over the forest and using the submultiplicativity of the coefficient norm gives \(\lVert F\rVert_1\le2^L A\).

## Consecutive support degrees

Let \(u<v\le H\) be consecutive degrees in the support of \(F\). The integer

\[
 Z=C\sum_{j\le u}[X^j]F\;p^j-1
\]

is divisible by \(p^v\), because \(CF(p)-1=p^e\), \(v\le H\le e\), and every discarded term has degree at least \(v\). It is odd since \(C\) is even, so it is nonzero. Thus \(p^v\le |Z|\le1+C\lVert F\rVert_1 p^u\). Using \(CA<2p^b\) and \(b\ge1\) gives

\[
 v-u\le b+\log_p(1+2^{L+1}).
\]

If the support has \(K\) degrees, the sum of its \(K-1\) consecutive gaps is exactly \(H=e-b\). The remaining gap from \(H\) to \(e\) is exactly \(b\).

## Counting support by marked sites on covering paths

Each term of the recursive expansion uses the leading product at an ancestor-closed subset of vertices, and uses the constant term \(-1\) at the first missing vertex on each path. Its exponent is the sum of the selected valuations over that ancestor-closed subset. Cancellation can only remove support degrees.

Partition the retained forest into \(L\) disjoint directed paths by choosing one continuing child at every nonleaf. Let \(r_j\) be the number of selected positive valuation sites on the \(j\)th path. An ancestor-closed vertex set intersects each such path in a prefix. Its contribution to the exponent can take only \(r_j+1\) values, the successive distinct prefix sums of positive valuations. Therefore

\[
 K\le\prod_{j=1}^L(r_j+1),\qquad
 e\le b+\left(b+\log_p(1+2^{L+1})\right)
        \left[\prod_{j=1}^L(r_j+1)-1\right].
\]

In particular, for a single retained chain with \(r\) marked sites, \(e\le b+r(b+\log_p5)\), with no clustering condition on the marked valuations. For bounded total leaf width \(L\), since \(\sum_j r_j\le N<(b-w)\log_2p\), the arithmetic-geometric mean inequality also yields

\[
 e\le b+\left(b+\log_p(1+2^{L+1})\right)
       \left[\left(1+\frac{(b-w)\log_2p}{L}\right)^L-1\right].
\]

This is a quadratic bound in \(b\) for one chain and a polynomial bound of degree \(L+1\) for fixed \(p,L\). All retained roots appear in the same polynomial, so the leaf-width bound also applies to disconnected retained forests.

## The first-return valuations

Let \(V_0\) consist of the first marked vertices on each retained path, \(L_0=|V_0|\), and \(h_0=\min_{v\in V_0}h_v\). Write \(A_{\mathrm{pre}}\) for the product of multipliers strictly above these marks, and \(A_{\mathrm{post}}=A/A_{\mathrm{pre}}\). At \(X=0\) the first marked vertices evaluate to \(-1\). Applying the same coefficient-norm induction to the forest truncated at those vertices, with leaf polynomial \(-1\) and leaf multiplier product 1, gives \(|F(0)|\le 2^{L_0} A_{\mathrm{pre}}\). Every positive support degree is at least \(h_0\). The odd, nonzero integer \(CF(0)-1\) is therefore divisible by \(p^{h_0}\). Since \(CA<2p^b\),
\[
 p^{h_0}\le 1+C2^{L_0}A_{\mathrm{pre}}
          < 1+\frac{2^{L_0+1}p^b}{A_{\mathrm{post}}}.
\]
It follows from \(p^{h_0}-1\ge(2/3)p^{h_0}\) that
\[
 b>h_0+\log_p A_{\mathrm{post}}-L_0\log_p 2-\log_p3.
\]
If all retained roots are marked, then \(F(0)=\pm1\), and the factor \(2^{L_0}\) can be removed.

For the local \(547\to137\to23\) fixture in the [resultant note](erdos1052-same-root-repayment.md), \(p=3\), \(e=7\), \(C=4\), and \(F(X)=64X^2-8X-5\). The successive prefix integers are \(-21\) and \(-117\), both nonzero and divisible by \(3\) and \(3^2\), respectively.

## Cutting after an arbitrary ancestor-closed prefix

Let \(V\) be an ancestor-closed proper prefix of the retained forest. Replace each first omitted subtree by the constant \(-1\), giving a polynomial \(F_V\). Let \(A_V,H_V\) be the multiplier product and selected valuation sum within \(V\), and \(L_V\) the leaf count of the truncated forest with its new constant leaves. Let \(d\) be the minimum accumulated marked valuation along a root path through a first omitted vertex. Each changed term has degree at least \(d\). Indeed, the change at its cut vertex contains that vertex's monomial factor, and propagating it toward the root introduces the monomial factors at every ancestor. Hence \(CF_V(p)-1\) is odd, nonzero and divisible by \(p^d\), where \(d\le H\le e\).

The coefficient bound gives \(\lVert F_V\rVert_1\le 2^{L_V}A_V\), and the degree is at most \(H_V\). For \(d\ge1\) the same comparison therefore yields
\[
 b>d-H_V+\log_p(A/A_V)-L_V\log_p2-\log_p3.
\]
On a chain, cut immediately before the \(i\)th of \(r\) marked sites. Then \(d-H_V=h_i\), \(L_V=1\), and \(A/A_V\ge2^{r-i+1}\). Summing over the cuts gives
\[
 e-b<r(b+\log_p6)-(\log_p2)\frac{r(r+1)}2
       \le \frac{(b+\log_p6)^2}{2\log_p 2}.
\]
This bound for a single chain allows any number of selected valuations and any spacing between them.
