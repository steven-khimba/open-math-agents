# Resultant bound for several returns through the same simple root

Fix an odd prime-power row \(p^e\) in a unitary perfect number. Select any finite set of simple vertices returning to \(p\) in its simple supplier forest. Retain the selected vertices and all their simple ancestors. A vertex \(v\) of full value \(x_v\) has an identity

\[
 x_v+1=m_v p^{h_v}\prod_{w\text{ retained child of }v}x_w,
\]

where \(h_v\) is the selected valuation at that vertex, or zero when it is unselected, and \(m_v\ge2\) is even. The multiplier includes all omitted odd payments, including unselected returns to \(p\). For a retained root \(q_i\), let \(H_i=\sum_v h_v\) and \(A_i=\prod_v m_v\) over its tree. Put \(b=e-\sum_i H_i\). If \(W\) is any positive odd divisor of \((p^e+1)/\prod_i q_i\), write \(w=\log_p W\). Cancellation over each tree gives its abundance \(A_i p^{H_i}/q_i\). Distinct root trees are disjoint because each simple prime has only one incoming valuation. Their abundances times \(1+p^{-e}\) have product strictly below 2, since the binary row is omitted. The root product is odd and divides \(p^e+1\), so \(2W\prod_i q_i\le p^e+1\). Consequently

\[
 \sum_i\log_p A_i < b-w.
\]

## A polynomial root at any integer scale

Choose independently a positive integer \(g_i\) for each tree. Write \(h_v=g_i d_v+r_v\), \(0\le r_v<g_i\). Set \(D_i=\sum_v d_v\), \(R_i=\sum_v r_v\), and \(H'_i=g_iD_i=H_i-R_i\). Recursively define integer polynomials

\[
 F_v(Y)=m_vp^{r_v}Y^{d_v}\prod_{w\text{ retained child of }v}F_w(Y)-1.
\]

For every vertex \(F_v(p^{g_i})=x_v\). Also \(|F_v(y)|\ge1\) whenever \(|y|\ge1\), by induction from the leaves and the triangle inequality. Thus every complex root of the root polynomial \(F_i\) lies strictly inside the unit disc. Its constant coefficient is odd, by reduction modulo 2. Its degree is \(D_i\). For this last statement, if a subtree has total degree zero, the polynomial evaluates everywhere to the positive integer \(x_v\). For positive degree, the product before subtracting one has the sum of the child degrees plus \(d_v\), and its leading coefficient is even and positive. In either case the positive leading coefficient is at most the product \(\prod_v(m_vp^{r_v})\) over the subtree. For degree zero this also follows from subtree abundance \(\prod_v(m_vp^{r_v})/x_v>1\). In particular, write \(A'_i=A_i p^{R_i}\), an upper bound for the leading coefficient of \(F_i\).

Write \(e=k_i g_i+s_i\) with \(0\le s_i<g_i\). Then \(q_i\), which divides \(p^e+1\), divides the resultants of \(F_i\) with both

\[
 G_-(Y)=p^{s_i}Y^{k_i}+1,\qquad G_+(Y)=Y^{k_i+1}+p^{g_i-s_i}.
\]

Both binomials vanish at \(p^{g_i}\) modulo \(q_i\). For \(D_i>0\) one has \(g_i\le H_i\le e\), so \(k_i\ge1\). Each binomial has odd leading coefficient. The polynomial recursion gives \(F_i\equiv1\bmod2\). The resultants are therefore odd, in particular nonzero. Over \(\mathbb F_2\) the binomial is monic, and the resultant, up to sign, is the determinant of multiplication by \(F_i\) modulo that binomial. The multiplication map is the identity. This also allows \(p\) to divide the multipliers.

When \(D_i>0\), use the resultant for the smaller of \(s_i,g_i-s_i\). Its absolute value is at most

\[
 (A'_i)^{k_i+1}2^{D_i}p^{H'_i/2},
\]

by the product formula for resultants and \(|\alpha|<1\) at every root \(\alpha\) of \(F_i\). Divisibility by \(q_i\) bounds \(q_i\) by the same quantity. For \(D_i=0\), the elementary bound \(q_i<A'_i\) suffices instead. Abundance gives \(q_i>A'_i p^{H'_i}/2\). In the positive-degree case, comparison therefore yields

\[
 \frac{H'_i}{2}<k_i(\log_p A_i+R_i)+(D_i+1)\log_p2.
\]

## Aggregate inequality with independent scales

Multiply the local inequality by \(g_i/e\), sum over positive-degree trees, and use \(k_i g_i\le e\). This gives

\[
 b-w+\sum_iR_i>
 \frac{\sum_{i:D_i>0}g_iH'_i}{2e}
 -\frac{\log_p2}{e}\sum_{i:D_i>0}(H'_i+g_i).
\]

The error term is at most \(2\log_p2\), since \(g_i\le H'_i\) on positive-degree trees and \(\sum H'_i\le e\). In particular, if all selected valuations in the ith tree are multiples of \(g_i\), then \(R_i=0\) and \(H'_i=H_i\). The resulting bound charges their total return size times that common divisor. It allows arbitrarily many selected vertices per root. Rounding noncommensurate valuations costs only the sum of their remainders.

For few selected sites, the [ranked return bound](erdos1052-return-forest-congruence.md) already gives a stronger explicit estimate. The aggregate inequality here is aimed at growing return counts with large common valuation scales.

## Exact local replay

Take \(p=3\), \(e=7\), and the root \(547\mid3^7+1\). The path satisfies \(548=4\cdot137\), \(138=2\cdot3\cdot23\) and \(24=8\cdot3\). It returns two selected units through the same root. At scale \(g=1\) the resulting polynomial is \(F(Y)=64Y^2-8Y-5\), with \(F(3)=547\). The resultants with \(Y^7+1\) and \(Y^8+3\) are \(4400690941651\) and \(2533465598064097\), respectively. Both are nonzero and exactly divisible by 547. This is a local supplier tree, with no assertion that these rows extend to a unitary perfect number.

## If the scale divides the donor exponent

Using each resultant separately gives the sharper local inequality
\[
 H'_i<
 \min\left\{(k_i-1)(\log_p A_i+R_i)+D_i s_i,\;
               k_i(\log_p A_i+R_i)+D_i(g_i-s_i)\right\}
 +(D_i+1)\log_p2.
\]
Indeed the two product bounds use \((A'_i)^{k_i}2^{D_i}p^{D_i s_i}\) and \((A'_i)^{k_i+1}2^{D_i}p^{D_i(g_i-s_i)}\), respectively. If the selected valuations and donor exponent are all divisible by the corresponding scales, this gives
\[
 b-w>\frac{\sum_i g_i H_i}{e}-2\log_p2.
\]
This covers dyadically clustered returns into a row whose exponent is a power of two.

## A limitation of choosing scales from valuations alone

Comparable large valuations need not admit a common scale with a small remainder. Take \(m=\lceil 3\log L/\log\log L\rceil\) independent integers in \([L,2L)\), for a large integer \(L\). For any integer \(4m\le g\le2L\), the probability of a particular residue at one site is at most \(1/g+1/L\le3/g\). The number of vectors of nonnegative residues with total at most \(g/2\) is at most \(\binom{\lfloor g/2\rfloor+m}{m}\le(3g/4)^m/m!\). The probability of such a low total at some scale in this range is therefore at most \(2L(9/4)^m/m!\), which tends to zero by Stirling's formula. Scales above \(2L\) have degree zero.

These profiles are an obstruction to the scale-selection argument. They impose no prime or supplier-tree relations. A bound for those valuation profiles must exploit additional arithmetic of the rows.
