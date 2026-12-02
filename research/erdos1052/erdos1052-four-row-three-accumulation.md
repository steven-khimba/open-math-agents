# Width-four transfer accumulation with a fixed row 3

Use the [compressed-supplier decomposition](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite). Suppose there are four residual rows, one of which is the simple row 3, and let the binary transfer \(D\) tend to infinity. By the [fixed-width growth theorem](erdos1052-residual-width-transfer.md#an-unbounded-transfer-needs-three-growing-rows), the other three row values must tend to infinity on a subsequence. Their combined abundance tends to one, so the residual abundance tends to \(4/3\), and the transfer mantissa \(D/2^{\lfloor\log_2 D\rfloor}\) tends to \(3/2\).

All three possible counts of repeated rows lead to a contradiction. Thus \(3/2\) is excluded as an accumulation mantissa along transfers tending to infinity at width four. The next possible limit from one fixed row is \(5/3\), from the row 5. For every fixed cutoff \(T<5/3\), there are therefore only finitely many width-four transfers with mantissa at most \(T\).

## The graph on three repeated rows

Suppose all three growing rows are repeated. The row 3 has successor 4 and its sole incoming copy comes from one of the repeated rows. After factoring that one 3 out of the successors, every repeated row still supplies at least one of the other repeated bases. Otherwise a repeated power \(p^e\) would have \(p^e+1=K2^c\le K(p+1)\) with \(K\in\{1,3\}\), bounding both \(p\) and \(e\) since \(e\ge2\). In all cases below take a subsequence with the same graph, the same source of 3 and the same pattern of exponent parities. The exponents of factors on the arrows may vary.

Call a row high when its dyadic cost is at least two. Such a row has base \(3\bmod4\) and odd exponent. [Quadratic reciprocity](erdos1052-k3-all-repeated-exclusion.md) prevents a reciprocal pair containing a high row. An even exponent supplies only odd primes \(1\bmod4\), so cannot supply a high base or 3.

A low row with odd exponent and base \(q\ne5\) supplies both other repeated bases. Its successor has a primitive prime at order \(2f\), where \(f\ge3\) is the exponent, by [Bang–Zsigmondy](https://zenodo.org/records/2131326). This prime is different from 3 and from every divisor of \(q+1\). Also \(v_2(q+1)=1\), so the odd part \((q+1)/2\) can divide 3 only when \(q=5\). For \(q\ne5\) it supplies a second repeated base. A high row cannot have 5 as its sole repeated recipient, because a primitive prime at order at least six cannot be 5 or 3.

If no row is high, the total residual cost is five, so \(D\) is bounded. If two rows are high, the low row cannot have even exponent. If it has odd exponent and its base differs from 5, it supplies both high rows. Reciprocity would then force both high rows to supply each other. If the low base is 5, it must supply at least one high base. Label that base \(p\) and the other high base \(r\). As \(p\) cannot supply 5, it must supply \(r\). Now \(r\) cannot supply \(p\) and cannot have 5 as its sole repeated recipient. This also rules out two high rows.

## Three high rows

The absence of reciprocal arrows forces a directed three-cycle with precisely one repeated recipient per row. An edge \(p^e\to q\) has an equation

\[
p^e+1=K2^d q^h,\qquad d=v_2(p+1),\qquad K\in\{1,3\}.
\]

The primitive prime at order \(2e\) must be \(q\), so \(q\nmid p+1\). If \(K=3\) then \(p\equiv-1\pmod3\) since \(e\) is odd. Together with the exact available valuation at 3 this gives \(p+1=K2^d\) for either \(K\). The same description at \(q\) gives \(q+1=L2^c\), where \(L\in\{1,3\}\) and only one row has this factor three.

If \(c\le d\), the alternating quotient \((p^e+1)/(p+1)=q^h\) modulo \(2^c\) gives \(e\equiv(-1)^h\pmod{2^c}\). Also \(e\mid(q-1)/2=L2^{c-1}-1\). For \(L=1\) this is impossible, since \(e\ge2^c-1\). For \(L=3\), write \(t=2^c\ge4\). Only \(e=t-1,t+1\) can satisfy the congruence and \(3\le e\le3t/2-1\). The first does not divide \(3t/2-1\), which lies strictly between \(t-1\) and \(2(t-1)\). The second can divide it only by equality, giving \(t=4,e=5,q=11\).

There must be an edge with \(c\le d\) around the cycle. It therefore enters 11 and satisfies \((p^5+1)/(p+1)=11^h\). This bounds \(p\) by the [S-unit theorem](https://annals.math.princeton.edu/2002/155-3/p04). In a splitting field of \(X^4-X^3+X^2-X+1\), the linear factors evaluated at \(p\) are integral and have product supported on 11. The difference of any two such factors is a fixed nonzero constant. Dividing by that constant gives a two-term S-unit equation after adjoining the finitely many primes over its norm. Finiteness of its solutions bounds \(p\). The other two edges strictly increase dyadic cost, since neither enters 11. All costs are thus bounded by \(v_2(p+1)\), contradicting unbounded \(D\).

## One high row

Write the high row as \(p^e\). If both low exponents are odd, each low base other than 5 supplies \(p\). When neither is 5, the high row has no available repeated recipient. When one is 5, that base is the only remaining candidate recipient for the high row, which needs a primitive prime of order at least six.

If both low exponents are even, neither low row can supply \(p\) or 3, so their equations are \(q^f+1=2r^h\) and \(r^g+1=2q^k\), with \(h\le g\) and \(k\le f\). If both inequalities were strict the two row values would each be smaller than the other. If \(h=g\), substitution gives \(q^f=4q^k-3\), forcing \(q=3\). The case \(k=f\) is symmetric. This leaves one low odd exponent \(f\) and one low even exponent \(g\).

The low even row can only supply the low odd base \(q\). In particular \(q\ne5\) in an unbounded family. If it were 5, the primitive order would force \(g=2\) and the equation would be \(r^2+1=2\cdot5^k\). Factoring over \(\mathbb Q(i)\) and using the difference between \(r+i\) and \(r-i\) gives a two-term S-unit equation as above, bounding \(r\).

The low odd row now supplies both other bases, so the high row only supplies \(r\) among the repeated bases. Its primitive recipient is \(r\). As in the three-high case \(p+1=K_p2^d\). The equations are

\[
p^e+1=(p+1)r^h,\qquad q^f+1=2K_q p^\alpha r^\beta,\qquad r^g+1=2q^k,
\qquad K_pK_q=3.
\]

We have \(k<f\), since equality would give \(r^g=4K_qp^\alpha r^\beta-3\) and force \(r=3\). Thus \(q\mid D\). If \(r\mid q+1\), reducing \(r^g+1=2q^k\) modulo \(r\) gives \(r\mid2(-1)^k-1\), again impossible. Because \(f\) is odd, the factor \(K_q\) at 3 in \(q^f+1\) is already present in \(q+1\). Since \(q\ne5\), we obtain \(q+1=2K_qp^j\) with \(j\ge1\).

The total residual cost is \(d+4\), including the cost of 3. Since the residual abundance tends to \(4/3\), we have \(D/2^d\to12\). Thus \(p\to\infty\), and \(q\le D=O(p)\) forces \(j=1\) for large \(p\). Consequently

\[
\frac{D}{q}\longrightarrow\frac{12}{2K_pK_q}=2.
\]

This is impossible because \(D/q\) is an odd integer. The case of three repeated rows is exhausted.

## One repeated row

Small binary exponents have bounded \(D\) since \(D\le2^a+1\). For \(a\ge14\), the [sole repeated base bound](erdos1052-sole-core-terminal-exclusions.md) places the only repeated base in a fixed finite set. Its odd-origin group has at most three simple descendants. The [fixed-support S-unit theorem](erdos1052-self-transfer-polynomial.md#a-fixed-set-of-repeated-bases-and-bounded-simple-descendants) bounds its prime-power value, and \(D\) divides that value.

## Two repeated rows

Write \(p^e,q^f\) for the repeated rows and \(r\) for the other simple row. The row \(r\) receives its sole copy from a repeated row, since the successor of 3 is 4. Label its supplier \(p^e\). All three rows have distinct bases other than 3. Their equations are

\[
p^e+1=A r q^u,\qquad q^f+1=B p^v,\qquad r+1=C p^h q^k,
\qquad
A=2^c K_p,\quad B=2^d K_q,\quad C=2^\ell K_r,\quad K_pK_qK_r=3.
\tag{1}
\]

The middle successor cannot be supported on \(\{2,3\}\) in a growing family, by the same bound used for the graph on three repeated rows. Thus \(v>0\). If both \(h,u>0\), reciprocity forces all three costs to be one and \(D\) remains bounded. If \(h>0\) and \(u=0\), reciprocity gives \(c=\ell=1\). Reducing \(p^e+1=A r\) modulo \(p\) gives \(p\mid A+1\). Since \(p\ne3\), the only possibility is \(A=6,p=7\), but \(3\nmid7^e+1\). We may therefore take \(h=0\). With

\[
F=(1+1/p^e)(1+1/q^f)(1+1/r),
\]

the exact transfer identity becomes

\[
D=p^{e-v}q^{f-u-k}=\frac{ABC}{F},\qquad F\longrightarrow1.
\tag{2}
\]

### Mutual supply between the repeated rows

Suppose \(u>0\). Then \(c=d=1\) and \(\ell\to\infty\). The simple row \(r\) is high, so its repeated supplier has odd \(e\ge3\). If \(f\) is odd, the primitive recipient \(p\) at order \(2f\) does not divide \(q+1\), so \(q+1=2K_q\), giving \(q=5,K_q=3\). The relation \(p^e\equiv-1\pmod5\) and odd \(e\) give \(p\equiv-1\pmod5\). Reduction of \(5^f+1=6p^v\) modulo 5 then gives even \(v\). The two integral factors \(\sqrt6\,p^{v/2}-1\) and \(\sqrt6\,p^{v/2}+1\) have product \(5^f\) and fixed difference 2. A two-term S-unit equation over \(\mathbb Q(\sqrt6)\) therefore bounds \(5^f\).

If \(f\) is even then \(K_q=1\) and \(q^f+1=2p^v\). The [Størmer and Ljunggren equations](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D1E5C0B43924214121712B2027CA3740/S0004972714000719a.pdf#page=4) imply \(v\le2\) apart from the fixed exception \(q^{f/2}=239,p=13,v=4\). Indeed, an odd divisor of \(v\) greater than one is excluded by Størmer. For \(4\mid v\), [Ljunggren's quartic theorem](https://www.math.uoc.gr/~tzanakis/Papers/LjunggrenEq.pdf#page=1) gives \(p^{v/4}=13\). Thus in a growing family \(e>v\) and \(p\mid D\).

If \(r\mid p+1\), the primitive recipient at order \(2e\) must be \(q\), so \(q\nmid p+1\) and \(p+1=2K_p r\). From (1) and (2) we then have

\[
\frac{D}{p}=\frac{2}{Fq^k}\left(1+\frac1p\right)\left(1+\frac1r\right).
\]

When \(k>0\) this is eventually less than one. When \(k=0\) it tends to two. Both contradict \(D/p\) being a positive odd integer. If \(r\nmid p+1\), then \(q\mid p+1\), since otherwise \(p+1=2K_p\), giving \(p=5\) and bounding \(q^f\) by \(v\le2\). But \(q\mid p+1\) and \(q^f+1=2p^v\) would imply \(q\mid2(-1)^v-1\), which is impossible for \(q\ne3\). This exhausts the mutual case.

### One-way supply between the repeated rows

Now take \(u=0\), so \(p^e+1=A r\). If \(k=0\), then \(r+1=C\), and the [no-return repeated-plus-simple argument](erdos1052-residual-width-transfer.md#one-repeated-row-and-one-simple-row) already excludes an unbounded pair with these equations and fixed odd factors \(K_p,K_r\). Hence \(k>0\).

If \(e\) is even, \(A=2\) and \(r=(p^e+1)/2\equiv1\pmod4\) and \(1\pmod3\). Thus \(C=2\) and the factor 3 is supplied by the \(q^f\) row, giving \(q\equiv-1\pmod3\). Substitution into \(r+1=2q^k\) gives \(p^e+3=4q^k\), so \(k\) is even by reduction modulo 3. The difference of squares \((2q^{k/2})^2-(p^{e/2})^2=3\) forces \(p^{e/2}=1\). If \(e\) is odd and \(f\) is even, then \(B=2\) and the same Størmer–Ljunggren bound gives \(v\le2\) outside the fixed exception. Here \(p\equiv1\pmod4\) as a recipient of an even power, and the primitive prime \(r\) at order \(2e\) forces \(p+1=A\). Consequently \(A=2K_p\), \(p=5\), and \(q^f=2\cdot5^v-1\) stays bounded. Thus both \(e,f\) must be odd.

For odd \(e,f\), the primitive recipients give \(p+1=A\) and \(q+1=B\). Consider the arrow \(q^f\to p\). If \(c=1\) then \(p=5\), incompatible with the primitive order \(2f\) at \(p\). If \(2\le c\le d\), the alternating quotient \((q^f+1)/(q+1)=p^v\) gives \(f\equiv(-1)^v\pmod{2^c}\) and \(f\mid(p-1)/2\). The argument for a non-increasing edge between high repeated rows forces \(p=11,f=5\). Here \((q^5+1)/(q+1)=11^v\) bounds \(q\) by the same S-unit argument. So eventually \(c>d\), which gives \(p\gg q\), a constant-factor lower bound.

### The two logarithmic bounds in the odd cycle

The exact identity

\[
p^e+A+1=ACq^k
\tag{3}
\]

gives a positive linear form \(\log(ACq^k/p^e)\ll p^{1-e}\). Its variable bases are \(p,q\) and its fixed bases are 2 and possibly 3. The coefficients are \(O(e\log p)\). [Matveev's logarithm bound](https://www.mathnet.ru/eng/im314) therefore gives

\[
e\ll\log q\,(1+\log e+\log\log p).
\tag{4}
\]

The other form is \(\log((q+1)(p+1)^v/q^f)\), using \(q^f+1=(q+1)p^v\). It is positive and at most \(v/p+q^{-f}\ll v/p\). Expanding \(p+1,q+1\) in powers of two uses only the bases \(q,2,3\), with coefficients \(O(f\log q)\), since \(v\log p\le f\log q+O(1)\). Omit any logarithm with zero coefficient. Matveev now gives

\[
\log p\ll\log q\,(1+\log f+\log\log q)+\log v.
\tag{5}
\]

Let \(L=1+\log f+\log\log q\). The \(q\)-row equation and \(p\gg q\) give \(v=O(f)\), \(\log\log p\ll L\) and \(f\log q\le v\log p+\log(q+1)\). Thus (4) and (5) imply \(e\ll\log q\,(L+\log e)\) and \(f\ll eL\), since \(v\le e\). Set \(y=e/\log q\). For \(y\ge1\), the first inequality gives \(y\ll L+\log y\). Absorbing \(\log y\) gives \(e\ll\log q\,L\), which also holds for \(y<1\). Substituting into the second inequality gives \(f\ll\log q\,L^2\). It bounds \(f\) if \(q\) is bounded. Otherwise the same absorption for \(z=\sqrt{f/\log q}\), using \(z\ll1+\log\log q+\log z\) when \(z\ge1\), yields

\[
f=O\bigl(\log q(1+\log\log q)^2\bigr),\qquad
e=O\bigl(\log q(1+\log\log q)\bigr).
\tag{6}
\]

The growing row \(q^f\) now forces \(q\to\infty\). Modulo \(2^c\), the alternating quotient for \(r\) gives \(r+1\equiv e+1\), since \(p\equiv-1\pmod{2^c}\). Because \(e=o(p)\) and \(p+1=K_p2^c\), we have \(0<e+1<2^c\) for large \(q\). It follows that \(\ell=v_2(e+1)\), and \(C\le 3(e+1)=o(q)\).

### The transfer cannot have either allowed support

Put \(\delta=e-v\) and \(\epsilon=f-k\). Both are nonnegative and

\[
\frac{D}{Cpq}=\frac{(1+1/p)(1+1/q)}F\longrightarrow1.
\tag{7}
\]

If \(\delta,\epsilon>0\), then \(D/(pq)\) is either one or at least \(\min(p,q)\). Equation (7) gives neither possibility because \(2\le C=o(q)\) and \(p\gg q\). If \(\epsilon=0\), (7) forces \(\delta=2\). Indeed, \(\delta\le1\) gives \(D/(Cpq)\to0\), and \(\delta\ge3\) gives a ratio tending to infinity. But then \(p/(Cq)\to1\), whereas

\[
\frac{p}{Cq}\sim\frac{K_p}{K_rK_q}\,2^{c-d-\ell}.
\]

The constant \(K_p/(K_rK_q)\) is 3 or \(1/3\), so its integer dyadic multiples cannot tend to one.

Finally, if \(\delta=0\), then \(D=q^\epsilon\) and (2) gives the two-logarithm form

\[
(d\epsilon-c-d-\ell)\log2+(v_3(K_q)\epsilon-1)\log3
=\log\frac{(q+1)^\epsilon}{ABC}
=\epsilon\log(1+1/q)-\log F.
\]

Its absolute value is \(O((\epsilon+1)/q)\), since \(p\gg q\) and \(r+1=Cq^k\ge 2q\). The first coefficient is \(O(\epsilon+1)\) by the same identity, and (6) gives \(\epsilon=O(\log q(1+\log\log q)^2)\). Matveev's bound with the fixed bases 2 and 3 makes the absolute value of a nonzero form larger than this upper bound for sufficiently large \(q\). Vanishing would require \(K_q=3,\epsilon=1\) and \(c+\ell=0\), also impossible. This excludes the last cycle, completing the width-four result.
