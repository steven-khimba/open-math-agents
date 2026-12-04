# Quadratic repayment for a fork with arbitrarily many branches

Let \(p^e\) be an odd prime-power row in a unitary perfect number. Retain one simple root \(q\) and suppose its retained return tree consists of a fork at \(q\), followed by an arbitrary simple path on each branch. The root may be marked, and each branch retains only its final marked return. All other payments, including unselected returns, are absorbed in the even multipliers of the retained identities. Write \(h_0\) for the root's selected return, \(d_i\) for the selected return of branch \(i\), \(r\) for the branch count, \(H=h_0+\sum_i d_i\), \(b=e-H\), and \(A\) for the multiplier product over all retained vertices.

Let \(C=(p^e+1)/q\), an even integer. Exact abundance cancellation gives \(CA<2p^b\) and \(A<p^b\), since the combined abundance of the retained rows and original row omits the binary row. In particular \(b>0\).

Write \(q+1=m_0p^{h_0}\prod_i q_i\), where \(q_i\) is the first row in branch \(i\). Then

\[
 C(q+1)=p^e+K,\qquad K=C+1,
\]

so every \(q_i\) divides \(p^e+K\). The reverse expansion along branch \(i\) has the form

\[
 q_i=A_i p^{d_i}-B_i,\qquad 0<B_i<A_i.
\]

Here \(A_i\) is the product of multipliers on this branch. To see the strict bound on \(B_i\), the expansion in a path with \(\ell\) edges contributes at most \(1+\sum_{j=1}^\ell2^{-j}<2\) times the product of the edge multipliers, whereas the terminal multiplier is even and at least two.

Set \(e=kd_i+s\) with \(0\le s<d_i\), and \(g=d_i-s\). From \(A_ip^{d_i}\equiv B_i\) and \(p^e\equiv-K\) modulo \(q_i\), one obtains

\[
 q_i\mid B_i^k p^s+K A_i^k,\qquad
 q_i\mid B_i^{k+1}+K A_i^{k+1}p^g.
\]

Taking the bound with the smaller of \(s,g\) gives \(q_i\le (K+1)A_i^{k+1}p^{d_i/2}\). The lower bound \(q_i>A_i(p^{d_i}-1)\ge (2/3)A_i p^{d_i}\) therefore yields

\[
 d_i^2<2e\log_p A_i+2d_i\log_p\frac{3(K+1)}2.
\]

Put \(\alpha=\log_p2\) and \(c=\log_p(3(K+1)/2)\). There is at least one multiplier on each branch, so \(r\alpha\le\sum_i\log_p A_i<b\). Also \(K+1=C+2<2p^b/A+2\le4p^b\), whence \(c<b+\log_p6\). Summing \(d_i<2c+\sqrt{2e\log_pA_i}\) and applying Cauchy–Schwarz gives

\[
 \sum_i d_i<2r(b+\log_p6)+\sqrt{2er b}
 \le \frac{2b(b+\log_p6)}{\alpha}+b\sqrt{\frac{2e}{\alpha}}.
\]

If \(h_0>0\), the identity \(p^{h_0}\mid q+1\) implies \(p^{h_0}\mid C+1\). Since \(C+1<3p^b/A\), we get \(h_0<b+\log_p3\). This bound also applies when \(h_0=0\). Substituting \(e=b+h_0+\sum_i d_i\) gives \(e=O_p((b+1)^2)\), with no dependence on the number or depths of the branches.

## A stem above the fork

A simple unary stem with total selected valuation \(H_0\) can precede the fork row \(x\). Its expansion reads \(q=A_0p^{H_0}x-B_0\), with \(0\le B_0<A_0p^{H_0}\), so the children of \(x\) divide \(p^e+K\) with \(K=1+C(B_0+A_0p^{H_0})\). Consequently \(\log_p(K+1)\le b+H_0+\log_p6\). An unmarked stem therefore preserves the quadratic bound.

For a marked stem, cut immediately before each of its selected sites and replace the omitted subtree by \(-1\). If the next marked valuation is \(d\) and the earlier stem valuations total \(H_{\mathrm{pre}}\), the polynomial error is divisible by \(p^{H_{\mathrm{pre}}+d}\). The truncated value is negative with absolute value below twice its multiplier product times \(p^{H_{\mathrm{pre}}}\), by the geometric reverse expansion. The odd nonzero difference of \(C\) times that value and 1 therefore gives \(d<b+\log_p6\). The same cut works just before the fork's own marked return if it has one. The number of these marked sites is at most \(b/\alpha\) by \(2^N\le A<p^b\), so \(H_0\) and the sum of stem and fork valuations are \(O_p((b+1)^2)\). Substituting the shifted bound into the branch estimate gives \(e=O_p((b+1)^3)\) with a marked stem, still without a bound on leaf width.
