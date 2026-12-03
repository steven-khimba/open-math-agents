# The escaping supplier's affine spine and its off-spine height

Suppose there is one escaping simple supplier \(Q\) of a sole repeated base \(p\), owned by the binary seed, with \(v_p(Q+1)=E=e-c\) and fixed \(c\). On its path from \(Q\) to the simple seed root, write
\[
 q_0=m_0p^E-1,\qquad q_j=m_jq_{j-1}-1,\qquad
 m_j=2^{k_j}C_j,\ C_j\ {\rm odd},\quad 0\le j\le t.
\]
Let \(R\) be the product of the other odd seed factors, so that \(2^a+1=R q_t\). Put
\[
 \begin{aligned}
 A&=R\prod_{j=0}^t m_j=2^D C, &
 B&=R(1+m_t+m_tm_{t-1}+\cdots+m_t\cdots m_1),\\
 D&=\sum_{j=0}^t k_j,& C&=R\prod_{j=0}^t C_j .
 \end{aligned}
\]
Then \(2^a+1=Ap^E-B\) and \(0<B<A\). In fact \(B/A=\sum_{j=0}^t(m_0\cdots m_j)^{-1}<2/m_0\), hence \((B+1)/A\le3/m_0\).

## Primitive p-adic Subspace application

As \(A(p^E-1)<2^a+1\), we have \(D\le a\). Thus
\[
 (U,V)=(2^{a-D},Cp^E)
\]
is an integral primitive pair, \(V>U\), \(V-U=(B+1)/2^D\), and its height is \(V\). Apply the Subspace Theorem at the infinite, 2-adic and \(p\)-adic places, with respective independent forms \((V-U,V)\), \((U,V)\) and \((U,V)\). Their product in normalized absolute values is
\[
 \frac{(V-U)V}{U}\,|V|_p
 \ll \frac{B+1}{2^D p^E}\ll\frac{C}{m_0p^E},
\]
using \(V/U=1+O(p^{-E})\). Therefore for every fixed \(\varepsilon>0\), eventually
\[
 (1+\varepsilon)\log C
 \ge (1-\varepsilon)E\log p+\log m_0-O(1),
\]
since otherwise the form product would be bounded by \(V^{-\varepsilon}\) and all exceptional primitive pairs would lie on finitely many lines. In particular \(\liminf\log C/(E\log p)\ge1\). If the bottom multiplier \(m_0\) itself has exponential size on this scale, the lower bound is stronger. In the regime \(\log C_0=O(E)\), dividing the odd coefficient by the bottom siblings \(C_0\) still leaves
\[
 \log(C/C_0)\ \ge\ (1-o(1))E\log p + (1-o(1))k_0\log 2 .
\]
Each maximal off-spine simple subtree rooted at \(q\) satisfies \(q\le2^{D_{\rm branch}}p^{w_{\rm branch}}\), by its exact multiplicative balance and abundance at least one. All off-spine \(p\)-packets have bounded total \(c\). Thus the corresponding off-spine binary cost, even excluding the bottom siblings in the indicated regime, is at least linear in \(E\).

The affine coefficient threshold 1 is sharp without the arithmetic frontier restrictions. Choose \(u=\lceil\log_2(4p^{2E})\rceil\), let \(C\) be the least odd integer at least \(2^u/p^E\), and put \(W=Cp^E-2^u\). Then \(0<W<2p^E\le C/2\) and \(\log C=E\log p+O(1)\). For arbitrary \(D\ge1\), setting \(a=u+D\), \(A=2^D C\), \(B=2^D W-1\) gives the affine equation and \(0<B<A\), with the exact primitive normalization. This construction does not realize the shift spine or the squarefree odd coefficient.

## Effective linear bound from the refined three-logarithm estimate

Put \(h=\max(1,\log C)\) and \(u=a-D\). The nonzero real form
\[
 \Lambda = u\log 2-E\log p-\log C
\]
satisfies \(|\Lambda|\ll p^{-E}/m_0\). The refined bound of Matveev, in Bugeaud's survey Theorem 1.1(1.6), orders \(C\) last and uses its coefficient \(-1\) to give
\[
 \log|\Lambda|\ge -K_p h\log\max(3,O_p((E+h)/h)).
\]
Consequently \(E\ll_p h\) effectively: if \(h\ge E\) it is immediate, and otherwise \(E/h\ll_p \log(O_p(E/h))\), which bounds \(E/h\). This removes the \(\log E\) loss from an unweighted application and gives an effective positive linear coefficient weaker than the Subspace coefficient 1. A fixed \(C=1\) can instead be treated by a two-log bound.

## Effective p-adic charge on the prefix itself

Let \(W=(B+1)/2^D\), so \(2^u+W=Cp^E\). Along escape \(u\ge1\), hence \(W\) is odd, and \(W\) is a \(p\)-adic unit. If \(W>1\), the two bases \(2,-W\) are multiplicatively independent. The Bugeaud–Laurent two-logarithm bound, as stated in Theorem 1.4 of Bugeaud's B-prime survey, gives
\[
 E\le v_p(2^u+W)
 \ll_p h(W)\left(\log\max(3,u/h(W))\right)^2,\quad
 h(W)=\max(1,\log W).
\]
For \(W=1\) use the ordinary LTE bound \(O_p(\log u)\). Thus if \(u=O(E)\), even the normalized prefix \(W\) has effective logarithmic height \(\gg_p E\), rather than only the full odd coefficient \(C\). In the small-prefix regime \(E/h(W)\to\infty\), one has \(u\ge h(W)\exp(c_p\sqrt{E/h(W)})\). For each fixed \(W>1\), the ordinary Yu bound further improves this to \(u\ge\exp(c_{p,W}E)\).

## An exact top-down binary gap condition

Congruence of the affine equation gives \(2^D\mid B+1\). Write the top-down prefix terms in \(B/R\) as \(M_0=1,M_1,\ldots,M_t\) in order, where each next term multiplies by the next spine multiplier. Before the term \(M_j\), the partial numerator \(R\sum_{i<j}M_i+1\) is a positive multiple of \(2^{v_2(M_j)}\), since all omitted terms are divisible by that power. Its size is at most \(2R M_{j-1}\), using the geometric ratio implicit in \(m_i\ge2\) and keeping the added 1. Thus each spine exponent satisfies
\[
 2^{k_i}\le2R\prod_{j>i}C_j .
\]
For \(i=0\), use the congruence with \(2^D\) and the full prefix. In a pure spine with \(R\) bounded each edge's binary cost is bounded; \(R=1\) forces every \(k_i=1\). This is a prefix constraint independent of the Subspace estimate.

## The t=1 Sophie side packet for p=5

Assume \(a=2m\), \(m\) odd, and the unique negative-mod-3 simple prime is nonseed. Then the dyadic seed has direct 5-valuation one, and its coprime Sophie factors are
\[
 L_\pm(m)=2^m+1\pm2^{(m+1)/2}.
\]
The seed factor 5 is in the negative-mod-3 Sophie factor, which requires \(m\equiv1,3\bmod8\). The simple seed root of the escaping spine lies in one Sophie factor, and all roots in the other factor are off-spine. In particular \(R\ge L_{\rm opp}(m)\asymp2^{a/2}\), so their binary cost alone is at least \(a/2-O(1)\).

The opposite factor has fixed 5-charge \(w\) after passage to a subsequence, since it cannot contain the escaping supply and all other suppliers are bounded. Its simple abundance tends to the lane
\(\beta=5^w/2^{\lfloor w\log_2 5\rfloor}\) if \(w>0\); for \(w=0\) the plus sign gives limit 2 and the minus sign limit 1. Neither a charge-free opposite plus factor nor a uniform pure 3-free gain near \(5/4\) is possible by the pure and \(5/4\) gaps. If a charge-one packet contains the unique negative simple \(r\), it also contains its child 3 and already has gain \(>4/3\), so cannot reach \(5/4\). The charge-free opposite minus factor has \(m\equiv1\bmod8\) because the untouched positive factor is minus only in this class. Its pure chain is ruled out by the composite-ladder argument of q3-t1-aurifeuille.md, which uses only this residue class, not primality of \(m\). Thus an opposite Sophie packet needs at least one fixed simple supplier of 5.

Since the abundance of a finite odd-prime simple support has odd denominator, a genuinely dyadic lane with \(w>0\) forces infinite persistent simple support in that packet. More generally the plus packet approaches its limiting lane strictly from below and cannot contain a finite entire limiting support, as that support alone would already contribute the lane.

An infinite unary prime ancestry \(q_{j+1}=2^{k_j}q_j-1\) cannot have a rational abundance limit, even with unbounded \(k_j\). After stripping a fixed rational prefix, the reciprocal index is
\[
 q_0-\sum_{j\ge1}2^{-(k_1+\cdots+k_j)}.
\]
If rational, the binary digit pattern is eventually periodic. The exceptional representation as a terminating expansion followed by all ones also gives periodic gaps. Therefore the \(k_j\) are eventually periodic. Iterating one whole period is an affine map with slope a power of two, invertible modulo the starting prime. Some iterate then returns to zero modulo the starting prime, yet gives a strictly larger prime, a contradiction. If the persistent support has finitely many Mersenne leaves and bounded dirty suppliers, it has only finitely many branching vertices. Its dyadic lane therefore needs at least two infinite unary components unless there are infinitely many Mersenne leaves. Products of multiple irrational chain limits are not resolved by this argument.

References: [Bugeaud, B-prime, Theorem 1.1](https://arxiv.org/pdf/2209.00275); Schlickewei's p-adic Subspace Theorem is also the form used in zero-defect-smooth-coefficient-finiteness.md. The neutral minus ladder and 5/4 gap are in results/cyclotomic/q3-t1-aurifeuille.md.
