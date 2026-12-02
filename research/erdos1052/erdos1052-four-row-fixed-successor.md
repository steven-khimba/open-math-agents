# Fixed rows with an odd factor in the successor

At width four, no unbounded sequence of binary transfers can retain a fixed residual prime power \(X\) whose successor has an odd prime factor. This includes every repeated fixed row and every simple fixed row other than a Mersenne prime. The [Mersenne case](erdos1052-four-row-fixed-mersenne.md) removes the remaining fixed rows. Together they show that if the transfer tends to infinity at width four, all four residual row values tend to infinity and the transfer mantissa tends to \(2\). In particular there are only finitely many four-row transfers below any fixed mantissa cutoff strictly less than \(2\).

The [fixed-width growth theorem](erdos1052-residual-width-transfer.md#an-unbounded-transfer-needs-three-growing-rows) allows at most one fixed residual row in an unbounded sequence. We take a subsequence on which the other three rows grow and each individual prime base is either fixed or tends to infinity. An odd prime factor of \(X+1\) is the base of another residual row. It must be repeated, since a simple row at that base would give a second fixed row.

## Two general bounds

**Fixed primitive support.** Fix a finite prime set \(S\). If every primitive prime at order \(2e\) in \(x^e+1\), with odd \(x>1\) and \(e\ge2\), belongs to \(S\), then \(x^e\) is bounded in terms of \(S\). Bang–Zsigmondy gives such a prime \(s\), so \(2e\mid s-1\) and \(e\) has only finitely many choices. The entire nonprimitive part of \(\Phi_{2e}(x)\) divides the largest prime divisor of \(2e\). Thus, for each fixed \(e\), the cyclotomic value is supported on \(S\) and the primes dividing \(2e\). In a splitting field choose two distinct roots of \(\Phi_{2e}\), which has degree at least two. The corresponding two linear factors at \(x\) are integral, have fixed prime support and differ by a nonzero constant. The two-term S-unit theorem bounds \(x\). In particular a growing repeated row with just one recipient outside a fixed set eventually has that recipient as a primitive prime at its top order. [Bang–Zsigmondy](https://zenodo.org/records/2131326) · [Cyclotomic nonprimitive part, Lemma 3.1(b)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/770F320F7419E0E8494A7D109AC2D9C9/S1446788715000269a.pdf/primitive_prime_divisors_and_the_mathbfnth_cyclotomic_polynomial.pdf#page=4) · [S-unit theorem](https://annals.math.princeton.edu/2002/155-3/p04)

**Two logarithmic comparisons.** Let \(A,B,C,p+1\) have prime factors in a fixed set \(S\), with \(A\) between fixed positive multiples of \(p\) and \(B\) between fixed positive multiples of \(q\). Assume \(p\gg q\ge3\), \(k\ge0\), and

\[
p^e+A+1=ACq^k,\qquad q^f+1=Bp^v,\qquad 1\le v\le e,\quad e,f\ge2.
\]

The positive form \(\log(ACq^k/p^e)\) is \(O(p^{1-e})\), uses bases in \(S\cup\{p,q\}\), and has coefficients \(O(e\log p)\). The positive form \(\log(B(p+1)^v/q^f)\) is \(O(v/p)\), uses bases in \(S\cup\{q\}\), and has coefficients \(O(f\log q)\). In each form group repeated bases and omit zero coefficients. Matveev gives

\[
e\ll\log q\,(1+\log e+\log\log p),\qquad
\log p\ll\log q\,(1+\log f+\log\log q)+\log v.
\]

The second successor equation gives \(v=O(f)\), \(\log\log p=O(1+\log f+\log\log q)\) and \(f\log q\le v\log p+\log B\). Put \(L=1+\log f+\log\log q\). Absorbing the logarithm of \(e/\log q\) in the first bound gives \(e\ll\log q\,L\). Thus \(f\ll eL\ll\log q\,L^2\). Applying the same absorption to \(\sqrt{f/\log q}\) gives

\[
e=O\bigl(\log q(1+\log\log q)\bigr),\qquad
f=O\bigl(\log q(1+\log\log q)^2\bigr).
\]

In particular \(f\) is bounded when \(q\) is fixed. Here \(p\gg q\) only means a constant-factor lower bound. [Matveev](https://www.mathnet.ru/eng/im314)

## When the fixed successor forces several repeated bases

If \(X+1\) has at least two distinct odd prime factors, at least two of the growing rows have fixed repeated bases. If all repeated bases are fixed, the [bounded-descendant S-unit argument](erdos1052-self-transfer-polynomial.md#a-fixed-set-of-repeated-bases-and-bounded-simple-descendants) bounds every repeated power, since every repeated origin at width four has at most three simple descendants. If the third growing row is repeated with a moving base, its successor has only fixed recipient bases, so the fixed-primitive-support bound applies to it. Either way a required growing row is bounded. We may therefore write the odd part of \(X+1\) as \(a^H\) for a fixed odd prime \(a\) and \(H\ge1\). The row \(a^m\) grows and its dyadic cost is bounded by \(v_2(a+1)\).

## Three growing repeated rows

Write \(a^m,p^e,q^f\) for the growing rows. If \(X\) is repeated, each of \(p^e,q^f\) must supply the other, since otherwise its odd support is confined to the fixed base of \(X\) and \(a\). Reciprocity makes both costs one. With the costs of \(X\) and \(a^m\) bounded, the transfer is bounded as well.

Now suppose \(X=s\) is simple. Call a row high when its dyadic cost is at least two. Some row among \(p^e,q^f\) must be high, since the total residual cost is the bit length of \(D\). If exactly one, say \(p^e\), is high, then \(q^f\) must supply \(p\) to avoid fixed successor support. By reciprocity \(p^e\) cannot supply \(q\), leaving its own successor with fixed support. If both are high and \(m\) even, \(a^m\) cannot supply them, since a recipient of an even power is \(1\bmod4\). If all three rows are high, their repeated-recipient graph is a directed three-cycle because each row needs a repeated recipient and reciprocal arrows are forbidden. Then the predecessor of \(a\) has fixed successor support. In the remaining case \(m\) is odd and \(a^m\) is low. The odd part of \(a+1\) is greater than one and cannot contain \(s\), since \(a\le(s+1)/2\). It supplies one of \(p,q\), and the top primitive prime of \(a^m+1\) supplies the other when \(m\) grows. Both high rows must then avoid returning to \(a\), making them reciprocal, which is impossible. These uses of reciprocity apply to all prime powers, including simple rows. [Reciprocity obstruction](erdos1052-k3-all-repeated-exclusion.md)

## Two growing repeated rows and a growing simple row

The growing rows are \(a^m,p^e,r\), with \(e,m\ge2\) and \(r\) simple. If the other two growing rows are both simple then all repeated bases are fixed and the bounded-descendant S-unit argument applies directly. In the present case \(p^e\) must supply \(r\). The fixed row cannot supply a growing prime and, if \(a^m\) supplied it, \(p^e\) would have fixed successor support. Define \(P\) as the base of \(X\) and \(E\) as its exponent, so \(X=P^E\) and \(E=1\) in the simple case. The equations are

\[
a^m+1=Bp^u,\qquad p^e+1=Ar a^v,\qquad r+1=Ca^k p^\ell,
\qquad
B=2^dP^b,\quad A=2^cP^j,\quad C=2^tP^h.
\]

The exponents \(b,j,h\) are at most \(E\). We have \(1\le u\le e\) and \(p\to\infty\), since bounded \(p\) would bound \(m\) by primitive order. The cost \(d\) is bounded because \(a\) is fixed.

If \(v=0\) and \(\ell>0\), reciprocity gives \(c=t=1\) and bounds the total cost. Thus \(\ell=0\) when \(v=0\). If \(e\) is even then \(c=1\) and the odd part \(P^j r\) is \(1\bmod4\). Any prime factor of that odd part is \(1\bmod4\), so \(t=1\) as well. If \(e\) is odd, the primitive recipient \(r\) does not divide \(p+1\), giving \(p+1=2^cP^{j_0}\) with \(j_0\le j\le E\). Thus \(A\asymp p\). Substitution gives \(p^e+A+1=ACa^k\), and the two logarithmic comparisons with \(q=a,f=m,v=u\) bound \(m\).

It remains to consider \(v>0\). Mutual supply makes \(c=d=1\), so \(t\) tends to infinity and \(e\) is odd since \(p^e\) supplies the high row \(r\). Again \(r\) is primitive at order \(2e\), since the remaining recipient bases \(P,a\) are fixed. Thus

\[
p+1=2P^{j_0}a^{k_0},\qquad j_0\le E,\quad k_0>0
\]

for large \(p\). In particular \(p\equiv-1\pmod a\), giving \(B(-1)^u\equiv1\pmod a\). If \(u\) is even, take a subsequence with the same \(B=2P^b\). The integral factors \(\sqrt B\,p^{u/2}-1\) and \(\sqrt B\,p^{u/2}+1\) have product \(a^m\) and difference 2, so the two-term S-unit theorem bounds \(m\). Consequently we may take odd \(u\), and

\[
2P^b\equiv-1\pmod a.
\tag{1}
\]

### A fixed simple row

For \(E=1\), \(P=s\equiv-1\pmod a\), so \(b\le1\) in (1) forces \(a=3,b=0\). The cost \(d=1\) at 3 requires even \(m\), and \(3^m+1=2p^u\) with odd \(u\) forces \(u=1\) by Størmer. Then \(p+1=(3^m+3)/2\) has valuation one at 3, so \(p+1=2P^{j_0}3\) and \(p\) is bounded. [Størmer's equation](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D1E5C0B43924214121712B2027CA3740/S0004972714000719a.pdf#page=4)

### A fixed repeated row

For \(E\ge2\), Bang–Zsigmondy applied to \(P^E+1\) gives \(\operatorname{ord}_a(P)=2E\) since \(a\) is its sole odd recipient. In particular \(a\ne3\). If \(m\) is odd, then \(v_2(a+1)=d=1\), and \(a+1=2P^i\) with \(1\le i\le b\), because \(p\) outgrows \(a+1\). Relation (1) gives \(P^{b-i}\equiv-1\pmod a\), impossible since \(0\le b-i<E\).

Now let \(m\) be even. In (1), \(b=0\) would force \(a=3\). Thus \(b>0\), and \(P\equiv1\pmod4\) because it divides an even-power successor. If \(E\) were odd, the odd part of \(P+1\) would have to contain \(a\), contradicting its order \(2E\). Hence \(E\) is even, \(P^E+1=2a^H\), and \(H\le2\) by Størmer and Ljunggren. The only possible exception with \(H>2\) is \(P^{E/2}=239,a=13,H=4\), incompatible with \(P\equiv1\pmod4\). [Størmer's equation](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D1E5C0B43924214121712B2027CA3740/S0004972714000719a.pdf#page=4) · [Ljunggren's quartic](https://www.math.uoc.gr/~tzanakis/Papers/LjunggrenEq.pdf#page=1)

If \(H=1\) and \(b<E\), then \(2P^b+1<a=(P^E+1)/2\) since \(P\ge5\). If \(b=E\), then \(2P^b+1\equiv-1\pmod a\). Neither satisfies (1).

For \(H=2\), put \(Y=P^{E/2}\), so \(Y^2+1=2a^2\). If \(b<E/2\), then \(2P^b+1<a\) by \(P\ge5\) and \(Y\ge5\). If \(b>E/2\), multiplying (1) by \(P^{E-b}\) gives \(P^{E-b}\equiv2\pmod a\), but \(1\le P^{E-b}<a\) and this power is odd. At \(b=E/2\), the same congruence gives \(Y\equiv2\pmod a\); together with \(2Y\equiv-1\), it forces \(a=5\) and \(Y=7\), inconsistent with \(P\equiv1\pmod4\). This exhausts the fixed repeated row case.

## A bounded supplier in the remaining binary forest

Along an unbounded sequence of four-row transfers, the simple binary forest abundance tends to \(2\). Indeed, its abundance is the transfer mantissa divided by \(1+2^{-a}\), and \(D\le2^a+1\) implies \(a\to\infty\). Although the repeated powers grow, some bounded simple prime in the binary forest must supply a repeated base. We can also bound the least repeated base supplied indirectly, independently of the valuation spent there.

Let \(S\) be the repeated bases which occur as factors of successors of simple binary rows. It has at most four elements. Any simple row with no simple children has successor supported on \(\{2\}\cup S\). To bound a tail, assign each additional row to a terminal below it or a visible root below it. The rows assigned to one endpoint lie on an ancestor path. A path starting at \(p\) contributes at most \(2/(p-1)\) to the log abundance. This is the same telescoping bound used in the [pure-forest gap](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests).

First suppose all primes of \(S\) exceed \(Y=4\cdot10^{12}\). The prefix through \(Y\) is pure, with at most \(\lfloor\log_2(Y+1)\rfloor=41\) visible roots. Their paths and the unopened pure terminals contribute at most \((2\cdot41+8)/Y\) to the log tail. A charged terminal has \(p+1=2^c m\) with \(m>1\) supported on \(S\) and \(c\ge1\). Summing the path bound \((2+4/Y)/(p+1)\) over these successors gives the total bound

\[
C_0=\frac{90}{Y}+\left(2+\frac4Y\right)\bigl((1+1/Y)^4-1\bigr)
<\frac1{40000000000}.
\]

The pure prefix has abundance at most \(2-1/20000000000\). Thus the entire forest has abundance at most \((2-1/20000000000)/(1-C_0)<2\), uniformly bounded away from 2. It follows that every sufficiently large four-row transfer has some repeated base at most \(4\cdot10^{12}\) which is supplied by a simple binary row.

To bound a supplier, suppose instead that the prefix through \(2^N-2\) is free of charges, where \(N=72\). It is pure, with at most \(N\) visible roots. For each \(m\ge N\), there are at most \((m+2)^5\) possible terminal successors in \([2^m,2^{m+1})\), counting exponent tuples over the at most five primes in \(\{2\}\cup S\). Their paths contribute at most \(4(m+2)^5/2^m\). The ratio of consecutive terms is less than \(2/3\). Including the visible-root contribution gives a log tail bound at most

\[
C_1=\frac{2N}{2^N-2}+\frac{12(N+2)^5}{2^N}<\frac1{40000000000}.
\]

Again the pure-forest gap bounds the full abundance away from 2. Thus in any unbounded sequence one can pass to a subsequence with a fixed simple binary supplier at most \(2^{72}-2\) sending an odd factor to a fixed repeated base. The value of that repeated row must still grow.

The binary forests also have a limiting forest of abundance exactly \(2\). To see this, take a subsequence on which membership of each fixed simple prime stabilises. The same terminal count gives a uniform log tail tending to zero even if there are charges in the prefix. There are at most \((N+1)^5\) terminals at or below \(2^N-2\), and hence at most that many visible roots. Replace the first term of \(C_1\) by \(2(N+1)^5/(2^N-2)\) and let \(N\to\infty\). The limit abundance then equals the limit of the original abundances. A prime base tending to infinity cannot divide the successor of any fixed simple row, so all charges of the limiting forest go to fixed repeated bases. There are at most three such bases, since having all repeated bases fixed would bound all their powers by the bounded-descendant S-unit argument. At least one charge remains by the bounded-supplier result. Finally, the limiting forest is infinite. A finite simple forest with abundance \(2\) would have total dyadic cost one, hence a single row \(p\) with \((p+1)/p=2\), which is impossible.
