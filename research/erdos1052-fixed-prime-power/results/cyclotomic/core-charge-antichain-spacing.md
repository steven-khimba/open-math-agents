# Signed antichain spacing in an exact core packet

Let \(q\) be an odd prime. Suppose a finite ordinary core forest has prime roots \(r\) with exact seed product \(2\prod_r r=q^e+1\). Each vertex is \(M\prod_c c-1\), where \(M=2^bq^u\), \(b\ge1\), \(u\ge0\), and the product runs over its ordinary children. Select a nonempty antichain of ordinary vertices \(x\). For each select a sign \(\sigma_x\in\{-1,1\}\) and an integer \(j_x\ge1\) with \(x\equiv\sigma_x\pmod{q^{j_x}}\). Write \(C_x\) for the sum of local charges on the proper ancestors of \(x\), \(k_-\) for the number of negative signs, and \(m=\min_x(j_x+C_x)\). Then
\[
 (q^m-1)
 \prod_{\sigma_x=-1}(q^{j_x}-1)
 \prod_{\sigma_x=1}2q^{j_x}
 \le q^e+1.
 \tag{1}
\]
In particular, when \(q^{\min j_x}\ge2(k_-+1)\),
\[
 \sum_x j_x+\min_x(j_x+C_x)\le e.
 \tag{2}
\]
Positive signs in (1) count powers of \(q\) in \(x-1\), which need not occur anywhere in the ordinary charge budget. The [descendant-first lemma](core-descendant-charge-spacing.md) is a different gain argument that can give a stronger ancestor term when every mark is a local charge on an \(x+1\) shift.

## Proof of the exact signed product inequality

Replace each marked value by \(\sigma_x\), and recompute its proper ancestors by the original shift equations. Leave every other value fixed. All recomputed values are odd nonzero integers. If an ordinary child changes by a multiple of \(q^h\), the containing product changes by a multiple of \(q^h\) as long as all changed children do. The upward multiplier \(2^bq^u\) then adds \(u\) to that precision. Inductively the total forest product changes by a multiple of \(q^m\). Also \(m\le e\): the path from \(x\) to its root has multiplier product at least \(q^{C_x}\), the root exceeds that product times \(x-1\), and \(x-1\ge q^{j_x}\). Each root is at most \((q^e+1)/2\). If the new root product is \(\widehat P\), then \(2\widehat P\equiv1\pmod{q^m}\). Because \(2\widehat P-1\) is a nonzero integer,
\[
 2|\widehat P|\ge q^m-1.
\]

At each recomputed ancestor, write \(z=M\prod_c\widehat c\), so its new value is \(z-1\). For \(z>0\), the local absolute ratio \(|z-1|/|z|\) is at most one. For \(z<0\), the new value is negative and at least one child is negative. Select one negative child for each such ancestor. These selected edges form disjoint paths that end at distinct negative marks, since an unchanged child is positive and every vertex has at most one parent. Along such a path the absolute values grow from one by \(y_{i+1}\ge2y_i+1\). The product of its local ratios is at most
\[
 \prod_{i=1}^{n}\frac{2^{i+1}-1}{2^{i+1}-2}<2.
\]
Thus the entire signed error factor is at most \(2^{k_-}\). This uses the same negative-path telescoping as the [dyadic proxy bound](fermat-charged-prefix-budget.md).

In the original ordinary forest the local factor on that same set of recomputed ancestors is \(v/(v+1)\). The product of its reciprocals is bounded by the product of true gains on the upward paths from the marks. Including overlaps only increases this bound. A path strictly above a mark \(x\) has labels at least \(2^i(x-1)+1\) at the \(i\)-th step. Multiplication and telescoping show that its total gain is at most \(x/(x-1)\). Cancelling all unchanged child factors and using the marked ratios \(1/x\) therefore gives
\[
 \frac{|\widehat P|}{\prod_r r}\le 2^{k_-}\prod_x\frac{1}{x-1}.
\]
Since \((x-1)/2\ge q^{j_x}-1\) at each negative mark and \(x-1\ge2q^{j_x}\) at each positive mark, the seed identity gives (1).

For (2), put \(h=\min j_x\). The left side of (1) is at least
\[
 q^{m+\sum j_x}(1-q^{-h})^{k_-+1}\ge \tfrac12 q^{m+\sum j_x},
\]
under the stated hypothesis. If \(m+\sum j_x\ge e+1\), this exceeds \(q^e+1\) because \(q\ge3\) and \(e\ge1\). This proves the integral bound.

## A complement-mass consequence

Select one charged vertex in each of some distinct terminal components. Let \(j\) be their least local charge, and write the upward composition in component \(i\) as \(p_i=A_i x_i-B_i\), with \(0\le B_i<A_i\). If \(P_{\rm rest}\) is the product of all remaining original roots, the substitution is exactly \(p_i\mapsto-(A_i+B_i)\). The same seed congruence, even without counting charges on the paths, gives
\[
 2 P_{\rm rest}\prod_i(A_i+B_i)\ge q^j-1.
\tag{3}
\]
In particular the selected components cannot carry all but subexponential mass as \(e\to\infty\) if \(j\ge\delta e\) for fixed \(\delta>0\) and the product of their above-vertex multipliers is subexponential. The number of selected vertices is bounded by the charge budget in this regime. Equation (3) then forces \(\log_q P_{\rm rest}\ge\delta e-o(e)\).

## Roots of unity in place of signs

For general residues, take \(F=\mathbb Q(\zeta_{q-1})\), \(d=[F:\mathbb Q]=\varphi(q-1)\), and a prime ideal \(\mathfrak q\) above \(q\). The prime \(q\) splits completely, and reduction modulo \(\mathfrak q\) sends the \((q-1)\)-th roots of unity bijectively to \(\mathbb F_q^*\). For a marked ordinary \(x\), put \(j_x=v_q(x^{q-1}-1)\) and replace it by the unique root of unity congruent to \(x\pmod{\mathfrak q}\). Factoring \(x^{q-1}-1\) in \(F\) shows that the replacement is congruent modulo \(\mathfrak q^{j_x}\), because each other linear factor is a unit at \(\mathfrak q\). Put \(m_0=\min(e,\min_x(j_x+C_x))\). The same propagation makes \(2\widehat P-1\) divisible by \(\mathfrak q^{m_0}\). This algebraic integer is nonzero, since \(1/2\) is not an algebraic integer. Consequently the absolute norm is at least \(q^{m_0}\).

In every complex embedding all marked replacement values have modulus one. All recomputed values have modulus at least one, since \(|z-1|\ge|z|-1\) and \(|z|\) is at least two. To bound the local modulus ratios, let each expanded ancestor choose any child whose subtree contains a mark. Again the selected paths are disjoint and end at marks. On each path, ignore the ratios at most one before the first ratio above one. That first ratio is at most \(3/2\) and makes the output have modulus greater than two. Thereafter the modulus minus one at least doubles at each upward step. The sum of the later ratio excesses is at most \(1/4+\sum_{i\ge1}2^{-i-1}=3/4\). Thus the ratio product is below \((3/2)\exp(3/4)<4\) per path. Cancelling actual gains as before gives in each embedding
\[
 |2\widehat P-1|\le 1+(q^e+1)\prod_x\frac4{x-1}.
\]
Taking the norm and a \(d\)-th root yields the general residue bound
\[
 \big(q^{m_0/d}-1\big)\prod_x(x-1)\le 4^{\#\{x\}}(q^e+1).
\]
This last version permits valuations of \(x^{q-1}-1\) at ordinary vertices in any residue class. The signed inequality (1) is sharper when only the real signs are needed.
