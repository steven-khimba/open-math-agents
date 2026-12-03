# Fermat root products of small-gap neutral arms

Let \(r\) be a prime divisor of \(2^{2^t}+1\), with \(t\ge2\), in the binary forest for \(q=3\). Assume \(r\) has charge \(J\ge1\). Choose some immediate ordinary children of \(r\), and write \(D\) for the product of the other children. A downward edge on a neutral unary arm has the form
\[
p'=(p+1)/2^g
\]
where \(p'\) is the only ordinary child of \(p\) and \(g=v_2(p+1)\).

Suppose that from each chosen child there are \(\max(N,11)+7\) successive edges of this form with all labels greater than 13 and with \(g\in\{1,3\}\). Then each chosen child is 1 or 7 modulo \(2^N\), with the choice specified by its initial edge pattern. If \(k\) counts the arms with proxy 7 and \(L=\min(t+1,N)\), then
\[
3^J D\,7^k\equiv 1\pmod{2^L},
\qquad 2^L<3^J D\,7^k.
\tag{1}
\]
Arbitrarily many arms with proxy 1 are allowed.

In particular, at \(D=1\) and \(L\ge4\), (1) forces \(4\mid J\). For \(3^{11}\) and \(t\ge51\), the established total terminal charge is at most 3. Thus every charged Fermat root in this branch has some immediate ordinary child from which the prescribed high neutral unary progression fails within 18 edges. This conclusion allows arbitrary root degree. A low child or early leaf also causes failure of this progression. More generally, if \(D\) is known, (1) gives the finite restriction \(D\in 3^{-J}\{1,7\}\pmod{16}\) at \(L\ge4\). [Terminal charge bound for \(3^{11}\)](q3-charge-bounds.md)

## The arm residues

Discard the final edge as a guard. At every remaining endpoint an outgoing neutral unary edge to a prime greater than 13 was given. The endpoint is consequently neither 0 nor \(-1\) modulo 5 or 7. The exclusion of \(-1\) follows directly from the edge equation and the high successor, regardless of where 5 and 7 occur in the forest.

The possible downward steps modulo 5 are
\[
1\xrightarrow{1}1,\qquad
2\xrightarrow{3}1,\qquad
3\xrightarrow{1}2,\qquad
3\xrightarrow{3}3.
\]
Consecutive steps with \(g=3\) increment the residue by 1 modulo 7. The allowed classes modulo 7 are 1 through 5, so a stretch of such steps between retained endpoints has at most four edges.

The chosen child therefore lies above a unit-shift stretch of length at least \(\max(N,11)\). Its prefix consists of zero edges, a single gap-3 edge, or \(h\) gap-3 edges followed by the two edges with gaps \(1,3\), where \(0\le h\le4\).

For a unit-shift stretch beginning at \(x\), the label after \(j\) downward unit edges is \(1+2^{-j}(x-1)\) modulo 13. The order of 2 modulo 13 is 12, as \(2^6\equiv-1\) and \(2^4\equiv3\). If \(x\not\equiv1\pmod{13}\), among the 12 labels starting at \(x\) some label would be divisible by 13. Thus \(x\equiv1\pmod{13}\). In the third prefix case, reversing its final two edges would give a label congruent to \(2(8\cdot1-1)-1=13\pmod{13}\), impossible. Only the first two prefix cases survive.

The upward unit-shift map is \(p\mapsto2p-1\), so a unit-shift stretch of length \(N\) gives a label congruent to 1 modulo \(2^N\) at its top. A preceding downward gap-3 edge is reversed by \(x\mapsto8x-1\), giving proxy 7. The proxy refers to this initial edge pattern, even at small values of \(N\) where two proxies could coincide modulo \(2^N\).

## The root congruence and the quantitative bounds

The order of 2 modulo \(r\) is exactly \(2^{t+1}\), since \(2^{2^t}\equiv-1\pmod r\). This forces \(r\equiv1\pmod8\) for \(t\ge2\), hence 2 is a quadratic residue modulo \(r\). Euler's criterion shows \(2^{t+1}\mid(r-1)/2\). Thus \((r+1)/2\equiv1\pmod{2^{t+1}}\) and \(v_2(r+1)=1\). The forest relation gives
\[
(r+1)/2=3^J D\prod_i p_i.
\]
The proxy product \(U=3^J D\,7^k\) is consequently 1 modulo \(2^L\). Since \(U\ge3\), we have \(2^L\le U-1<U\).

When \(D=1\), reduction modulo 8 forces both \(J\) and \(k\) even, because 3 and 7 generate distinct subgroups of order 2 there. Modulo 16, \(7^k\equiv1\) for even \(k\), and the order of 3 is 4. Thus \(4\mid J\).

If all the primes in \(D\) belong to a fixed finite set \(\mathcal S_0\) and \(J\le J_{\max}\), a stronger inequality follows:
\[
L\ll_{\mathcal S_0,J_{\max}}\log(2+k).
\tag{2}
\]
Indeed \(U\) is supported on \(\mathcal S=\mathcal S_0\cup\{3,7\}\). Labels in the forest are distinct, so \(D\) is squarefree and the exponents in \(U\) are \(O_{\mathcal S,J_{\max}}(1+k)\). Apply the fixed-base bound for p-adic linear forms to \(U^2-1\) with bases \(p^2\equiv1\pmod8\) for \(p\in\mathcal S\). The valuation of \(U-1\) is at most the valuation of \(U^2-1\), which is at most a fixed constant times the logarithm of the maximum exponent (with the exponent bound taken at least 3). In particular, with bounded charge and fixed passive support, subexponentially many proxy-7 arms cannot sustain \(N\gg t\). [Kunrui Yu, p-adic logarithmic forms and group varieties II](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/en/publishing-house/journals-and-series/acta-arithmetica/all/89/4/110761/p-adic-logarithmic-forms-and-group-varieties-ii)

For arbitrary passive product \(D\), introduce \(D^2\) as one extra rational base with exponent 1 (omit it if \(D=1\)). Its logarithmic height factor is \(O(1+\log D)\), and the estimate multiplies the height factors by the logarithm of the maximum exponent. This gives
\[
L\ll(1+\log D)\log(2+k+J).
\tag{3}
\]
In particular, for bounded charge it suffices to have \((1+\log D)\log(2+k)=o(t)\) with \(N\gg t\). The valuation estimate is also written explicitly as Lemma 3.1 in the linked application. [Bérczes, Hajdu, Luca and Pink, Additive Diophantine Equations with Binary Recurrences, S-Units and Several Factorials](https://link.springer.com/article/10.1007/s00025-023-01871-0)

## A growing cutoff for the other children

The passive product in (1) and (3) can sometimes be bounded even when the passive branches themselves are unrestricted. Suppose that all immediate children at most \(Y\) are put in \(D\), that every child above \(Y\) is chosen, and that the total charge budget of the forest is at most \(E\). Charge-free leaves below any passive child are Mersenne primes, of the form \(2^b-1\le Y\) with \(b\) prime. Every passive branch has at least one leaf, its labels decrease strictly downward, and the passive branches are disjoint. Since there are at most \(E\) charged leaves, this gives
\[
\log D\le
\bigl(E+\pi(\lfloor\log_2(Y+1)\rfloor)\bigr)\log Y.
\]
For example, with bounded \(E\) and fixed-degree polynomial growth of the number of chosen children in \(t\), take a cutoff with \(\log Y=o(\sqrt{t/\log(2+t)})\). If \(N\gg t\), (3) excludes the possibility that all the children above the cutoff have the prescribed neutral unary arms. The trivial bound \(\pi(x)\le x\) gives this particular cutoff. The displayed prime-counting bound can give a larger one.

## A finite alphabet of alternative gaps

Let \(\mathcal G\) be a fixed finite nonempty set of integers \(g\equiv3\pmod4\) with a common odd divisor \(d>1\). The method applies to the alphabet \(\{1\}\cup\mathcal G\). Fix an odd prime \(\lambda\mid 2^d-1\) and require all the labels to be above \(\max(13,\lambda)\). Every downward \(\mathcal G\)-step increments the residue modulo \(\lambda\), since \(2^g\equiv1\pmod{\lambda}\) for each \(g\in\mathcal G\). A consecutive block of such steps has at most \(\lambda-2\) edges, since all its endpoints are nonzero modulo \(\lambda\). The modulo-5 transition table is unchanged after allowing any label in \(\mathcal G\) where it formerly had 3. An arm of \(N+\lambda+1\) edges, including the final guard, thus has a unit stretch of length at least \(N\), preceded by one of a fixed finite set of words.

The possible prefixes are empty, a single letter from \(\mathcal G\), or at most \(\lambda-2\) letters from \(\mathcal G\) followed by \(1,g\) with \(g\in\mathcal G\). The proxies are the corresponding reverse maps \(x\mapsto2^g x-1\) evaluated on 1. They form a fixed finite set of positive odd integers. If \(M\) is their maximum, the elementary inequality reads \(2^L<3^J D\,M^k\) with \(k\) counting nonunit proxies. Enlarge the fixed support in (2) and (3) by the prime divisors of the proxies. For \(\mathcal G=\{3\}\), modulo 13 gives the extra reduction to \(\{1,7\}\) proved above. A single fixed nonunit gap \(g\equiv3\pmod4\) is covered by taking \(d=g\).

## An unbounded gap alphabet in one congruence class

For shifts in \(\{1\}\cup\{g\ge3:g\equiv3\pmod{12}\}\) the same 18-edge test holds for all arms, with the proxy for a single initial nonunit edge now \(2^g-1\). There is no bound required on the size of \(g\). In fact every such nonunit gap gives translation by 1 modulo 7, so the same four-loop bound applies. It also satisfies \(2^g\equiv8\pmod{13}\). After 11 unit steps the initial modulo-13 residue of their block is again 1. The preceding block \(1,g\), if present, would reverse to 13 modulo 13, which leaves only a single nonunit prefix or an empty prefix. As above, \(N\ge4\) gives an arithmetic restriction modulo 16.

At \(D=1\), let \(k_3\) and \(k_+\) count arms with a single initial gap 3 and arms with a single initial gap \(g\ge15\), respectively. Their respective proxies modulo 16 are 7 and 15, so
\[
3^J 7^{k_3}15^{k_+}\equiv1\pmod{16}.
\]
It follows that \(J\) is even and that \(k_3\equiv k_+\equiv J/2\pmod2\). In particular, for \(3^{11}\) and \(t\ge51\) the only possible charge is \(J=2\), requiring an odd number of arms of each proxy type. If the nonunit alphabet omits either 3 or the larger gaps, \(D=1\) is impossible at those heights. With 22 edges per arm one can take \(N=15\). All \(g\ge15\) then give proxy \(-1\) modulo \(2^{15}\). In the \(J=2\) case parity gives \(9(-7)^{k_3}\equiv1\pmod{2^{15}}\). The order of \(-7\) is \(2^{12}\) modulo \(2^{15}\), by the usual valuation formula \(v_2((-7)^{2^m}-1)=m+3\). Direct modular exponentiation gives \(9(-7)^{1689}\equiv1\pmod{2^{15}}\), so \(k_3\equiv1689\pmod{4096}\). Thus this branch requires at least 1689 children whose first shift is 3, in addition to at least one with a larger first shift. This extension uses only the congruence and does not apply the fixed-base logarithmic estimate to an infinite alphabet.

The late q3 reduction and the earlier local residue table are in [q3-high-dyadic-purity.md](q3-high-dyadic-purity.md) and [local-multiplier-terminal-geometry.md](local-multiplier-terminal-geometry.md). Larger alphabets without the common-divisor condition and early side attachments need further control. The general estimate (3) loses strength when the passive product is large.
