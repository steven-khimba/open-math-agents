# A height budget for downstream groups of a small receiver

Let \(n\) be unitary perfect, \(a=v_2(n)\), \(D>1\) its binary
transfer, \(G=2^{1+\lfloor\log_2D\rfloor}-D\), and
\(L=\log(D/G)\). Suppose the binary simple abundance is above
\(2-\eta/2\), with \(\eta=1/17{,}645{,}000{,}000\).
Let \(r\) be the number of repeated odd bases and \(P\) their
maximum. Let \(J\) be the total logarithmic weight of payments
from residual simple rows into repeated bases. This includes
payments back to the repeated origin of those rows and excludes
the binary group's simple rows.

There is an absolute effective constant such that some
indirect binary receiver \(p\le(\log(a+3))^{O(1)}\) satisfies
\[
 L\ll \log p\left[1+s\log\bigl(3+a+J+rP\log(3P)\bigr)\right],
 \tag{1}
\]
where \(s\) is the number of repeated groups reachable from \(p\),
including its own group. All logarithms are natural unless a
base is shown.

In particular, fix any \(\delta>0\) and \(0<\theta<1\). If the
transfer dominates the binary budget, \(G\le D^{1-\delta}\),
and \(P\le a^\theta\), then for sufficiently large \(a\),
\[
 \log(3+J)\gg_{\delta,\theta}
      \frac{a^{1-\theta}\log a}{\log\log(a+3)}.       \tag{2}
\]
Thus repeated bases bounded by \(a^	heta\) require large
simple-mediated payments in this regime. Some residual simple
row \(x\) then satisfies
\(\log\log x\gg_{\delta,\theta}
 a^{1-\theta}\log a/\log\log(a+3)\).
In particular the hypotheses cannot hold at large \(a\) when
all residual repeated transfers are direct or when their
indirect log weight \(J\) is polynomially bounded in \(a\).

## Controlling full repeated heights by payment type

Set \(E=\max_{p} e_p\log p\) over the repeated bases.
For a direct repeated payment \(p^{e_p}+1\) into \(q\ne p\),
let \(d=\operatorname{ord}_q(p)/2\). The valuation is zero if
there is no payment. Otherwise the order is even, \(d\le(q-1)/2\),
\(q\nmid d\), and \(e_p/d\) is odd. Lifting gives
\[
 v_q(p^{e_p}+1)\log q
 =v_q(p^d+1)\log q+v_q(e_p)\log q
 \le (q-1)\log p/2+\log2+\log e_p.
\]
A repeated row cannot pay its own base directly. The incoming
valuation at any repeated \(q\) is the sum of binary transfer,
direct repeated payments and residual simple payments. Taking
the maximum in this exact ledger gives
\[
 E\le A+r\log E,\qquad
 A=(a+1)\log 2+J+r\bigl(P\log P/2+\log2\bigr).
\]
Here \(D\le2^a+1\), and \(\log e_p\le\log E\) for odd \(p\).
For \(E\ge4r\log(4r)\) one has \(r\log E\le E/2\);
otherwise the threshold itself bounds \(E\).
Consequently
\[
 E\ll 3+a+J+rP\log(3P).
\]

## Applying the determinant at the indirectly fed base

The [local receiver sieve](erdos1052-local-receiver-sieve.md)
supplies an indirect binary receiver \(p\) of the stated size.
Take its closed downstream set of \(s\) repeated groups. Let
\(X\) be the minimum physical row in those groups, counting
simple descendants. The full residual abundance equals
\(1+G/D\), so even one physical residual row \(x\) satisfies
\(1+1/x\le1+G/D\). Thus \(\log X\ge L\).
The [downstream determinant estimate](erdos1052-terminal-component-determinant.md#extending-the-bound-across-several-components)
gives
\[
 \log X\ll \log p\,(1+\log h_p),\qquad h_p\le
 \prod_{q\text{ downstream}} (e_q-H_q)\le E^s,
\]
where \(H_q\) is the simple self-return valuation at \(q\).
Combining this with the height bound proves (1).

For (2), dominance gives \(\log D\gg a\), and the bound on
\(G\) gives \(L\ge\delta\log D\gg_\delta a\). Meanwhile
\(s\le r\le\pi(a^\theta)\ll_\theta a^\theta/\log a\),
by the elementary Chebyshev bound, and
\(\log p\ll\log\log(a+3)\). Thus the logarithm on the
right of (1) must be at least of the order on the
right of (2). All terms there except \(J\) grow polynomially
in \(a\), proving (2). Finally \(J\le (a+1)\log(x+1)\) for
the largest simple row that makes such a payment, since it
bounds the individual successor log and there are at most
\(a+1\) odd rows. This gives the claimed physical height.

The argument leaves open both large repeated receiving bases
and the large simple-mediated flows identified in (2).
