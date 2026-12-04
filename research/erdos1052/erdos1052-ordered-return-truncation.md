# Ordered truncation and rank inversions in return forests

Let \(p^e\) be an odd prime-power row in a unitary perfect number. Retain any nonempty collection of simple returning vertices and their simple ancestors, with selected positive return valuations \(h_1\le\cdots\le h_m\) ordered arbitrarily among ties. Write \(N\) for the retained number of vertices, \(u=N-m\), \(b=e-\sum_i h_i\), and \(A=\prod_v m_v\) for the product of their even multipliers. With \(P\) the retained root product, let \(C=(p^e+1)/P=2W\). Let \(B=b\log_2p,\ E=e\log_2p,\ U=\log_2 A-N,\ w=\log_2 W\). All of \(u,U,w\) are nonnegative. The exact abundance argument gives \(AW<p^b\), or
\[
 B>m+u+U+w.
\]

For each \(0\le j<m\), evaluate the recursive return forest at \(p\) after replacing the full polynomial subtree at every mark of rank \(>j\) by \(-1\). Call the resulting root product \(G_j\). Equivalently, set to zero the monomial factor of each such vertex in its recursion. Changing a marked vertex of rank \(i>j\) introduces an error divisible by \(p^{h_i}\), and products and ancestor recursions preserve divisibility by \(p^{h_{j+1}}\). Therefore \(P\equiv G_j\bmod p^{h_{j+1}}\), and \(p^{h_{j+1}}\mid CG_j-1\). Here the exact identity is \(CP-1=p^e\), and \(h_{j+1}\le e\). The integer \(CG_j-1\) is odd and nonzero.

Put \(H_i=h_i\log_2p\), \(S_j=\sum_{i\le j}H_i\), and \(\kappa=\log_2 3\). Call a rank \(i\le j\) invisible at cut \(j\) when the corresponding marked vertex has an ancestor of rank \(>j\), and let \(D_j\) be the sum of all their \(H_i\). Only visible marks and untruncated unmarked sites contribute multipliers to \(G_j\). Recursively, the absolute value of each nontruncated subtree is bounded by the product of \(p^{h_v}(m_v+1)\) over its contributing vertices, since each child bound is at least one, and a collapsed subtree has bound one. Since \(m_v+1\le(3/2)m_v\), the bits of the multiplier bound are at most \(\kappa(u+j)+U\), and
\[
 |G_j|\le 2^{S_j-D_j+\kappa(u+j)+U}.
\]
The right hand side is at least one. With \(C=2W\ge2\), the additional \(1\) in \(|CG_j-1|\) inflates this upper bound times \(C\) by at most \(3/2\). The divisibility consequently implies
\[
 H_{j+1}\le S_j-D_j+\kappa(u+j)+U+w+\kappa.
\]
Let \(c=\kappa u+U+w+2\kappa\) and \(V_j=S_j+\kappa j+c\). Then \(V_0=c\) and
\[
 V_{j+1}\le2V_j-D_j.
\]

## Absolute outside funding

In particular \(E-B=S_m<2^mc\). For \(F=u+U+w\) we have \(c\le\kappa F+2\kappa\), so
\[
 \frac{E-B}{2^B}<\frac{\kappa F+2\kappa}{2^F}\le2\kappa.
\]
The last function decreases for \(F\ge0\), since \(2\log 2>1\). Also \(B/2^B\le1/(\mathrm e\log 2)<0.531\). Therefore \(E<4p^b\). In particular the outside funding obeys
\[
 b\log_2p>\log_2(e\log_2p)-2
\]
for every nonempty retained selection. The more precise bound displays the penalty for extra cofactor mass, unmarked vertices, and excess multiplier mass, all through \(F\). If the selected forest is empty, the same \(E<4p^b\) follows directly from \(B=E\).

## Ranked ancestor inversions

Call \(i\) an inversion rank when the \(i\)-th ranked marked vertex has a marked strict ancestor at a larger rank. Such an \(i\) is at most \(m-1\) and contributes \(H_i\) to \(D_i\). Since \(V_i=V_{i-1}+H_i+\kappa\) and \(V_i\le2V_{i-1}\), this gives
\[
 V_{i+1}\le2V_i-H_i
 =2V_{i-1}+H_i+2\kappa
 \le3V_{i-1}+\kappa
 \le(7/2)V_{i-1}.
\]
Here \(V_{i-1}\ge c\ge2\kappa\). If there are \(k\) inversion ranks, one parity class contains at least \(\lceil k/2\rceil\) of them, so the associated two-step intervals are disjoint in their steps. Applying the factor \(7/2\) on these intervals instead of \(4\) gives
\[
 E-B=S_m<2^mc(7/8)^{\lceil k/2\rceil},\qquad
 \frac{E-B}{2^B}<\frac{\kappa F+2\kappa}{2^F}(7/8)^{\lceil k/2\rceil}.
\]

Suppose \(B\le \log_2 E+O(\log\log E)\) along a family with \(E\to\infty\). Then the displayed ratio on the left has a lower bound of order \((\log E)^{-O(1)}\). Consequently \(F=O(\log\log E)\) and \(k=O(\log\log E)\). In the stronger constant-gap regime \(B\le\log_2 E+O(1)\), both are \(O(1)\). In particular a highest-ranked marked vertex can have only this many marked descendants, since every marked descendant has smaller rank. This bound applies to each marked vertex with no restriction on the number, width, or depth of the retained trees.


## Large donor bases

The first cut gives
\[
 \log_2p\le H_1\le\kappa u+U+w+\kappa\le\kappa(F+1).
\]
Thus \(F\ge(\log_2p)/\kappa-1\). Substituting this lower bound into the decreasing function above yields
\[
 E-B<2(\log_2p+\kappa)p^{\,b-1/\kappa}.
\]
If the selected returns account for at least half the donor exponent, then \(E-B\ge(e/2)\log_2p\) and \(\log_2p\ge\kappa\). Therefore
\[
 p^{\,b-1/\log_2 3}>e/8,
 \qquad
 b\log_2p>\log_2e+\frac{\log_2p}{\log_2 3}-3.
\]
Also \(F=O(\log\log E)\) in the near-minimum regime forces \(\log_2p=O(\log\log E)\), so the donor prime is at most polylogarithmic in \(E\). In the constant-gap regime \(p\) is bounded.
