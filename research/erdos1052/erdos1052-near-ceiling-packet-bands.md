# Packet-height bands in the exponentially near-ceiling residual

Let \(n\) be unitary perfect with \(a=v_2(n)\) and binary
transfer \(D>1\). Put \(b=\lceil\log_2D\rceil\),
\(G_*=2^b-D\), and \(g=\log(D/G_*)\).
The residual odd abundance is \(1+e^{-g}\).
All logarithms below are natural unless a base is given.

Use the [compressed supplier decomposition](erdos1052-compressed-suppliers.md).
For each repeated base \(p\), its group consists of its
row \(p^{e_p}\) and all subordinate simple rows before a later
repeated base. Write \(E_p=e_p\log p\), let \(C_p\) be the
group's dyadic cost, and let \(D_p\) be its total odd output
to repeated bases. At every physical row of this group take
its entire odd output to repeated bases as one packet,
omitting trivial packets. This includes the repeated origin
if it makes a direct repeated payment.

Order the packet log heights and partition them into consecutive
nonempty bands in which the largest log height is at most twice
the smallest. Let \(L_p\) be the least number of such bands.
Write \(S_p=\operatorname{supp}D_p\), \(s_p=|S_p|\), and
\[
 \mu_p=30^{s_p+6}(s_p+3)^5
        \prod_{q\in S_p\cup\{p\}}(1+\log q).
\]
There are absolute effective constants in
\[
 g\ll \mu_p(1+L_p)\,[\log(a+3)+\log\mu_p],
 \qquad
 \sum_{p\ {\rm repeated}}
 \frac1{\mu_p[\log(a+3)+\log\mu_p]}
 \ll \frac{b}{g}
 \quad(g>0).
 \tag{1}
\]
The bound does not restrict branching, path length, or the
exponents on any receiving base.

Suppose that \(g\ge\gamma a\) for fixed \(\gamma>0\), and every
repeated base is at most \(P\le a^\theta\), for fixed
\(0<\theta<1\). If each origin group pays at most \(d\) distinct
repeated bases, with \(d\) fixed, then (1) gives
\[
 \#\{p:p\text{ repeated}\}
 \ll_{\gamma,d}(1+\log P)^{d+1}\log(a+3).
 \tag{2}
\]
In particular a polynomially growing count of repeated bases is
incompatible with bounded group receiving rank in this regime,
even if each group has arbitrarily many physical rows.

There is also a claim without bounded group receiving rank.
For \(0<\theta\le1/2\), some group has
\[
 L_p\gg_{\gamma,\theta}
 a^{1-2\theta}
 \frac{(\log a)^2}{(\log\log(a+3))^2}.
 \tag{3}
\]
Thus a bounded number of comparable packet log-height bands
in every group is impossible, even permitting moving support
up to \(a^{1/2}\).

## Large-order pressure into the simple forest

Every residual row \(x\) satisfies \(x\ge e^g\) from the exact
residual abundance. In particular every repeated exponent
\(e_p\ge g/\log P\). The
[raw-layer bound for small recipients](erdos1052-large-order-rank-escape.md#most-of-one-large-exponents-successor-is-at-large-orders)
says that the immediate output of \(p^e\) to odd primes
at most \(Y\) has log weight
\[
 O\big(Y\tau(m)\log p+\log m\big),\qquad e=2^s m,\ m\text{ odd}.
\]
Take \(Y=P\). If \(g\ge\gamma a\) and \(P\le a^\theta\), this
is at most \(O_{\gamma,\theta}(a^{-\kappa})E_p\) for some
\(\kappa>0\), using \(\tau(m)\ll_\epsilon m^\epsilon\) with
\(\epsilon<1-\theta\). The dyadic loss at the origin is at most
\(\log(p+1)\), also negligible in this comparison. Thus each
repeated origin sends at least a \(1-O_{\gamma,\theta}(a^{-\kappa})\)
fraction of its full log weight directly into simple roots
above \(P\). These first-generation roots are disjoint between
different origins. The proof of (1) controls how many different
log heights are needed when the large weights are eventually
relayed by the simple forest back to the small repeated bases.

## The small exact form at every origin

The exact group abundance is
\[
 A_p=2^{C_p}D_p/p^{e_p}.
\]
It satisfies \(1<A_p\le1+e^{-g}\), since every other residual
group has abundance above one. Also \(\log D_p\le E_p\),
because \(D_p<p^{e_p}\). Apply the rational version of
[Matveev's estimate](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n3-p05.pdf#page=21)
to \(A_p-1>0\), using the positive arguments 2 and the primes
in \(S_p\cup\{p\}\). The exponents in absolute value are
\(O(E_p+a+2)\): the dyadic cost is at most \(b\le a+1\)
and the odd valuation times its log is at most \(E_p\).
For a rational integer argument \(q\), use height
\(1+\log q\). The degree is one and there are at most
\(s_p+2\) arguments. Thus the usual explicit constant
\(1.4\cdot30^{t+3}t^{4.5}\) for \(t\) arguments is
absorbed in \(\mu_p\), up to a common absolute constant,
and
\[
 g\ll\mu_p\,y_p,\qquad y_p=\log(E_p+a+3).
 \tag{4}
\]

## Freezing the physical packets by log-height bands

Here the
[ordered physical transfer](erdos1052-ordered-transfer-cost.md)
argument is applied with the explicit moving-support constant
and with one comparison per band. After freezing an initial
segment of packets, put
\[
 \beta=C_p+1+\sum_{\rm frozen}\log T_i .
\]
An active node is a physical row having an unfrozen packet
at itself or below it. Keep an inactive subtree at its exact
value. At each active node omit the final subtraction by one
and recursively use the leading value of its active children.
The resulting leading value at the repeated root is
\(A\prod_{\rm unfrozen}T_i\), with \(A\) a positive integer,
strictly greater than \(p^{e_p}\). Recursing on subtrees shows
\(\log A\le C_p\log2+\sum_{\rm frozen}\log T_i\le\beta\).

At an active row its relative error is at most the sum of
the active children's errors plus the inverse of its leading
value. Assign each active row to one unfrozen packet below it,
including a packet at itself. Along a chain of rows assigned
to one packet \(T_i\), leading values double at each step,
starting at least at \(2T_i\), since every odd row has positive
dyadic cost. Thus the sum of the inverse leading values for
those assigned rows is at most \(1/T_i\). It follows that
\[
 0<1-\frac{p^{e_p}}{A\prod_{\rm unfrozen}T_i}
 \le\sum_{\rm unfrozen}\frac1{T_i}.
\]
If \(h\) is the smallest unfrozen log height, the right side is
at most \((a+1)e^{-h}\). When this is below \(1/2\), the nonzero
multiplicative form \(A\prod T_i/p^{e_p}-1\) has magnitude
\(O((a+1)e^{-h})\). Matveev now uses at most \(s_p+3\) arguments,
adding \(A\) with coefficient one and height at most \(\beta\).
The exponent bound remains \(O(E_p+a+2)\). Therefore
\[
 h\ll \mu_p\beta y_p+\log(a+3).
\]
The bound holds also if \((a+1)e^{-h}\ge1/2\), since then
\(h\le\log(2(a+1))\).
A whole band of \(m_j\) packets adds at most \(2m_jh\) to
\(\beta\). This allows at most a factor
\(1+c\,m_j\mu_p y_p\) per band, for an absolute \(c\).
The total of the \(m_j\) is at most \(C_p\le a+1\).
At the end \(E_p\le C_p\log2+\log D_p\le\beta\), so for
\(L_p\ge1\)
\[
 y_p\ll \log(a+3)
       +L_p\,[\log(a+3)+\log\mu_p+\log y_p].
\]
The implied constants are absolute. Since \(L_p\le a+1\),
use \(\log y_p\le y_p/(c' L_p)+\log(c'L_p)\), with a
sufficiently large absolute \(c'\), and absorb the resulting
multiple of \(y_p\). This proves
\[
 y_p\ll (1+L_p)[\log(a+3)+\log\mu_p].
 \tag{5}
\]
If there are no packets, \(D_p=1\) and \(E_p\le C_p\log2\),
which gives (5) with \(L_p=0\). Near an exponential ceiling,
the large-order estimate in fact forces nonempty simple
portions of the groups.

Combining (4) and (5) and summing proves (1), since every
packet site costs at least one unit, hence
\(\sum_p L_p\le\sum_p C_p=b\) and \(\#\{p\}\le b\).
For (2), when \(s_p\le d\), we have
\(\mu_p\ll_d(1+\log P)^{d+1}\) and
\(\log\mu_p=O_d(1+\log\log(3P))\).

## The strongest individual packet-band demand

Assume \(g\ge\gamma a\) and \(P\le a^\theta\). For large \(a\),
the binary simple forest has abundance \(2-O(e^{-\gamma a}+2^{-a})\).
The hypotheses of the
[small-receiver height budget](erdos1052-small-receiver-height-budget.md)
then apply in the form of its bound (1). Namely, its
polylogarithmic indirect binary receiver \(p_0\) satisfies
\[
 g\ll \log p_0\,
  [1+s\log(3+a+J+rP\log(3P))],
\]
where \(s\le r\) and \(J\) is the total log weight paid by
residual simple rows into repeated bases. Use
\(\log p_0\ll\log\log(a+3)\), \(r\ll_\theta a^\theta/\log a\),
and \(g\ge\gamma a\). The other terms inside the logarithm
are polynomially bounded in \(a\), so this gives
\[
 \log(3+J)\gg_{\gamma,\theta}
 a^{1-\theta}\log a/\log\log(a+3).
\]
Each group's odd output is at most \(E_p\), so
\(J\le\sum_p E_p\le r\max_p E_p\), where \(r\) is the number
of repeated bases. There is therefore a \(p\) with
\(y_p\gg_{\gamma,\theta} a^{1-\theta}\log a/\log\log a\).
Use \(r\le\pi(P)\ll_\theta a^\theta/\log a\) and
\(\log\mu_p\ll (r+1)(1+\log\log(3P))\), since \(s_p\le r\).
Formula (5) now yields (3) for \(0<\theta\le1/2\).
If all groups have \(s_p\) bounded, the same comparison gives
some \(L_p\gg a^{1-\theta}/\log\log a\) for any
\(\theta<1\). This last claim is independent of the
collective count obstruction (2).

The statements exclude small packet-band count and, separately,
large repeated rank with sparse group outputs. They still permit
a large number of packet bands when the support and physical
topology both grow.

## Consequences for the transfer graph

For any fixed \(\xi>0\), suppose \(P\le a^\theta\) and at
least \(a^\xi\) repeated bases occur along an exponentially
near-ceiling family. For any fixed \(0<\kappa<\xi\), the
number of origin groups that pay at most
\(\kappa\log a/\log\log a\) different repeated bases is
at most \(a^{\kappa+o(1)}\). Indeed for these groups
\(\log\mu_p\le(\kappa+o(1))\log a\) by its explicit
definition, so the reciprocal cost in (1) is at least
\(a^{-\kappa-o(1)}\). The sum in (1) is bounded.
In particular almost every group must then have
outdegree growing on the scale \(\log a/\log\log a\),
when one counts distinct repeated destinations and
permits self-returns.

There is also a separate budget over terminal strongly
connected components \(Q\) of the repeated-donor graph.
Let \(p_Q\) be the least base in \(Q\) and \(r_Q=|Q|\).
The
[two-logarithm component determinant bound](erdos1052-terminal-component-determinant.md)
gives
\[
 g\ll \log p_Q\left(1+\sum_{p\in Q}\log e_p\right).
\]
Its inputs are \(X\ge e^g\) for the smallest row in \(Q\)
and a determinant denominator at most \(\prod_{p\in Q}e_p\).
For \(p\in Q\), all recipients of its group are in \(Q\)
by terminality. Therefore (5) with \(s_p\le r_Q\) gives
\[
 \sum_{p\in Q}(1+L_p)\gg
 \frac{g}{\log p_Q\,[\,\log(a+3)+r_Q(1+\log\log(3P))\,]} .
 \tag{6}
\]
These components have disjoint physical forests, so the left
side of (6), summed over the terminal components, is at most
\(2b\). If \(g\ge\gamma a\) and \(P\le a^\theta\), there are
therefore at most \(O_{\gamma,\theta,R}((\log a)^2)\)
terminal components of size at most any fixed \(R\).
Each such component also requires \(\Omega_{\gamma,\theta,R}
(a/(\log a)^2)\) simple packet sites: the repeated rows
can provide at most one packet each, so only \(O(R)\)
of the counted bands might come from those rows.
This does not require the other components to have bounded
rank or bounded local support.

## Necessary binary receiving rank

There is a complementary lower bound on the number \(r_D\)
of distinct primes in \(D\) itself, independent of the residual
packet arrangement. Apply the same explicit rational Matveev
bound to \(2^b/D-1=e^{-g}>0\). Its coefficients are \(O(a+1)\)
and its prime arguments are 2 and the primes of \(D\).
In the exponential regime this gives
\[
 \log a\le r_D\log 30+\sum_{q\mid D}\log(1+\log q)
           +O_\gamma(\log(r_D+2)+\log\log(a+3)),
 \tag{7}
\]
with each prime counted once. If \(P\le a^\theta\), then
\(r_D\ge(1-o(1))\log a/\log\log a\).
More precisely \(P\ge(1-o(1))\log a\), by bounding the
prime terms on the right of (7) by all primes
through \(P\) and using \(\pi(P)\sim P/\log P\) when
\(P\) is at most \(\log a\). Thus bounded local outdegree and
exponentially near ceiling would need a growing number of
binary-funded groups while still obeying (2).

An elementary special case does force larger \(P\). If the gap
\(G_*\) is an odd perfect \(h\)-th power with \(h>2\) and
\(h\mid b\), write \(D=(2^{b/h})^h-v^h\), with \(v\) odd.
Bang–Zsigmondy gives a prime dividing \(D\) of order \(h\)
for \(2^{b/h}/v\), apart from the usual \(2^6-1\) exception.
Thus \(P\ge h+1\). In particular \(G_*=1\) is impossible for
large \(a\) with \(g\ge\gamma a\) and \(P\le a^\theta\),
\(\theta<1\), by taking \(h=b\gg a\).

## Sparse downstream graphs when packet bands are bounded

The same polylogarithmic indirect binary receiver \(p_0\) used
above gives a further obstruction without bounding individual
group ranks. Let \(S_0\) be its closed downstream set in the
repeated-donor graph. The
[downstream determinant estimate](erdos1052-terminal-component-determinant.md#extending-the-bound-across-several-components)
and (5) imply
\[
 \frac{g}{\log p_0}\ll
 \sum_{p\in S_0}(1+L_p)
 \left[\log(a+3)+(s_p+1)(1+\log\log(3P))\right].
 \tag{8}
\]
Indeed the determinant bound controls \(g/\log p_0\) by
\(1+\sum_{p\in S_0}\log e_p\), and \(\log e_p\le y_p\).
For \(g\ge\gamma a\) and \(P\le a^\theta\), \(\theta<1\),
the left side is \(\gg_\gamma a/\log\log(a+3)\).
If \(L_p\) is bounded by a fixed constant in \(S_0\),
the contribution of the plain \(\log(a+3)\) term on the
right is \(O(a^\theta)\), since \(|S_0|\le\pi(P)\).
It follows that
\[
 \sum_{p\in S_0}s_p\gg
 \frac{a}{(\log\log(a+3))^2}.
 \tag{9}
\]
The constant may depend on the bound for \(L_p\),
\(\gamma\), and \(\theta\). The sum counts distinct
directed pairs of repeated origins, including possible
self-payments. Thus at bounded packet-band count an
\(O(a^{1-\delta})\) downstream edge count is impossible
for any fixed \(\delta>0\), throughout \(0<\theta<1\),
even if some groups have large individual support.
More generally (8) gives the corresponding constraint
on the edge count weighted by \(1+L_p\).
