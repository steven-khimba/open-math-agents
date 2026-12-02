# Width-four transfer accumulation with a fixed row 5

No unbounded sequence of transfers at width four can have a fixed simple residual row 5. Together with the [exclusion for the row 3](erdos1052-four-row-three-accumulation.md) and the [fixed-width growth theorem](erdos1052-residual-width-transfer.md#an-unbounded-transfer-needs-three-growing-rows), this excludes both \(3/2\) and \(5/3\) as accumulation mantissas along unbounded transfers. For every fixed cutoff \(T<7/4\), only finitely many width-four transfers have mantissa at most \(T\).

Suppose instead that \(D\to\infty\) with 5 fixed. On a subsequence all three other residual rows grow. The successor \(5+1=6\) supplies 3, so one of those rows is \(3^m\) with \(m\to\infty\). The row 5 itself receives precisely one copy of 5 from the other rows. If 3 is the only repeated base, its group has at most three simple descendants and the [fixed-support S-unit theorem](erdos1052-self-transfer-polynomial.md#a-fixed-set-of-repeated-bases-and-bounded-simple-descendants) bounds \(m\). It remains to treat two or three repeated rows.

## Three repeated rows

Write \(3^m,p^e,q^f\) for the repeated rows. Each must supply another repeated base, since an equation \(x^j+1=K2^c\le K(x+1)\) with \(K\in\{1,5\}\) and \(j\ge2\) bounds the row value. Call a row high when its dyadic cost is at least two. The cost of \(3^m\) is one or two according to the parity of \(m\), and the row 5 has cost one. Thus at least one of \(p^e,q^f\) is high in an unbounded family.

If both are high and \(m\) is even, \(3^m\) has no repeated recipient. The high bases are \(3\bmod4\) and any odd factor of an even-power successor is \(1\bmod4\). If both are high and \(m\) is odd, all three rows are high. By [reciprocity](erdos1052-k3-all-repeated-exclusion.md) the only possible graph on the repeated rows is a directed three-cycle. The predecessor of 3 then has successor supported on \(\{2,3,5\}\). Its exponent is odd and at least three, and [Bang–Zsigmondy](https://zenodo.org/records/2131326) requires a primitive prime of order at least six. Neither 3 nor 5 can be that prime.

If \(p^e\) is high and \(q^f\) is low, \(f\) must be odd. Otherwise \(q^f\) could supply neither 3 nor \(p\), as both bases are \(3\bmod4\). A primitive prime at order \(2f\ge6\) must be \(p\), so \(p\nmid q+1\). Since \(q^f\) has dyadic cost one and odd exponent, \(q+1=2K3^a\) with \(K\in\{1,5\}\). If \(a=0\) then \(q=1\) or 9. Thus \(q^f\) supplies both 3 and \(p\). Reciprocity now forbids \(p^e\) from supplying \(q\), so its only possible odd recipients are 3 and 5, again contradicting its primitive prime of order at least six.

## Two repeated rows

Write \(3^m,p^e\) for the repeated rows and \(r\) for the other simple row. The row \(5\) supplies only 3. If \(3^m\) supplies the sole copy of \(r\), then \(p^e+1\) has support in \(\{2,3,5\}\). Its primitive prime of order \(2e\ge4\) must be 5 and \(e=2\). Since \(3\nmid p^2+1\) and at most one copy of 5 is available, this would give \(p^2+1=10\). Thus \(p^e\) supplies \(r\). For positive \(v\) the equations take the form

\[
3^m+1=B p^v,\qquad p^e+1=A r3^u,\qquad r+1=C3^h p^k,
\qquad B=2^dK_0,\quad A=2^cK_p,\quad C=2^\ell K_r,
\quad K_0K_pK_r=5.
\tag{1}
\]

The exponent \(v\) is positive in a growing family since \(B\le20\), and \(v\le e\) by the incoming capacity at \(p\).

### Odd exponent at 3

If \(m\) is odd, \(B=4\), since 5 divides \(3^m+1\) only for \(m\equiv2\pmod4\). The high row \(3^m\) supplies \(p\), so reciprocity gives \(u=0\). If \(k>0\), the reciprocal pair between \(r\) and \(p^e\) forces \(c=\ell=1\), bounding the total cost and hence \(D\). Thus \(k=0\). If \(e\) is even, then \(c=1\) and \(K_p r=(p^e+1)/2\equiv1\pmod4\). Since \(K_p\equiv1\pmod4\), we get \(r\equiv1\pmod4\), so \(\ell=1\), again bounding \(D\).

We may therefore take odd \(e\ge3\). The primitive recipient \(r\) at order \(2e\) does not divide \(p+1\). If 5 is present in the successor, it divides \(p+1\), since raising to an odd exponent is invertible on the multiplicative group modulo 5. Consequently \(p+1=A\). Substituting \(r+1=C3^h\) into \(p^e+1=A r\) gives

\[
p^e+A+1=AC3^h,\qquad 3^m+1=4p^v.
\]

Apply the [two logarithmic bounds for the odd cycle](erdos1052-four-row-three-accumulation.md#the-two-logarithmic-bounds-in-the-odd-cycle), here with the second repeated base fixed at 3 and the fixed prime factors in \(\{2,3,5\}\). Explicitly, the form \(\log(AC3^h/p^e)\) is positive and \(O(p^{1-e})\), uses only \(p,2,3,5\) and has coefficients \(O(e\log p)\). [Matveev](https://www.mathnet.ru/eng/im314) gives \(e\ll1+\log e+\log\log p\). Also \(\log(4(p+1)^v/3^m)\) is positive and \(O(v/p)\), uses only \(2,3,5\), and has coefficients \(O(m)\) since \(v\log p\le m\log 3\). It gives \(\log p\ll1+\log m+\log v\). As \(v\le m\) from \(3^m+1=4p^v\), we have \(\log p\ll1+\log m\). The first bound now gives \(e\ll1+\log m\) by absorbing \(\log e\). Finally \(m\log3\le v\log p+\log4\) and \(v\le e\) give \(m\ll(1+\log m)^2\). This bounds \(m\).

### Even exponent at 3

If \(m\) is even, \(d=1\) and \(p\equiv1\pmod4\) as a recipient of \(3^m\), so \(c=1\). The simple row \(r\) must have unbounded dyadic cost and hence \(r\equiv3\pmod4\). Its supplier \(p^e\) has odd \(e\ge3\). The primitive recipient at order \(2e\) is \(r\), so \(r\nmid p+1\). Again any factor 5 of \(p^e+1\) already divides \(p+1\). Thus

\[
p+1=2K_p3^j,\qquad j\ge1,
\]

because \(j=0\) would give \(p=1\) or 9. In particular \(p\equiv-1\pmod3\). If \(K_0=1\), reduction of \(3^m+1=2p^v\) modulo 3 gives odd \(v\). The [Størmer equation](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D1E5C0B43924214121712B2027CA3740/S0004972714000719a.pdf#page=4) applied to \((3^{m/2})^2+1=2p^v\) forces \(v=1\). But then \(p+1=(3^m+3)/2\) has valuation one at 3, so \(j=1\), bounding \(p\) and \(m\).

If \(K_0=5\), reduction of \(3^m+1=10p^v\) modulo 3 gives even \(v\). Over \(\mathbb Q(\sqrt{10})\), the integral factors \(\sqrt{10}\,p^{v/2}-1\) and \(\sqrt{10}\,p^{v/2}+1\) have product \(3^m\) and difference 2. The two-term [S-unit theorem](https://annals.math.princeton.edu/2002/155-3/p04), with support over 2 and 3, bounds both factors and hence \(m\). This finishes the exclusion for the fixed row 5.
