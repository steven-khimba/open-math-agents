# Ancestor-prefix congruences for an odd repeated origin

Fix an odd repeated origin \(w=p^e\) and a repeated receiving prime \(q\) in a fixed finite set \(R\). Let \(x\) be a simple row in the group of \(w\), with \(h=v_q(x+1)>0\). The structure and all transfers in the subtree of \(x\) are unrestricted.

Mark any collection of strict ancestor sites of \(x\) that supply \(q\). These sites can include the origin. Write \(U\) for the total valuation selected at those sites. The conclusion below uses only the other cost and transfer above or beside \(x\). In particular, a bounded number of selected ancestors cannot carry all but \(o(\log w)\) of the outside transfer when \(h\log q\) is a positive fraction of \(\log w\).

## The positive prefix expansion

Use the [compressed supplier decomposition](erdos1052-compressed-suppliers.md) and list the simple ancestry path in root-to-donor order as \(v_0=w,v_1,\ldots,v_\ell=x\). For \(1\le j\le\ell\), fold all side children of \(v_{j-1}\) into its multiplier \(a_j\), so that
\[
 v_{j-1}+1=a_jv_j.
\]
Every \(a_j\) is a positive even integer. Iterating this path in the displayed order gives
\[
 w=Ax-B,\qquad
 A=a_1\cdots a_\ell,\qquad
 B=1+a_1+a_1a_2+\cdots+a_1\cdots a_{\ell-1}.
\]
In particular the offset is built from products of the initial multipliers when the ordering starts at the root. All the terms of \(A+B\) are positive.

Write \(a_j=q^{u_j}m_j\), with \(u_j\) the valuation selected at this ancestor and \(u_j=0\) at unmarked sites. Let \(M=\prod_jm_j\) and \(Y=1+\log((\ell+1)M)\). A folded side subtree of cost \(c\) and transfer \(D'\) has root less than \(2^cD'\), by cancellation of its simple prime factors. These subtrees are disjoint, so
\[
 \log M\le C_{\rm out}\log2+\log D_{\rm out}-U\log q,
 \qquad U=\sum_j u_j,
\]
where \(C_{\rm out},D_{\rm out}\) are the cost and odd transfer of the group outside the subtree of \(x\). Every source of an explicit multiplier or a folded child root is among those outside rows.

Group the terms of \(A+B\) by the selected exponents from the initial products. This gives
\[
 A+B=\sum_{j=0}^t c_jq^{s_j},
 \qquad 0=s_0<\cdots<s_t=U,\qquad c_j\in\mathbb Z_{>0}.
\]
The number \(t\) is at most the number of marked ancestor sites. Set \(s_{t+1}=U+h\). Since \(w+(A+B)=A(x+1)\) and \(q^U\mid A\), every partial prefix gives an exact congruence
\[
 q^{s_{i+1}}\ \mid\ w+G_i,\qquad
 G_i=\sum_{j=0}^i c_jq^{s_j},\qquad 0\le i\le t .
 \tag{1}
\]
The case \(i=t\) uses the full sum and the valuation \(h\) at \(x\). Each \(G_i\) consists of at most \(\ell+1\) initial products, with the selected \(q\)-exponent of each product at most \(s_i\). Consequently
\[
 1+\log G_i\le Y+s_i\log q .
 \tag{2}
\]
This bound comes from the original terms, so grouping the terms introduces no additional cardinality factor.

## Bounds for the next selected exponent

Put \(L=\log w\) and \(F_L(z)=z(1+\log^+(L/z))\). For \(p\ne q\), the congruence (1) shows that the positive integer \(G_i\) is a \(q\)-adic unit. Also \(w+G_i>0\), so the linear form to be estimated is nonzero. Apply Theorem 2 of
[Yu, *p-adic logarithmic forms and group varieties II*](https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf#page=3)
to the ordered bases \(p,-G_i\) and coefficients \(e,-1\), as in the
[two-sided chain bounds](erdos1052-two-sided-chains.md#the-bound-from-the-ancestors).
The last coefficient is the \(q\)-adic unit \(-1\), so its coefficient parameter is \(B_2=1\). In the unramified field \(\mathbb Q(i)\) at odd \(q\), one has the same valuation on rational integers. With \(Z=1+\log G_i\), the two terms in Yu's maximum are bounded by constants depending only on \(p,q\) times \(Z(1+\log(1/\delta))\) and \(\delta\max(3,e)\). Take \(\delta\) to be a sufficiently small fixed multiple of \(\min(1,Z/e)\). If \(G_i=1\), lifting the exponent gives the required bound directly. By (1), (2) and the monotonicity of \(F_L\),
\[
 s_{i+1}\log q\ll_R F_L(Y+s_i\log q)
 \qquad(0\le i\le t).
 \tag{3}
\]

If \(p=q\), the full incoming valuation gives \(U+h\le e\). Hence \(q^{s_{i+1}}\) divides \(w\), and (1) forces it to divide the positive \(G_i\). In this case the simpler estimate is
\[
 (s_{i+1}-s_i)\log q\le Y-1
 \qquad(0\le i\le t).
 \tag{4}
\]
It bounds the last transfer \(h\log q\) by \(Y-1\) even if the number of marked ancestors is unbounded.

## Consequence for a macroscopic supplier

From (3), with a constant depending only on \(R\) and enlarged if necessary,
\[
 Y+s_{i+1}\log q
 \le C_R\bigl(1+\log^+(L/Y)\bigr)(Y+s_i\log q).
\]
Thus
\[
 Y+(U+h)\log q
 \le Y\left(C_R(1+\log^+(L/Y))\right)^{t+1}.
\]
For \(h\log q\ge\theta L\) with fixed \(\theta>0\), any sequence \(Y/L\to0\) must therefore have
\[
 t+1\gg_{R,\theta}\frac{\log(L/Y)}{\log\log(L/Y)} .
\]
In particular a fixed number of macroscopic ancestor sites cannot carry the outside transfer up to \(o(L)\) if the outside dyadic cost is \(o(L)\). The congruences do not force any restriction on the number of downstream sites. When the number of necessary ancestors grows, progressively larger prefix sums on the right of (3) can permit the next valuation to grow as well.
