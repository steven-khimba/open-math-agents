# Cyclotomic layer costs make direct repeated feedback negligible

Let \(n\) be unitary perfect, \(a=v_2(n)\), \(D\) its binary transfer, \(b=\lceil\log_2D\rceil\), \(G=2^b-D>0\), and \(g=\log(D/G)\). Use complete repeated-donor groups: an odd repeated row and all its simple descendants before another repeated base. All unmarked logarithms are natural. Let \(Q\) be a nonempty union of such groups with repeated recipient bases at most \(P\), where \(P\ge3\) is odd. Write \(r=|Q|\), let \(I_Q,O_Q\) be its exact odd exterior input and output, and \(K_Q\) its dyadic cost. This note bounds direct repeated-to-repeated traffic within \(Q\). It does not cap the repeated bases outside \(Q\).

## The bound for one physical donor

Put \(U=(P-1)/2\). For the row \(p^e\) of a donor in \(Q\), set
\[
 \mathcal L_p=\{d:d\mid e,\ e/d\text{ odd},\ d>U\},\qquad N_p=|\mathcal L_p|.
\]
Let \(\mathcal M_p\) be the divisibility-maximal elements of
\(\{d:d\mid e,\ e/d\text{ odd},\ d\le U\}\), and \(m_p=|\mathcal M_p|\). A set with no such divisors has \(m_p=0\). Let \(D_p^0(Q)\) be the odd product actually paid directly by \(p^e\) to repeated bases in \(Q\). Then
\[
 \log D_p^0(Q)
 \le \sum_{d\in\mathcal M_p}\log(p^d+1)+N_p\log P.                 \tag{1}
\]

To prove (1), write \(e=2^t m\), \(m\) odd. The raw cyclotomic layers in \(p^e+1\) have index \(2d\) for \(d\mid e\) with \(e/d\) odd. A prime \(q\le P\) dividing the successor has half-order \(d_0=\operatorname{ord}_q(p)/2\le U\). Its initial raw occurrence is at \(d_0\) with full exponent \(v_q(p^{d_0}+1)\). By odd-prime lifting, the remaining occurrences are exactly one copy in each layer of half-index \(d_0q^j\), \(1\le j\le v_q(e/d_0)\). Explicitly, on the multiples of \(d_0\) in the allowed divisor set the successor valuation is \(v_q(p^{d_0}+1)+v_q(d/d_0)\), and it is zero on the other divisors. Divisor inversion gives the asserted raw occurrences.

All low occurrences of a given \(q\) are captured in \(p^d+1\) for some maximal low \(d\): extend the largest allowed \(d_0q^j\le U\), or \(d_0\) if there is no such lift, by divisibility. A high occurrence of a small prime must be imprimitive. At most one such prime occurs in any high layer, because if \(d=d_0q^j\) with \(j\ge1\) then \(d_0\mid q-1\), making \(q\) the largest prime divisor of \(d\); its raw valuation there is one. Those high occurrences contribute at most \(N_p\log P\). This proves (1).

Every \(d\in\mathcal L_p\) has a primitive prime \(u\) of order \(2d\) by [Bang–Zsigmondy](https://zenodo.org/records/2131326), since \(p\) is odd and \(2d\ge4\), which excludes the exceptional cases. Such \(u\ge2d+1>P\) is either a simple first-generation child of this donor or a repeated recipient outside \(Q\). Distinct layers of the same donor have distinct chosen primes. Across donors the simple children are distinct by valuation-one capacity, and repeated primes outside \(Q\) are counted by the distinct actual valuation units expended by their suppliers. Hence
\[
 \sum_{p\in Q}N_p
 \le K_Q+\frac{\log O_Q}{\log P}.                              \tag{2}
\]
One may replace \(K_Q\) by the total dyadic cost on simple rows in \(Q\). When \(Q\) is downstream closed the second term is zero.

## Many maximal low indices have a further cost

For any fixed integer \(k\ge2\), the least common multiple of \(k\) distinct members of \(\mathcal M_p\) is a compatible divisor of \(e\) and lies in \((U,U^k]\). It is greater than \(U\) because already the least common multiple of two distinct maxima cannot be in the low divisor set. Thus every such least common multiple belongs to \(\mathcal L_p\). For a fixed value \(z\le P^k\), at most \(\tau(z)^k\) subsets can produce it, since each chosen divisor divides \(z\). The standard divisor bound gives \(\tau(z)\ll_{k,\varepsilon}P^\varepsilon\) for any fixed \(\varepsilon>0\), uniformly in this range. Therefore
\[
 \binom{m_p}{k}\ll_{k,\varepsilon}P^{k\varepsilon}N_p,
 \qquad
 m_p\ll_{k,\varepsilon}1+P^\varepsilon N_p^{1/k}.
\]
The second statement also covers \(m_p<k\), using \(\binom{m_p}{k}\ge(m_p-k+1)^k/k!\) otherwise.

Use \(\log(p^d+1)\le d\log p+\log2\) in (1). With \(N=\sum_{p\in Q}N_p\) and \(\log p\le\log P\), Hölder's inequality gives the support-weighted bound
\[
 \sum_{p\in Q}\log D_p^0(Q)
 \ll_{k,\varepsilon}
  Pr\log P+
  P^{1+\varepsilon}\log P\,r^{1-1/k}N^{1/k}
  +N\log P .                                                  \tag{3}
\]
One can retain the sharper weight
\(N^{1/k}\bigl(\sum_{p\in Q}(\log p)^{k/(k-1)}\bigr)^{1-1/k}\)
in the middle term before bounding by \(r^{1-1/k}\log P\). No upper bound on the exponents \(e_p\) or number of repeated destinations is used.

## Near-ceiling cross traffic is mediated by simple rows

Assume \(g\ge\gamma a\) and \(G\le a^B\), where \(\gamma,B>0\) are fixed. Suppose \(Q\) is either one strongly connected component or a nonempty downstream-closed collection, and \(P\le a^\theta\) for fixed \(0<\theta<1\). These cases both have \(I_Q\le D\), by the exterior budget in erdos1052-compressed-suppliers, and \(\log O_Q<\log I_Q\) by the cut identity. Thus (2) gives \(N=O(a)\), even if recipients outside \(Q\) are uncapped.

To bound small receiving valuations, use the exact frontier just before processing the component, or the suffix frontier when \(Q\) is downstream closed. Every actual input to \(Q\) divides that frontier. The frontier gap is at most \(G\), so the prime-adic frontier bound in erdos1052-prime-adic-cut-gap gives
\[
 v_q(I_Q)\log q \ll_{B,\theta}q\,\log^2(a+3)\qquad(q\in Q).
\]
Since its abundance deficit from one is at least \(1/I_Q\) and at most \(e^{-g}\), \(I_Q\ge e^g\). Summing over the \(r\) bases proves
\[
 r\gg_{\gamma,B,\theta} \frac{a}{P\log^2(a+3)} .
 \tag{4}
\]

For each \(p\in Q\), let \(b_p\) be full receiving valuation minus all self-returns from its own simple forest. The group abundance has denominator \(p^{b_p}\), and its positive integer numerator difference shows \(b_p\log p\ge g\). The total actual inter-donor log traffic inside \(Q\), including paths, equals \(\sum_{p\in Q}b_p\log p-\log I_Q\). It is \(\gg_\gamma ar\), because \(I_Q\le D\le2^a+1\) and (4) makes \(r\) tend to infinity.

Finally divide (3) by \(ar\) and use (4) and \(N=O(a)\). The resulting ratio is bounded by a constant times
\[
 \frac{P\log P}{a}
 \left[1+P^\varepsilon\bigl(P\log^2(a+3)\bigr)^{1/k}\right]
 +\frac{\log P}{r}.
\]
For each fixed \(\theta<1\), take a fixed large \(k\) and a fixed small \(\varepsilon>0\) with \(\theta(1+1/k+\varepsilon)<1\). The displayed ratio tends to zero, with a polynomial saving. Thus direct repeated-to-repeated traffic is \(o(ar)\), and therefore an asymptotically negligible fraction of actual inter-donor traffic within \(Q\). Further, all but \(o(r)\) receiving bases require \(\gg_\gamma a\) log weight from other origins through simple suppliers: their input from outside \(Q\) is \(O(P\log^2a)=o(a)\) individually, and only \(o(r)\) can have direct internal receipt of order \(a\).

The outcome is uniform over the actual topology of the simple forests. It forces extensive simple-mediated circulation but does not by itself bound that circulation or prove finiteness.

## Caps just below a linear scale

The multiway count also allows \(k\) to grow. For one
donor, let \(T_k\) be the largest divisor count of an
integer at most \(P^k\). The exact collision bound
\(\binom{m_p}{k}\le N_p\binom{T_k}{k}\) gives
\(m_p\le k-1+T_k N_p^{1/k}\), since the two factorial
factors cancel after clearing. The elementary estimate
\(\tau(z)\le\exp(O(\log z/\log\log(3z)))\) follows by
splitting its prime factors at \((\log z)^{1/2}\).
The small primes give at most
\(\exp(O(\sqrt{\log z}\log\log(3z)))\), and the sum of
exponents of the large primes is
\(O(\log z/\log\log(3z))\), bounding their divisor factors.

For \(P\le a\), take
\(k=\max(2,\lfloor\sqrt{\log\log(a+3)}\rfloor)\).
Then \(T_k\le\exp(O(\log a/\sqrt{\log\log a}))\).
Use \(N=O(a)\) and \(a/r\ll P\log^2(a+3)\) in the
same Hölder estimate, retaining \(k\) in the first
term. The ratio of direct cross-transfer to \(ar\)
is bounded by
\[
  \frac{P}{a}\exp\left(O\left(
            \frac{\log a}{\sqrt{\log\log a}}\right)\right)
       +O\!\left(\frac{\log P}{r}\right).
\]
In particular simple-mediated dominance still holds
when \(P\le a\exp(-C\log a/\sqrt{\log\log a})\)
for a sufficiently large absolute \(C\).

## Heavy simple cycles through the large donors

Suppose \(Q\) is the capped downstream closure of the small
indirect binary receiver. Write \(B_q=b_q\log q\) for the
outside-self height and \(J=\log I_Q\) for exterior input.
The cross-flow conserves weight if one includes exterior
entry edges and sink edges of weight
\(c_q\log2-\log A_q\) at each group. Decompose the resulting
nonnegative flow into source-to-sink paths and directed
simple cycles. This is done by subtracting the minimum edge
weight along each chosen cycle, then decomposing the remaining
acyclic flow into paths. One may keep the direct and
simple-mediated kinds of cross-edge parallel in the
decomposition. The path weights sum to \(J\).

Fix a donor \(q\) and a threshold \(T\).
Mark all direct edges and every simple-mediated edge of
weight at most \(T\). The total weight of marked edges is
at most \(W_{\rm dir}+r^2 T\), where \(W_{\rm dir}\) is
total direct log transfer. Every cycle through \(q\) that
uses a marked edge can be charged to one of its marked
edges with no double-counting of log units. Thus if
\[
                        B_q>J+W_{\rm dir}+r^2T,
\]
there is a cycle through \(q\) whose every edge is
simple-mediated with weight exceeding \(T\).
Take \(T=B_q/(4r^2)\) when \(B_q>4(J+W_{\rm dir})\).
Each edge of the resulting cycle contains at least one
actual simple-row packet of weight greater than
\(T/(a+1)\), because there are at most \(a+1\)
physical odd rows.

The [order-statistic estimate](erdos1052-schur-excision-circulation-maxima.md#actual-order-statistics-from-small-proper-boundaries)
forces at least \(\Omega_\theta(\log a/\log\log a)\)
distinct donors in the capped closure with
\(\log B_q\ge a^{(1-\theta)/2-o(1)}\), taking
\(k=\lfloor(1-\theta)\log a/(2\log\log a)\rfloor\) there.
The exterior and direct budgets are polynomial in \(a\),
by \(I_Q\le D\) and (3). Therefore every one of these
large donors lies on a heavy simple-mediated cycle.
In particular they require that many distinct simple
supplier rows in different groups, each making an
actual outgoing cross-payment of log weight at least
\(\exp(a^{(1-\theta)/2-o(1)})\). The cycles can share
vertices and edges outside those witnessing groups.
