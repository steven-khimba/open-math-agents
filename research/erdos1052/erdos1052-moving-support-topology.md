# Dominant binary transfer with moving support and compressed topology

Let \(n\) be unitary perfect with \(a=v_2(n)\ge4\). Follow the simple odd rows from the binary seed \(2^a+1\), stopping at repeated bases. Let \(C\) be the total dyadic cost of these simple rows, and let \(D\) be the odd transfer into the repeated bases, including the direct part \(J\) of the seed. Suppose
\[
 C\le \operatorname{clog}_2 D,
 \qquad C+\operatorname{clog}_2 D=a+1.
\]
In particular \(C\le(a+1)/2\). Write \(S=\{q:q\mid D,\ q\ \text{prime}\}\) and \(r=|S|\). All logarithms are natural unless a base is indicated.

For a simple row of prime value \(p\), write \(A_p=2^{v_2(p+1)}\prod_{q\in S}q^{v_q(p+1)}\). Its exact recurrence is \(p=A_p\prod_j v_j-1\), where the \(v_j\) are its simple child values. A maximal run of \(L\) unary rows with a single common multiplier \(A=A_p\) has upper endpoint \(u\) and lower endpoint \(v\) satisfying
\[
 u=Bv-\frac{B-1}{A-1},\qquad B=A^L.
\]
Compress every such run to one node. Each run node represents just its \(L\) unary rows, and its lower endpoint is the value of its child node. Every ordinary node represents one row. Write \(K\) for the total number of nodes in the compressed forest. The underlying row sets of the compressed nodes are disjoint.

## An explicit necessary inequality

Define
\[
 M=2\cdot30^{r+5}(r+2)^5\bigl(1+\log(a+1)\bigr)
       \prod_{q\in S}(1+\log q),
 \qquad
 G=100(K+1)M.
\]
Then the hypotheses imply
\[
 G^{2K+2}>\frac{a\log 2}{100}. \tag{1}
\]
In particular \(a\) is bounded in terms of \(B_0,K_0,r_0\) if \(K\le K_0\), \(r\le r_0\), and every \(q\in S\) satisfies \(q\le\exp((\log(a+2))^{B_0})\), even when all those primes vary with \(a\). More generally an unbounded family in the dominant regime cannot satisfy
\[
 (K+1)\left[r+\log(r+2)+\sum_{q\in S}\log(1+\log q)
            +\log\log(a+2)+\log(K+2)\right]=o(\log a).
\]
For example, polynomial-size transfer primes \(q\le a^{B_0}\) allow moving \(K\) and \(r\) whenever \((K+1)(r+1)=o(\log a/\log\log a)\).

## The height gap

Assume instead \(G^{2K+2}\le a\log2/100\). Record the logarithmic height of every compressed node's value and the log of every run multiplier \(A\). There are at most \(2K\) entries, including the lower-endpoint values because these are child-node values. Among the \(2K+1\) disjoint open intervals
\[
 (G^j,G^{j+1}),\qquad 1\le j\le2K+1,
\]
one contains no entry. Write \(T=G^j\) and \(U=G^{j+1}=GT\) for that interval. Every recorded value and multiplier has log either at most \(T\) or at least \(U\). An entry on a boundary satisfies the appropriate weak inequality. Also \(U\le a\log2/100\).

## Positive approximants and their error

For each root build a positive approximant \(\widetilde u\), moving down the compressed tree only as needed. An approximant is a product of some actual node multipliers \(A_p\) or run multipliers \(A^L\), along with small positive rational factors.

- If the node value \(u\) has \(\log u\le T\), take \(\widetilde u=u\) as one small factor and stop below the node. Its logarithmic approximation error is zero.
- At a large ordinary node, take \(\widetilde u=A_p\prod_j \widetilde v_j\). The additional signed logarithmic error, beyond the sum of child errors, is \(\log(1+1/u)\), of magnitude at most \(e^{-U}\).
- At a large run node with either \(\log A\ge U\) or \(\log v\ge U\), take \(\widetilde u=B\widetilde v\). Write \(u/(Bv)=1-x\) with \(x=(1-B^{-1})/((A-1)v)\). Since \(A\ge2\) and \(v\ge3\), one has \(0\le x\le2e^{-U}<1/2\). The added error has magnitude \(-\log(1-x)\le4e^{-U}\).
- At a large run node with \(\log A,\log v\le T\), put \(w=v-1/(A-1)\) and take \(\widetilde u=Bw\). This is positive because \(v\ge3\) and \(A\ge2\). The exact identity is \(u=Bw+1/(A-1)\), so \(\widetilde u/u=1-1/((A-1)u)\). The error has magnitude at most \(2e^{-U}\). The new factor \(w=((A-1)v-1)/(A-1)\) has logarithmic height at most \(2T\). No recursion at the lower endpoint is needed in this case.

The forest has no merges since a simple row receives exactly one prime valuation in the full unitary divisor sum. Consequently each compressed node is processed at most once. The total signed error from the roots, after taking logs, has absolute value at most \(4Ke^{-U}\).

Set \(Z=J\prod_{u\text{ root}}\widetilde u\). The exact seed identity \(J\prod_{u\text{ root}}u=2^a+1\) gives
\[
 \left|\log\frac{Z}{2^a}\right|
 \le 4Ke^{-U}+2^{-a}\le(4K+1)e^{-U}.
\]
This remains true for an empty forest. By the definition of \(G\) and \(U\ge G^2\), the right-hand side is below \(1/2\). Hence
\[
 \left|\frac{Z}{2^a}-1\right|\le(8K+2)e^{-U}. \tag{2}
\]

## Coefficients and strict separation at 2

Write
\[
 Z=2^c\prod_{q\in S}q^{d'_q}\,W,
\]
where \(W\) is the product of the small integer and rational factors. There is at most one such factor per processed node. For a positive reduced rational \(u/v\), write \(h(u/v)=\log\max(u,v)\). This height is subadditive under multiplication. Therefore \(h(W)\le2KT\).

Every multiplier used in an approximant comes from a distinct actual row or a run of distinct actual rows, because a small subtree is absorbed whole and the recursion stops there. The exponent \(c\) is therefore at most \(C\). Likewise the odd exponents \(d'_q\) from the selected multipliers and the actual seed contribution \(J\) are at most \(v_q(D)\). In particular all these exponents are at most \(a+1\), by the exact budget, \(D\le2^{a+1-C}\), and \(q\ge3\). The exponents in \(Z/2^a\) are \(c-a\), the \(d'_q\), and 1 on \(W\), all bounded in absolute value by \(a+1\).

For any positive rational \(W\), \(|v_2(W)|\le h(W)/\log 2\). We have \(2KT\le2U\) since \(G\ge K\), and therefore
\[
 v_2(Z)=c+v_2(W)\le\frac{a+1}{2}+\frac{2KT}{\log2}
 \le\frac{a+1}{2}+\frac{a}{50}<a.
\]
This proves \(Z\ne2^a\), without any common sign assumption on the root approximation errors. It uses actual transfer dominance through the bound on \(C\).

## Logarithmic-form contradiction

Apply [Matveev's lower bound](https://www.mathnet.ru/eng/im314) in the real multiplicative form of [Bugeaud, Mignotte and Siksek, Theorem 9.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21). Here the field is \(\mathbb Q\), the positive rational arguments are \(2\), the \(q\) in \(S\), and \(W\), and \(\Lambda=Z/2^a-1\ne0\). Omit trivial arguments or terms of zero exponent. There are at most \(r+2\) arguments. Their modified heights may be bounded by \(1\), the \(1+\log q\), and \(1+2KT\), respectively. Indeed \(|\log W|\le h(W)\). The selected coefficient bound is \(a+1\). With the specified \(M\) these estimates give
\[
 -\log|\Lambda| < M(1+2KT)\le 3M(K+1)T=3U/100.
\]
On the other hand (2) gives \(-\log|\Lambda|\ge U-\log(8K+2)>U/2\), since \(U\ge G^2\) and \(G\ge100(K+1)\). This contradiction proves (1).

The argument controls moving prime support and many long constant-multiplier runs in the stated parameter ranges. It leaves open the dominant-transfer case with large support heights or too many distinct compressed nodes.

For bounded \(r\) and logarithmic receiver heights bounded by a fixed power of \(\log a\), (1) forces \(K+1\gg\log a/\log\log a\). If \(K\ge\log a\) this already holds. Otherwise \(\log G=O(\log\log a)\) and taking logarithms in (1) proves the claim. Conversely, when \(K,r\) are bounded, (1) forces some recipient to have \(\log q\ge a^c\) for an effective \(c>0\) depending on the bounds on \(K,r\), once \(a\) is sufficiently large.

The [exact replay](erdos1052-moving-support-topology-replay.py) checks compression, transfer accounting and rational approximation inequalities on the five known unitary perfect numbers and two synthetic successor forests. It exercises all four approximation cases at multiple cut heights.
