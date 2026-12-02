# Cost bounds for unbranched paths from even prime powers

Let \(n\) be unitary perfect and \(a=v_2(n)\). Start at an even prime
power \(w_0=p^{e_p}=X^2\), where \(e_p>0\) is even. Follow the actual
successors as long as each odd part is one simple prime. Suppose the
last row sends an odd product \(D>1\) entirely to repeated bases. The
physical rows are \(w_0,\ldots,w_{\ell-1}\), with the intermediate
rows simple. Write \(w_\ell=D\) for the transfer, and put
\[
 w_j+1=2^{c_j}w_{j+1},\qquad
 C=\sum_{j=0}^{\ell-1} c_j.
\]

If the prime divisors of \(D\) belong to a fixed finite set \(S\),
then for every \(\delta>0\)
\[
 \log D\le(1+\delta)C\log 2+O_{S,\delta}(1),\qquad
 e_p\log p\le(2+\delta)C\log 2+O_{S,\delta}(1).
 \tag{1}
\]
The source prime \(p\) can vary. When \(D\) is a square there are also
elementary restrictions with arbitrary prime support. If \(C\) is
even, the path cannot consist entirely of cost-one rows. Moreover,
\(C\ge2(v_2(w_0-1)-1)\). This improves to \(C\ge2v_2(w_0-1)\) if
the source is a fourth power.

## The exact path equation

Let \(s_j=\sum_{i<j}c_i\). Unrolling the recurrence gives
\[
 X^2=2^C D-K,\qquad K=\sum_{j=0}^{\ell-1}2^{s_j}.
 \tag{2}
\]
The exponents in \(K\) are distinct and in \([0,C-1]\), so
\(1\le K<2^C\). If every \(c_j=1\), then \(K=2^C-1\).

Write \(2^C D=dQ^2\) with \(d\) squarefree. Both \(d\) and \(Q\)
are supported on \(S\cup\{2\}\). If \(d=1\), then
\(Q\le (Q-X)(Q+X)=K<2^C\), giving \(D<2^C\).

For \(d>1\), [Ridout's theorem](https://doi.org/10.1112/S0025579300001182)
gives \(\lvert\sqrt d-X/Q\rvert\gg_{S,\epsilon}Q^{-1-\epsilon}\)
for every \(\epsilon>0\). Indeed, reduce the fraction, whose
denominator remains supported on the same primes. The finitely many
exceptions from the theorem can be absorbed in the constant. The
finite choices of \(d\) also go into that constant. Equation (2) gives
\[
 0<\sqrt d-\frac XQ
   =\frac{K}{Q^2(\sqrt d+X/Q)}
   <\frac{\sqrt d}{D}.
\]
It follows that \(D\ll_{S,\epsilon} Q^{1+\epsilon}\). For
\(0<\epsilon<1\), substitute \(Q^2=2^C D/d\) to get
\[
 \log D\le \frac{1+\epsilon}{1-\epsilon}C\log2+O_{S,\epsilon}(1).
\]
Choosing \(\epsilon=\delta/(2+\delta)\) proves (1). The constant supplied
by Ridout is ineffective. The same argument applies if a row sends
an extra odd product into \(S\) before passing to the next simple
prime. Replace its multiplier \(2^{c_j}\) by \(2^{c_j}M_j\), where
\(M_j\) is that extra product, and replace \(C\log2\) by
\(C\log2+\sum_j\log M_j\). The prefix sum in (2) remains less than
the product of the multipliers.

## A bound across all such sources in a solution

Two paths from distinct repeated sources cannot share a simple row,
because tracing its unique supplier backwards gives a unique repeated
source. Thus the paths in any collection \(\mathcal U\) as above
are disjoint in their physical rows and their costs sum to at most
\(a+1\). Summing (1) gives
\[
 \sum_{p\in\mathcal U} e_p\log p\ll_S a+1.
 \tag{3}
\]
The same bound uses the residual dyadic budget in place of \(a+1\)
when all the rows in question lie outside the binary group. In
particular, among primes forced to exponent phase at least \(R\) by
the [seed phase constraints](erdos1052-saturated-seed-phases.md),
at most \(O_S((a+1)/(2^R\log Q_0))\) primes \(p\ge Q_0>1\) can
discharge their entire output through these paths into the fixed
set \(S\). This bounds the contribution of the specified unbranched
groups even when there are other repeated bases and forks elsewhere.

## Elementary restrictions when the terminal product is a square

Suppose \(D=Y^2\) with \(Y>1\) odd and \(C=2k\). Set \(B=2^k\),
\(f=BY-X\), \(g=BY+X\), and \(V=v_2(X^2-1)\). Then
\[
 0<f<g,\qquad fg=K<B^2,\qquad f+g=2BY,
\]
so \(f<B\) and \(f^2\equiv-K\pmod {2B}\).

If \(V\ge k+1\), equation (2) gives \(K\equiv-1\pmod {2B}\),
so \(f^2\equiv1\pmod {2B}\). One of \(f-1,f+1\) has valuation
one when \(f>1\) is odd. Hence \(f\equiv\pm1\pmod B\), and
\(f=1\) or \(B-1\). If \(f=B-1>1\), then \(g\le B+1\)
and \(Y\le1\). Thus \(f=1\). This forces
\[
 X=BY-1,\qquad K=2BY-1.
\]
The bound \(K<B^2\) rules out \(k=1\). For \(k\ge2\),\(Y\) odd
gives \(V=k+1\) and \(X\equiv-1\pmod4\). This proves
\(C\ge2(V-1)\), with equality possible only in that residue class of
\(X\). A fourth power has \(X\equiv1\pmod4\), so \(V\le k\) and
\(C\ge2V\) in that case.

If all costs are one, \(K=B^2-1\) invokes the same congruence and
forces \(Y=B/2\), which contradicts \(Y>1\) odd. If \(V\le k\),
then \(-K\equiv1\pmod {2^V}\) but \(-K\not\equiv1\pmod {2^{V+1}}\).
Since \(f^2\equiv-K\pmod {2B}\), this gives \(f^2\ge1+2^V\).
Using \(fBY<fg<B^2\) strengthens the size bound to
\(D<2^{C-V}\). Thus once this case applies, even the elementary
square argument charges the cost for both the size of the return
and the initial dyadic phase. In terms of the prime power at the
source, lifting the exponent gives
\(V=v_2(p-1)+v_2(p+1)+v_2(e_p)-1\). The odd-cost connector
\(7^2+1=2\cdot5^2\) shows why even cost is needed for these
elementary exclusions.
