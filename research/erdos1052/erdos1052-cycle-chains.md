# A chain-sweep bound for repeated valuation cycles

Use the [compressed supplier decomposition](erdos1052-compressed-suppliers.md). Let \(D\) be the binary transfer and \(b=1+\lfloor\log_2D\rfloor\) the total dyadic cost outside the binary group. In particular there are at most \(b\) odd components in all repeated-origin groups together.

Take a directed cycle of repeated origins \(r_1^{e_1},\ldots,r_k^{e_k}\), with indices taken cyclically. A self-edge is allowed. Set
\[
 L_i=e_i\log r_i,\qquad
 t_i=v_{r_{i+1}}(D_{r_i^{e_i}})\log r_{i+1},\qquad
 m_i=\log D_{r_i^{e_i}}-t_i .
\]
Thus \(t_i\) is the designated outgoing log transfer, and \(m_i\) counts all the secondary transfers. Write
\[
 B_0=b\log 2+\sum_i m_i.
\]
At origin \(i\), mark any subset of the simple rows that supply \(r_{i+1}\). The weight of a marked row \(v\) is \(h(v)=v_{r_{i+1}}(v+1)\log r_{i+1}\). Let \(M\) be the total designated transfer not assigned to a marked row, including any direct transfer at an origin.

Partition the marked rows of each group into chains in the ancestry order. Choose one distinguished chain with \(n\) marked rows, and let \(m\) be the number of marked rows in all the other chains. With
\[
 K=B_0+M+\log(2b),\qquad
 F(n,m)=2^m\left(1+\frac{n}{m+1}\right)^{m+1},
\]
one has
\[
 \max_i L_i\le B_0+M+K F(n,m).
 \tag{1}
\]
The bound does not require the primary transfer at every group to lie on a single path. The chains in a partition can share unmarked ancestors.

## The cycle budget

Write \(\delta_i=c_i\log2-\log A_i>0\), where \(c_i\) and \(A_i\) are the cost and abundance of group \(i\). Let \(d_i=L_i-t_{i-1}\ge0\), which is the log valuation at \(r_i\) supplied outside the designated incoming edge. Then
\[
 L_i-t_i=\delta_i+m_i,\qquad
 \sum_i d_i=\sum_i(\delta_i+m_i)\le B_0.
\]
Following the cycle from the endpoint of any designated edge and summing \(L_{j+1}-L_j=d_{j+1}-(\delta_j+m_j)\) gives \(L_j\le t_i+B_0\) for any \(i,j\). Consequently it suffices to bound the complete designated transfer at one origin.

## The suffix estimate

Order each marked chain from its deepest site up toward the origin. At a given stage discard an initial segment of the chain, of total weight \(\sigma_\mathfrak c\), and retain its remaining marked rows. At an active chain let \(h_\mathfrak c\) be the weight of the first remaining mark.

The site at that mark has size at least \(\exp(\sigma_\mathfrak c+h_\mathfrak c)\). For the first mark on a chain this follows from its successor containing the marked prime power and a factor \(2\). Along the path between successive marks an odd parent with marked factor \(q^u\) and child \(y\) has value at least \(2q^u y-1\ge q^u y\). Unmarked steps only increase size. Multiplying these inequalities proves the cumulative bound.

Retain all cycle origins and the simple ancestry of the remaining marks, including the marked rows themselves. Before an origin loses all its active chains, every retained row has size at least \(\exp(H)\), where
\[
 H=\min_{\mathfrak c\ {\rm active}}(\sigma_\mathfrak c+h_\mathfrak c).
\]
Indeed each retained simple row lies above a remaining mark, and each cycle origin lies above one in its own group.

Multiplying the actual successors of the retained rows cancels all retained simple primes, since each has its supplier within the retained set. Also cancel the designated repeated-prime valuations from the remaining marks only. The abundance of the retained rows is \(N/P>1\) for a positive integer \(N\), with
\[
 \log P=\sum_i d_i+M+\sum_\mathfrak c\sigma_\mathfrak c
       \le B_0+M+\sum_\mathfrak c\sigma_\mathfrak c .
\]
Here \(P\) is the product of repeated prime powers remaining after those designated cancellations. A marked row discarded in one chain can still lie in the ancestry of a retained mark in another chain. Its valuation then belongs to the integer numerator, and is still omitted from the designated cancellation. Likewise, an unretained child prime is an integer factor in that numerator. No closure assumption on these unretained child primes is used.

The integer gap gives \(\log(N/P)\ge1/(2P)\). The retained set has at most \(b\) rows, so its log abundance is at most \(b\exp(-H)\). Therefore
\[
 \min_{\mathfrak c\ {\rm active}}(\sigma_\mathfrak c+h_\mathfrak c)
 \le K+\sum_\mathfrak c\sigma_\mathfrak c .
 \tag{2}
\]
This cut uses the actual prime successors as well as the valuation ledger.

## Sweeping the chains

Start from \(\sigma_\mathfrak c=0\) and discard a next mark attaining the minimum in (2). The update on its chain satisfies
\[
 \sigma_\mathfrak c\ \longleftarrow\ \sigma_\mathfrak c+h_\mathfrak c,
 \qquad h_\mathfrak c\le K+\sum_{\mathfrak d\ne\mathfrak c}\sigma_\mathfrak d .
\]
Stop when all marked rows in any one origin have been discarded. If some origin starts without marks, its designated transfer is already at most \(M\) and (1) follows immediately.

Put \(V=K+\sum_\mathfrak c\sigma_\mathfrak c\). A run of \(\lambda\) updates on the distinguished chain increases \(V\) by a factor at most \(1+\lambda\), since the upper bound on the increment stays fixed throughout the run. Each update on a different chain increases \(V\) by a factor at most two. There are at most \(m\) such updates. The distinguished updates split into at most \(m+1\) runs with total length at most \(n\). Pad with zero-length runs and use AM–GM to bound the product of the run factors by \((1+n/(m+1))^{m+1}\). Thus \(V\le K F(n,m)\). The exhausted origin has complete designated transfer at most \(M+\sum_\mathfrak c\sigma_\mathfrak c\), and the cycle budget propagates this bound to every \(L_i\). This proves (1).

## Bounded exceptions and sublinear exceptions

Suppose \(B_0+M\) is polynomially bounded in \(b\) along a family. The marked rows all belong to the residual groups, so \(n+m\le b\).

- If \(m\) stays bounded, (1) makes every \(e_i\) polynomially bounded in \(b\). In particular \(b=O((\log a)^C)\) then gives polylogarithmic exponents in \(a\).
- If \(b	o\infty\) and \(m=o(b)\), (1) gives \(e_i\le\exp(o(b))\). Indeed \(\log F\le m\log2+(m+1)\log(1+b/(m+1))=o(b)\). This need not be polynomial in \(b\).

For bases in a fixed finite set, direct primary transfer at the repeated origins can be included in \(M\) without requiring it to be bounded independently of their exponents. At distinct fixed bases \(p,q\) with \(q\mid p^e+1\), lifting the exponent gives \(v_q(p^e+1)=O_{p,q}(1)+v_q(e)\); the direct self-transfer is zero. Thus if \(E=\max_i L_i\), the direct contributions to \(M\) are \(O(\log(2+E))\), with a constant depending on the fixed support. If the remaining part of \(M\) is \(M_*\), (1) gives a bound of the form \(E\ll F(b+\sum_i m_i+M_*+1+\log(2+E))\). The elementary inversion \(E\ll F(b+\sum_i m_i+M_*+1+\log(2F))\) preserves the two consequences above.

The sweep does not force the secondary budget or the exceptions to be small. In particular, if substantial marked transfer is distributed across several long chains, the run factor can still be exponential in \(b\).
