# Even exponents at the fixed base of a four-row limit

In an unbounded sequence of binary transfers with four residual rows, take the subsequence given by the [single fixed base theorem](erdos1052-width4-single-limit-base.md). Write \(a^m\) for the repeated row whose odd prime base \(a\) stays fixed. All four row values grow, and all other bases tend to infinity. The following exclusions hold.

- With exactly two or exactly three repeated rows, \(m\) must eventually be odd. In both cases the sole fixed base is then a Mersenne prime by the single fixed base theorem.

The arguments are in prose and use Matveev's linear forms bound and the Diophantine results cited below.

## Valuation and primitive-divisor constraints

The odd part of each successor stays within the residual bases. A simple row has exactly one supplier among the other residual rows. A repeated row of base \(s\) and exponent \(h\) receives precisely \(h\) copies of \(s\) from the transfer \(D\) and the other residual successors together. Its individual incoming valuations, and their sum from any subset of suppliers, are at most \(h\). The sum of the four dyadic costs \(v_2(y+1)\), over the row values \(y\), is the bit length of \(D\). In particular if the four costs are one then \(D<16\). A row of cost greater than one is called high. Mutual supply between two rows forces both costs to be one. [Residual valuation balance](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite) · [Reciprocity](erdos1052-k3-all-repeated-exclusion.md)

For even \(m\), write \(m=Nn\), \(N=2^t\) and \(n\) odd. The fixed-base theorem gives \(t\to\infty\), \(n=1\) or an odd prime, and at most two recipients for \(a^m+1\). These recipients have bases \(1\bmod 2N\). This follows because an odd prime divisor of \(a^m+1\) sees \(a\) at an order with dyadic part \(2N\). In particular both the fixed row and each of its recipients have cost one.

When \(n=\ell\) is an odd prime, set \(x=a^N\). The two primitive orders \(2N,2N\ell\) in \(a^m+1\) require different primes, say \(P,Q\), respectively. The upper prime \(Q\) cannot divide \(x+1\), so the lower layer has just one odd prime. Yamada's Lemma 2.4 gives
\[
x+1=2P,\qquad
\frac{x^\ell+1}{x+1}=P^\eta Q^\beta,\qquad
\eta=\begin{cases}1&P=\ell,\\0&P\ne\ell.\end{cases}
\tag{1}
\]
The assertion on \(\eta\) is odd LTE. If \(\eta=1\), the order \(2N\ell\) gives \(Q\equiv1\bmod P\), so the row at \(Q\) cannot supply \(P\). If the fixed row has only one recipient, then \(m=N\), and the same lemma gives \(a^N+1=2P\). [Bang–Zsigmondy](https://zenodo.org/records/2131326) · [Yamada, Lemma 2.4](https://publikacio.uni-eszterhazy.hu/3296/1/AMI_47_from211to218.pdf#page=5)

A growing repeated row with just one moving recipient eventually has that recipient as a primitive prime at the top order. Otherwise its top primitive primes would all lie in the fixed set, contradicting [fixed-primitive-support finiteness](erdos1052-four-row-fixed-successor.md#two-general-bounds). We use Matveev in two forms. For fixed bases and coefficients of size \(O(B)\), a nonzero logarithmic form has absolute value at least \(\exp(-O(1+\log B))\). Each variable prime base adds a factor of its logarithm to the exponent in this lower bound. [Matveev](https://www.mathnet.ru/eng/im314)

## Two repeated rows

Write the rows as \(a^m,p^e,q,r\), where \(q,r\) are simple. In this section all four values grow and \(m\) is even.

### The fixed row supplies a simple prime

It can supply only one simple prime, say \(q\). If it supplied both, the moving repeated row would have only fixed successor support. The row \(p^e\) must supply \(r\), since \(q\) already has its supplier. If \(r\) returned to \(p\), mutual supply would make all four costs one, so \(r+1\) is supported on \(\{2,a\}\). Also \(e\) must be odd, since even \(e\) would make \(p^e\) and its recipient \(r\) both cost one.

The prime \(r\) is primitive at order \(2e\). Hence \(p+1=2^c a^j\). Any proper divisor \(d>1\) of odd \(e\) has a primitive prime at order \(2d\), which must be \(a\), so all such \(d\) are bounded in terms of \(a\). This bounds composite \(e\). For prime \(e>a\), the prime \(a\) can divide \(p^e+1\) only if it divides \(p+1\), and its valuation then agrees by LTE. Thus
\[
p^e+1=(p+1)r,\qquad p^e+p+2=(p+1)(r+1).
\]
The logarithm of \((p+1)(r+1)/p^e\) is positive and \(O(p^{1-e})\), with bases \(2,a,p\) and coefficients \(O(e\log p)\). Matveev and absorption of \(\log e\) give \(e=O_a(1+\log\log p)\). The same estimate holds in the bounded cases.

If \(m=N\ell\) and the lower prime \(P\) in (1) is the repeated recipient \(p\), then \(p+1=(a^N+3)/2\) has cost one and \(a\)-valuation at most one. This contradicts \(p+1=2^c a^j\) and \(p\to\infty\). The remaining arrangements have
\[
a^N+1=2qp^u,\qquad q+1=2a^w p^v,\qquad u+v\le e.
\]
Here \(u=0\) when the lower layer has just the simple recipient \(q\), and \(u\ge1\) is possible when \(m=N\) has both recipients. The second equation uses the cost of \(q\) and the unique supplier of \(r\). Substitution gives
\[
a^N+2p^u+1=4a^w p^{u+v}. \tag{2}
\]
For \(v>0\), \(q\ge2p-1\), so the positive fixed-base form
\[
\log\frac{4a^w(p+1)^{u+v}}{a^N}
=(u+v)\log(1+1/p)+\log(1+(2p^u+1)/a^N)
\]
is \(O((u+v)/p)\). The coefficients are \(O_a(N)\) by (2). Therefore \(\log p=O_a(1+\log N)\) by Matveev. The exponent bound gives \(e=O_a(1+\log(1+\log N))\). Using \(u+v\le e\) in (2) now gives \(w=N-O_a(e\log p+1)\) and \(\log(2p^u+1)=O(e\log p+1)\). But \(a^{\min(N,w)}\) divides \(2p^u+1\), a contradiction for large \(N\).

If \(v=0\), then \(w\to\infty\) because \(q\to\infty\). If \(u=0\), (2) makes \(a^{\min(N,w)}\) divide 3. If \(u>0\), the fixed even row supplies \(p\) and \(p+1=2a^j\), with \(j\to\infty\). Now \(2p^u+1\equiv 2(-1)^u+1\bmod a^j\). The latter integer is either 3 or \(-1\), incompatible with divisibility by \(a^{\min(N,w,j)}\).

### The fixed row supplies only the moving repeated base

Here \(m=N\) and \(2p=a^m+1\). The simple rows are both in the forest of \(p^e\), so they form either a fork supplied by \(p^e\) or a chain \(p^e\to r\to s\), where \(s\) denotes the second simple prime.

In the fork, even \(e\) would make both simple primes low and leave all four costs one. For odd \(e\), \(p+1=(a^m+3)/2\) has dyadic cost one and \(a\)-valuation at most one. Thus at least one of the simple primes divides \(p+1\). They cannot both divide it, since \(p^e+1\) must have a moving primitive prime at order \(2e\). Calling the baseline prime \(r\), we have \(p+1=2a^j r\) with \(j\le1\). The row \(r\) cannot supply \(p\) since \(r<p\) and \(r+1\le p-1\). It cannot supply the other simple prime, already supplied by \(p^e\). Write \(r+1=2^c a^d\), so
\[
a^m+3+4a^j=2^{c+2}a^{j+d}.
\]
The positive fixed-base logarithmic comparison of the right side with \(a^m\) is \(O_a(a^{-m})\) and its coefficients are \(O_a(m)\). This contradicts Matveev.

In the chain, odd \(e\) would make \(p+1\) supported on \(\{2,a\}\), because \(r\) is primitive at order \(2e\). Its cost one and \(a\)-valuation at most one then bound \(p\). For even \(e\) the equations are
\[
p^e+1=Ar,\qquad r+1=2a^c p^u s,\qquad s+1=2^h a^d p^v,\qquad A=2a^b.
\]
Here \(r^1\) has cost one, because it receives from \(p^e\). If \(e=2^i k\) with odd \(k>1\), the odd factors of \(p^{2^i}+1\) can only be \(a\), since \(r\) is primitive at order \(2e\). Fixed-primitive-support finiteness bounds \(p\). Hence \(e\) is a power of two. If \(b>0\), then \(\operatorname{ord}_a(p)=2e\) bounds \(e\). Also \(a^b\mid2^e+1\) by \(b\le m\) and \(2p=a^m+1\). It follows that \(A\) is bounded in terms of \(a\), so fix it on a subsequence.

The first two equations imply \(p^u\mid A+1\) since \(u\le e\). Thus \(u=0\) for large \(p\). Substitution into the third equation gives
\[
p^e+K=2^{h+1}A a^{c+d}p^v,\qquad K=2A a^c+A+1.
\tag{3}
\]
If \(v>0\), then \(p^v\mid K\), and \(K=O_a(p)\) since \(c\le m\) and \(2p=a^m+1\). The condition \(K\ge p\) implies \(c=m-j\) with \(j\ge0\) bounded. Multiplying \(K\) by \(a^j\) gives \(p\mid (A+1)a^j-2A\). This is a bounded nonzero integer, since \(A>1\) is even and \(A+1\) cannot divide \(2A\). Thus \(v=0\).

With \(v=0\), comparison of the right side of (3) with \(p^e\) gives a positive form \(O_a(p^{1-e})\) on the bases \(2,a,p\), with coefficients \(O_a(e\log p)\). It follows that \(e=O_a(1+\log m)\). Now use only fixed bases, comparing \(2^{h+1+e}A a^{c+d}\) to \(a^{me}\). The positive form is
\[
e\log(1+a^{-m})+\log(1+K/p^e)=O_a(ea^{-m}),
\]
with coefficients \(O_a(em)\). Matveev contradicts \(m\to\infty\). This exhausts the two-repeated case.

## Three repeated rows

Suppose \(m\) is even. If the sole recipient of the fixed row were the simple prime, both moving repeated rows would need to supply one another to avoid fixed successor support. Their costs would both be one, and so would the costs of the fixed row and simple prime. If instead the fixed row supplies the simple prime and one moving repeated base \(p\), write \(z\) for the other moving repeated base. The row \(z^g\) must be high, since the other three costs are one. The row \(z^g\) must supply \(p\), since the simple prime already has its supplier. Reciprocity forbids \(p^e\) from supplying \(z\). But that leaves \(p^e\) with only fixed successor support. This excludes every case in which the simple prime receives from the fixed row.

Suppose now \(m=N\ell\) with \(\ell\) an odd prime. Both recipients \(P,Q\) from (1) must be repeated. Let \(r\) be the simple prime. It must be high and have a unique supplier among \(P^e,Q^f\). The other moving repeat must supply the donor, since \(r\) already has its supplier.

### The two primitive layers do not share a prime

Here \(\eta=0\) in (1). The exponent \(\beta\) is odd by the square case of Nagell–Ljunggren at negative argument \(-x\). The only square exceptions in the integer-argument theorem have positive argument. Since \(Q^\beta\equiv1\bmod a\), the order of \(Q\) mod \(a\) is odd and no row based at \(Q\) can supply \(a\). [Bennett and Levin, Proposition 1](https://secure.math.ubc.ca/~bennett/BeLe-Mona-2015.pdf#page=2)

If \(P^e\) supplies \(r\), then \(Q^f+1=2P^v\) with \(P\) primitive at order \(2f\). For odd \(f\), \(Q+1\) would be a power of two with dyadic cost one, impossible. Thus \(f\) is even. The Størmer–Ljunggren bound for \(Y^2+1=2P^v\), with \(Y=Q^{f/2}\), gives \(v\le2\) apart from the isolated value \(Y=239\), which cannot occur along the growing sequence. But
\[
x^2-x+1\le \frac{x^\ell+1}{x+1}=Q^\beta\le Q^f<2P^2=(x+1)^2/2,
\]
which fails for large \(x\). [Størmer and Ljunggren in the proof of Yamada's Lemma 2.4](https://publikacio.uni-eszterhazy.hu/3296/1/AMI_47_from211to218.pdf#page=5)

If \(Q^f\) supplies \(r\), then \(f\) is odd and \(Q^f+1=2P^u r\). The ratio \((Q+1)/2\) is \(1\bmod4\) because \(Q\equiv1\bmod8\). The prime \(P\) is \(1\bmod4\), while \(r\equiv3\bmod4\) can appear at most once. Thus \(Q+1=2P^j\) with \(j>0\). The non-donor row has \(P^e+1=2a^w Q^v\). Reducing this equation mod \(P\) gives \(2a^w(-1)^v\equiv1\bmod P\). Since \(\operatorname{ord}_P(a)=2N\), raising to \(2N\) gives \(2^{2N}\equiv1\bmod P\). It follows that \(P\le2^N+1\), contradicting \(P=(a^N+1)/2\) for large \(N\).

### The lower prime is the odd divisor of the exponent

Here \(P=\ell\) and \(\eta=1\). The row \(Q^f\) cannot supply \(P\), so it must supply \(r\). Thus \(f\) is odd, \(Q^f+1=2a^b r\), and \(r+1=2^c a^d P^k\) by reciprocity with the high row. The same primitive-order argument as in the two-repeated case gives \(Q+1=2a^j\), bounds composite \(f\) in terms of \(a\), and gives \(Q^f+1=(Q+1)r\) for prime \(f>a\). Then
\[
Q^f+Q+2=(Q+1)(r+1).
\]
The positive logarithmic form comparing the right side with \(Q^f\) is \(O(Q^{1-f})\), with bases \(2,a,P,Q\) and coefficients \(O(f\log Q)\). Matveev gives \(f\ll_a \log P\,(1+\log f+\log\log Q)\) in the unbounded case. In (1), \(P=(x+1)/2\), so \(\log P=O_a(N)\), and \(\log\log Q=O_a(N)\) follows from \(Q^\beta=2(x^P+1)/(x+1)^2\). Thus \(f=O_a(N^2)\), also in the bounded cases.

Now \(\beta\le f\) by valuation capacity. The same exact formula for \(Q^\beta\) gives \(\log Q\gg_a P/N\). Use \(Q+1=2a^j\) in
\[
(\beta-1)\log 2+(j\beta-N(P-2))\log a
=\beta\log(1+1/Q)+\log(1+x^{-P})-2\log(1+x^{-1}).
\]
The right side is asymptotic to \(-2/x\), since \(\beta=O_a(N^2)\) and \(\log Q\gg_a P/N\). Both coefficients on the left are \(O_a(N^2)\), using the small absolute value of the form to bound the second coefficient. Matveev again gives a contradiction as \(x=a^N\) grows.

It remains to consider \(m=N\), where the simple row receives from a moving repeated row.

### A sole recipient must also supply the simple row

Assume the fixed row has only one recipient, a repeated base \(p=(a^m+1)/2\), and suppose the other repeated row \(q^f\) supplies the simple prime \(r\). Then \(p^e+1\) can have only \(q\) and \(a\) as odd factors, with \(q\) primitive at order \(2e\). If \(e\) is odd, \(p+1=(a^m+3)/2\) is supported on \(\{2,a\}\), which is impossible for large \(m\) because its dyadic cost is one and its \(a\)-valuation is at most one. For even \(e\), any smaller layer \(p^{2^{v_2(e)}}+1\) would have fixed primitive support. Hence \(e\) is a power of two and
\[
p^e+1=Aq^v,\qquad A=2a^b .
\]
When \(b>0\), \(2e=\operatorname{ord}_a(p)\) bounds \(e\), and \(a^b\mid2^e+1\) bounds \(A\). When \(b=0\) and \(e\ge4\), Yamada's Lemma 2.4 already gives \(v=1\). For the remaining finitely many choices of \(e,A\), use \(Y=a^{m/2}\) and write
\[
q^v=F(Y),\qquad F(Y)=\frac{((Y^2+1)/2)^e+1}{A}.
\]
The only possible common roots of \(F\) and \(F'\) are \(0,i,-i\), none of which is a root of \(F\). Thus \(F\) has at least four simple zeros. Corollary 2 of Schinzel and Tijdeman leaves only finitely many \(Y\) with \(v>1\), so \(v=1\) eventually here as well. [Schinzel and Tijdeman, Corollary 2](https://matwbn.icm.edu.pl/ksiazki/aa/aa31/aa3129.pdf#page=1)

Now \(q=(p^e+1)/A\) and \(A\) is bounded. The prime \(p\) cannot divide \(q+1\), since that would give \(p\mid A+1\). The prime \(q\) is \(1\bmod4\) because it receives from an even power. If \(r\) did not divide \(q+1\), then \(q+1=2a^j\le2a^m=O(p)\), contradicting \(q\asymp_a p^e\). Consequently \(q+1=2a^j r\). The three repeated rows are all of cost one, so \(r\) is high and \(f\) is odd, hence \(f\ge3\). Write \(q^f+1=2a^d p^u r\). Cancelling \(r\) gives
\[
q^{f-1}\le\frac{q^f+1}{q+1}\,(1+1/q)
\le 2a^m p^{e-1}=O(p^e).
\]
Here \(d-j\le m\) and \(u\le e-1\), since \(p\) already receives a copy from \(a^m\). This contradicts \(q\asymp_a p^e\) and \(f-1\ge2\). Thus if \(m\) is even and the fixed row has a sole recipient at width four with three repeated rows, that recipient has to supply the simple prime directly.

### The fixed row has one recipient, which supplies the simple row

Put \(m=N\), \(p=(a^m+1)/2\), and suppose \(p^e\) supplies the simple prime \(r\). The other repeat \(q^f\) must supply \(p\). We have \(v_a(p+1)\le1\), and \(p+1=(a^m+3)/2\) has cost one.

**The row \(q^f\) is high.** Reciprocity forbids \(p^e\) from supplying \(q\), so \(r\) is the only moving recipient of \(p^e\) and is primitive at order \(2e\). For odd \(e\), the support of \(p+1\) would be contained in \(\{2,a\}\), bounding \(p\). Thus \(e\) is even and \(r\) has cost one. The argument for the sole recipient that does not supply \(r\) applies to the exponent of \(p\): \(e\) is a power of two and \(p^e+1=Ar\) with \(A=2a^b=O_a(1)\). Fix \(A\) on a subsequence.

The row \(r\) cannot return to \(p\) for large \(p\), since \(p\mid r+1\) would give \(p\mid A+1\). Write
\[
r+1=2a^c q^v,\qquad q^f+1=2^h a^d p^u.
\]
The cost of \(q^f\) is \(h=v_2(q+1)\), and \(D<2^{h+3}\le8(q+1)\). For large \(q\), \(v_q(D)\le1\). The fixed row and the row at \(p\) do not supply \(q\), so \(v\in\{f-1,f\}\). We also have \(1\le u\le e-1\) since the fixed row supplies \(p\). Since \(q^f\) is high, \(f\) is odd. The only moving recipient \(p\) is primitive at order \(2f\), so \(q+1=2^h a^j\) for some \(j\le d\). The equations give
\[
p^e+A+1=2Aa^c q^v,\qquad q^f+1=(q+1)a^{d-j}p^u .
\]

If \(v=f\), reducing the first equation mod \(p^u\) gives \(p^u\mid A+1+2Aa^c\). Here \(c\le m\), so the divisible integer is \(O_a(p)\). Its size must be at least \(p\), so \(m-c\) is bounded. Multiplying by \(a^{m-c}\) gives \(p\mid(A+1)a^{m-c}-2A\), a bounded nonzero integer. This is impossible.

If \(v=f-1\), then \(q^{f-1}/(a^{d-j}p^u)=(1+1/q)/(1+q^{-f})\to1\). Consequently
\[
\frac{p^{e-u}}{2Aa^{c+d-j}}\longrightarrow 1.
\]
Since \(c+d-j\le m\) and \(a^m=2p-1\), the integer \(e-u\) must be one and \(m-(c+d-j)\) must be bounded. Passing to a constant value \(k\) of this last difference gives \(a^k=4A\), impossible by parity.

**The row \(q^f\) has cost one.** Now \(r\) is high and \(e\) odd. At least one of \(q,r\) divides \(p+1\) because its \(a\)-valuation is at most one. They cannot both divide \(p+1\), since \(p^e+1\) needs a moving primitive prime at order \(2e\). If \(r\mid p+1\), then \(p+1=2a^j r\) with \(j\le1\), and \(4a^j(r+1)=a^m+3+4a^j\). As \(m=2^t\) grows, \(a^m\equiv1\bmod 2^{t+2}\). Thus \(v_2(r+1)=v_2(1+a^j)\) eventually and is bounded, making \(D\) bounded.

Otherwise \(p+1=2a^j q^w\) with \(j\le1\). For \(Y=a^{m/4}\) the equation \(q^w=(Y^4+3)/(4a^j)\) has at most finitely many solutions with \(w>1\), by [Schinzel and Tijdeman, Corollary 2](https://matwbn.icm.edu.pl/ksiazki/aa/aa31/aa3129.pdf#page=1). Hence \(q=(p+1)/(2a^j)\asymp_a p\). Write \(q^f+1=2a^c p^u\), with \(p\) primitive at order \(2f\). If \(f\) is odd, \(q+1=2a^k\). The equation \(8a^{k+j}=a^m+3+4a^j\) bounds \(k\) by its \(a\)-valuation, contrary to \(q\to\infty\). If \(f\) is even, it must be a power of two, since any smaller layer would have fixed primitive support. With \(c>0\), \(\operatorname{ord}_a(q)=2f\) bounds \(f\). With \(c=0\), the Størmer–Ljunggren bound gives \(u\le2\) eventually, so \(q\asymp_a p\) also bounds \(f\). But \(p\mid q^f+1\) now implies \(p\mid (2a^j)^f+1\), impossible with bounded \(f,j\).

### The fixed row has two recipients at the same primitive order

Again \(m=N\). Both recipients are repeated and satisfy \(p,q\equiv1\bmod 2m\). Label \(p^e\) as the supplier of the high simple prime \(r\). Then \(e\) is odd, and \(q^f\) must supply \(p\). Write the equations
\[
a^m+1=2p^\alpha q^\beta,\quad
p^e+1=2a^b q^j r,\quad
q^f+1=2a^c p^k,\quad r+1=2^h a^d q^\ell ,
\tag{4}
\]
where \(\alpha,\beta,k\ge1\), \(k+\alpha\le e\), and \(\beta+j+\ell\le f\). The lack of \(p\) in \(r+1\) follows from reciprocity.

In fact \(r\) cannot divide \(p+1\). If it did, we would have \(p+1=2a^s q^u r\). Reduction after division by 2 modulo \(m\) gives \(r\equiv a^{-s}\bmod m\). Since \(r\equiv3\bmod4\), this forces \(a\equiv3\bmod4\) and \(s\) odd. But then \(v_2(r+1)=v_2(a^s+1)=v_2(a+1)\) for all sufficiently large \(m=2^t\), bounding the total cost. Therefore write \(p+1=Hq^u\), where \(H=2a^s\).

For an odd exponent \(f\), the primitive recipient \(p\) is absent from \(q+1\), so \(q+1=2a^z\). The congruence \(q\equiv1\bmod 2m\) gives \(a^z\equiv1\bmod m\). For fixed odd \(a\), any positive \(z\) satisfying this congruence is at least a constant multiple of \(m\) for large \(m\), by dyadic LTE. Thus \(\log q\gg_a m\). If \(u>0\) then \(p\ge q\). If \(u=0\), the equation \(p+1=2a^s\) and the same congruence give \(\log p\gg_a m\) as well. In either case,
\[
\frac{2H^\alpha(q+1)^{\alpha u+\beta}}{a^m}
=(1+a^{-m})(1+1/p)^\alpha (1+1/q)^{\alpha u+\beta}.
\]
The log is positive and exponentially small in \(m\), with coefficients polynomial in \(m\) on the fixed bases \(2,a\). The polynomial coefficient bound follows from (4) and \(p+1=Hq^u\), which bound \(\alpha,\beta,u,s,z\) individually by \(O_a(m)\). This contradicts Matveev.

Now \(f\) is even. A smaller cyclotomic layer of \(q^f+1\) would have fixed primitive support, so \(f\) is a power of two. If \(c>0\), the order \(2f\) at \(a\) bounds \(f\) and (4) gives \(k=O_a(m)\). If \(c=0\), Størmer–Ljunggren gives \(k\le2\) eventually and (4) gives \(f=O_a(m)\). Thus \(f,k=O_a(m)\) in both cases.

Set \(C=2a^c\), \(S=\alpha u+\beta\), and \(L=f-ku\). The bound \(q^f=Cp^k-1\ge p^k\) together with \(p+1=Hq^u\ge2q^u\) forces \(L>0\). There is an exact elimination of \(q\):
\[
\left(\frac{2H^\alpha}{a^m}\right)^{L}(CH^k)^{S}
=(1+a^{-m})^{L}(1+1/p)^{\alpha f+k\beta}
 (1-1/(Cp^k))^{-S}.
\tag{5}
\]
Indeed \(q^L=CH^k(1-1/(Cp^k))/(1+1/p)^k\) and
\((2H^\alpha/a^m)q^S=(1+a^{-m})(1+1/p)^\alpha\).
All three factors on the right of (5) are greater than one. Its log is \(O_a(m^2/p)\), since \(a^m>p\), \(k\ge1\), and the exponents on the right are \(O_a(m^2)\). The left side uses only the fixed bases \(2,a\), with coefficients polynomial in \(m\). Matveev gives \(\log p=O_a(\log m)\).

If \(u=0\), then \(p+1=2a^s\) with \(s>0\) and the order mod \(m\) gives \(\log p\gg_a m\), a contradiction. Otherwise \(q<p\), so \(\log q=O_a(\log m)\). Since \(q\ge2m+1\), (4) now bounds \(f\) when \(c=0\), using \(k\le2\). We already have bounded \(f\) when \(c>0\).

Finally put \(A=2a^b q^j\) in the donor equation. If \(b>0\), write \(d_0=\operatorname{ord}_a(p)/2\). It is bounded in terms of \(a\), and odd LTE gives \(a^b\le(p^{d_0}+1)e\). The same polynomial-in-\(p\) bound holds for \(b=0\). Since \(j\le f=O_a(1)\), it follows that \(A\le m^{O_a(1)} e\). Eliminating \(r\) from (4) gives
\[
p^e+A+1=2^{h+1}a^{b+d}q^{j+\ell}.
\]
Compare the right side to \(p^e\), using the bases \(2,a,p,q\), coefficients \(O(e\log p)\), and a positive form at most \((A+1)/p^e\). Matveev yields
\[
e\log p\ll_a \log m+\log e+
\log p\log q\, (1+\log e+\log\log p).
\]
Thus \(e=O_a(\log m(1+\log\log m))\). The first equation of (4), with \(\alpha\le e\), \(\beta\le f\), and \(p,q\) at most polynomial in \(m\), bounds \(m\log a\) by \(O_a((\log m)^2(1+\log\log m))\), a contradiction. This exhausts the three-repeated case.
