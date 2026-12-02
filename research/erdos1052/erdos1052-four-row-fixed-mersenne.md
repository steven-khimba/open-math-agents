# Fixed Mersenne rows at width four

Let \(s=2^z-1\) be a fixed odd Mersenne prime. There is no unbounded sequence of binary transfers at width four with a fixed simple residual row \(s\). The [fixed-width growth theorem](erdos1052-residual-width-transfer.md#an-unbounded-transfer-needs-three-growing-rows) forces the other three rows to grow. The row \(s\) supplies no odd factor and must receive one copy of \(s\). Its abundance is \(2^z/s\). If the growing rows have total dyadic cost \(b'\) and combined abundance \(F\), the exact transfer identity becomes

\[
D=\frac{s2^{b'}}F,\qquad F\longrightarrow1.
\tag{1}
\]

Since \(D>1\), at least one base is repeated, as each prime factor of \(D\) supplies a repeated row. Small binary exponents have bounded transfers, and for binary exponent at least 14 the sole base lies in a fixed finite set. Each repeated origin has at most three simple descendants, so the fixed-support S-unit argument bounds the repeated power. [Sole-base bound](erdos1052-sole-core-terminal-exclusions.md) · [Bounded descendants](erdos1052-self-transfer-polynomial.md#a-fixed-set-of-repeated-bases-and-bounded-simple-descendants)

## Successors with one recipient other than the fixed row

Suppose a growing odd repeated row \(p^e\) with odd \(e\ge3\) has only one odd recipient \(q\) besides the optional fixed \(s\). Write

\[
p^e+1=2^cK q^h,\qquad K\in\{1,s\},\qquad h>0.
\]

The [fixed-primitive-support bound](erdos1052-four-row-fixed-successor.md#two-general-bounds) makes \(q\) primitive at order \(2e\) for sufficiently large rows. Hence \(q\nmid p+1\) and \(p+1=2^c H\), with \(HJ=K\) and \(H,J\in\{1,s\}\). The alternating quotient is \(Jq^h\). If \(J=s\), put \(j=\operatorname{ord}_s(p)/2\). Since \(s\nmid p+1\), we have \(1<j\mid e\) and \(j\le(s-1)/2\). For every proper divisor \(d>1\) of \(e\), the order-\(2d\) primitive prime must be \(s\), since \(q\) has order \(2e\). Thus there is at most one such \(d\), and if present it equals \(j\). This gives \(e=j\) or \(e=j^2\) with \(j\) prime in the latter case. In particular \(e\) is bounded in terms of \(s\) and \(e\ne s\). [Bang–Zsigmondy](https://zenodo.org/records/2131326)

Suppose also \(q+1=2^d L\), where \(L\in\{1,s\}\). On an edge with \(d\le c\) we have \(p\equiv q\equiv-1\pmod{2^d}\), whence \(e\equiv\pm J\pmod{2^d}\) and \(e\mid L2^{d-1}-1\). If \(J=s\), the modulus divides one of the bounded nonzero integers \(e-s,e+s\). If \(J=1\) and \(d\ge2\), put \(T=2^d\) and write \(e=bT+\sigma\) with \(b\ge1\), \(\sigma\in\{-1,1\}\). From \(L T/2-1=m e\) we obtain \((L-2mb)T=2(m\sigma+1)\). Here \(m\le L\) and the coefficient on the left is odd, so \(T\) is bounded. The case \(d=1\) already has bounded \(T\). In every case \(q\) is bounded, at which point the source \(p^e\) has fixed successor support and cannot grow. Thus an edge between rows of these forms can only occur with \(d>c\) in a growing family.

## Three repeated rows

Every growing row needs a repeated recipient besides \(s\), by fixed primitive support. Call a row high when its cost is greater than one. There is at least one high row in an unbounded family. High rows have odd exponent and base \(3\bmod4\), and may not participate in reciprocal supply. An even exponent cannot supply a high base or \(s\), because its recipients are \(1\bmod4\). A low odd row with just one repeated recipient has \(q+1=2H\) by the preceding argument, so its base must be the fixed value \(2s-1\). [Reciprocity obstruction](erdos1052-k3-all-repeated-exclusion.md)

If all three rows are high, the repeated-recipient graph is a three-cycle. Each source and target has the form just analysed, so every edge would strictly increase cost around the cycle. If there are two high rows, the low row cannot have even exponent. If it supplies both highs, they must supply each other. If it supplies just one high, it has the fixed base \(2s-1\). The high row receiving from it must supply the other high, which can only return to the fixed base. The last row has fixed successor support and cannot grow.

If there is just one high row \(p^e\) and both low exponents are odd, each low row whose base differs from \(2s-1\) must supply \(p\). Hence \(p^e\) can at most supply the fixed exceptional base, which is impossible for a growing row. If both low exponents are even, the lows have equations \(q^f+1=2r^h\), \(r^g+1=2q^k\), where \(h\le g\) and \(k\le f\). Strict inequality on both would make each row value smaller than the other. If \(h=g\), substitution gives \(q^f=4q^k-3\), hence \(q^k\mid3\) and \(r^g=5\), impossible. The other equality is symmetric.

In the remaining case let \(q^f\) be low odd and \(r^g\) low even. The even row can only supply \(q\), so \(q\) cannot have a fixed base. Thus the odd low row supplies both other repeated bases. Reciprocity forces the high row to supply only \(r\) among the repeated bases. We have

\[
p+1=H_p2^c,\qquad q^f+1=2K_q p^u r^v,\qquad r^g+1=2q^k,
\qquad H_p\in\{1,s\}.
\]

If \(k=f\), Størmer applied to \((r^{g/2})^2+1=2q^f\) gives a contradiction since \(f\) is odd and at least three. Thus \(q\mid D\). If \(r\mid q+1\), the last successor equation gives \(r\mid2(-1)^k-1\), hence \(r=3\) and \(k\) odd. If also \(9\mid q+1\), the two sides of \(3^g+1=2q^k\) are respectively \(1\) and \(-2\) modulo 9, impossible. Thus \(q+1=2H_q M p^j\) with \(H_q\in\{1,s\}\) and \(M\in\{1,3\}\). Since \(q\) grows, \(j\ge1\). Equation (1) gives \(D/2^c\to4s\), and \(q\le D=O_s(p)\) forces \(j=1\) for large \(p\). Consequently

\[
\frac{D}{q}\longrightarrow\frac{2s}{H_p H_q M}.
\]

The numerator is even and the denominator is odd, so the limit cannot be an odd integer. But \(D/q\) is an odd integer. This completes the three-repeated case. [Størmer's equation](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D1E5C0B43924214121712B2027CA3740/S0004972714000719a.pdf#page=4)

## Two repeated rows

Write \(p^e,q^f\) for the repeated rows and \(r\) for the remaining simple row. The row \(r\) must be supplied by a repeated row, which we label \(p^e\). Write

\[
p^e+1=A r q^u,\qquad q^f+1=Bp^v,\qquad r+1=Cp^h q^k,
\qquad A=2^c K_p,\quad B=2^d K_q,\quad C=2^\ell K_r,
\quad K_pK_qK_r=s.
\tag{2}
\]

We have \(v>0\), since \(q^f\) cannot grow with successor supported only on the fixed prime \(s\) and 2. If \(h,u>0\), reciprocity gives \(c=d=\ell=1\). If \(h>0,u=0\), it gives \(c=\ell=1\), and reduction of \(p^e+1=Ar\) modulo \(p\) gives \(p\mid A+1\) with \(A\in\{2,2s\}\). The row \(q^f\) then has fixed support and cannot grow. Thus \(h=0\) and

\[
D=p^{e-v}q^{f-u-k}=\frac{ABC}{F}.
\tag{3}
\]

### Mutual supply

If \(u>0\), then \(c=d=1\), so \(\ell\) tends to infinity and \(e\) is odd because \(p^e\) supplies a high row. If \(f\) is odd, the one-recipient form gives \(q+1=2H_q\), necessarily with \(H_q=K_q=s\). Thus \(q\) is fixed. Modulo \(q\) the two repeated equations give \(p^e\equiv-1\) and \(p^v\equiv1\), forcing \(v\) even. In the equation \((\sqrt{2s}p^{v/2}-1)(\sqrt{2s}p^{v/2}+1)=q^f\) the integral factors differ by 2. A two-term S-unit equation bounds \(q^f\), contradicting growth of that row.

If \(f\) is even then \(B=2\). The Størmer and Ljunggren equations give \(v\le2\) except for the fixed case \(q^{f/2}=239,p=13,v=4\). Thus \(p\mid D\) since \(e\ge3\). If \(r\mid p+1\), then \(q\nmid p+1\) for sufficiently large rows, as otherwise all top primitive primes would be fixed at \(s\). Thus \(p+1=2H_p r\) for \(H_p\in\{1,s\}\). Equations (2) and (3) give

\[
\frac{D}{p}=\frac{2s}{H_pK_r q^k}\frac{(1+1/p)(1+1/r)}F.
\]

If \(q^k\) tends to infinity on a subsequence the ratio tends to zero, impossible for a positive integer. If \(q^k\) is fixed on a subsequence, the limit has even numerator and odd denominator, impossible for odd integers. If \(r\nmid p+1\) and \(q\nmid p+1\), then \(p+1=2H_p\) is bounded and so is \(q^f+1=2p^v\). Finally if \(r\nmid p+1\) and \(q\mid p+1\), reduction modulo \(q\) gives \(1\equiv2(-1)^v\). This forces \(q=3\) and \(v=1\). Then \(p+1=(3^f+3)/2\) has valuation one at 3 and equals \(2H_p3\), again bounding \(q^f\). [Størmer's equation](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D1E5C0B43924214121712B2027CA3740/S0004972714000719a.pdf#page=4) · [Ljunggren's quartic](https://www.math.uoc.gr/~tzanakis/Papers/LjunggrenEq.pdf#page=1)

### One-way supply

Now take \(u=0\). If \(k=0\), \(p^e+1=A r\) and \(r+1=C\) are the [no-return repeated-plus-simple equations](erdos1052-residual-width-transfer.md#one-repeated-row-and-one-simple-row), which bound the pair at fixed \(K_p,K_r\). Thus \(k>0\). If \(e\) is even, then \(A=2\), \(r\equiv1\pmod4\) and \(C=2K_r\). It follows that \(d\) must grow, \(f\) is odd, and \(q\to\infty\). Write \(q+1=B/J_q\) as in the one-recipient lemma. Equation (3) gives \(D/q\to 4K_r J_q\), an even integer. Thus \(q\) cannot divide \(D\) on an unbounded subsequence and \(k=f\). Substituting \(q^f=Bp^v-1\) into \(p^e+3=4K_r q^f\) gives \(p^v\mid4K_r+3\). This is incompatible with \(q^f+1=Bp^v\) and \(B\le s(q+1)\).

If \(e\) is odd and \(f\) even, then \(p\equiv1\pmod4\) as a recipient of an even power. This gives \(c=1\). The one-recipient lemma gives \(p+1=2H_p\), so \(p\) is bounded and \(q^f\) has fixed support. We are left with odd \(e,f\).

Write \(p+1=A/J_p\) and \(q+1=B/J_q\) as in the one-recipient lemma. The edge from \(q^f\) to \(p\) gives \(c>d\), so \(p\gg_s q\). Substitution into (2) gives \(p^e+A+1=ACq^k\) and \(q^f+1=Bp^v\). The [two logarithmic comparisons](erdos1052-four-row-fixed-successor.md#two-general-bounds) apply with fixed support \(\{2,s\}\). They imply \(q\to\infty\) and the displayed polylogarithmic bounds for \(e,f\). From the alternating quotient \(J_p r\equiv e\pmod{2^c}\) and \(0<e+J_p<2^c\) for large \(q\), we obtain \(\ell=v_2(e+J_p)\). Hence \(C\le s(e+s)=o(q)\).

Put \(\delta=e-v\) and \(\epsilon=f-k\). From (3), \(D/(Cpq)\to J_pJ_q\). If both deficits are positive, \(D/(pq)\) is either 1 or at least \(\min(p,q)\), incompatible with this limit and \(2\le C=o(q)\). If \(\epsilon=0\), then \(p^{\delta-1}/(Cq)\to J_pJ_q\). Since \(p\gg_s q\) this forces \(\delta=2\). But

\[
\frac{p}{Cq J_pJ_q}\sim\frac{K_p}{K_q K_r J_p^2}\,2^{c-d-\ell},
\]

whose fixed odd multiplier is \(s\) or \(1/s\), incompatible with a limit of 1.

If \(\delta=0\), then \(D=q^\epsilon\), and the fixed-base form

\[
(d\epsilon-c-d-\ell)\log2+(v_s(K_q/J_q)\epsilon-1)\log s
=\log\frac{(q+1)^\epsilon}{ABC}
=\epsilon\log(1+1/q)-\log F
\]

is \(O((\epsilon+1)/q)\), since \(r+1=Cq^k\ge 2q\) and \(p\gg_s q\). The coefficients are \(O_s(\epsilon+1)\) and \(\epsilon\le f\) is polylogarithmic in \(q\). Matveev's lower bound for a nonzero form in the fixed bases 2 and \(s\) is larger than this upper bound for large \(q\). Vanishing would force \(K_q/J_q=s\), \(\epsilon=1\) and \(c+\ell=0\), impossible. Thus no unbounded transfer remains. [Matveev](https://www.mathnet.ru/eng/im314)
