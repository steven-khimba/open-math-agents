# Finite closure certificates for odd dyadic exponents

Let \(c\) be a fixed odd powerful number, let \(R\) be its prime support, and put \(U=\prod_{p\in R}(1+p^{e_p})\), where \(p^{e_p}\) is the corresponding component of \(c\). A completion at \(a\) is a finite set \(S\) of odd primes outside \(R\) with

\[
(2^a+1)U\prod_{q\in S}(q+1)=2^{a+1}c\prod_{q\in S}q.
\]

## The forced layer

For an odd positive integer \(d\), start with the prime factors, with multiplicity, of the odd part of \((2^d+1)U\). Expand every reached odd prime \(q\) outside \(R\) by adding the odd prime factors of \(q+1\), once per distinct \(q\). Stop at primes in \(R\). Expansion terminates because each odd factor of \(q+1\) is smaller than \(q\). Write \(S_0\) for the expanded primes.

If \(a/d\) is an odd positive integer, \(2^d+1\) divides \(2^a+1\). Every completion at \(a\) must therefore contain \(S_0\). A demand above one for a prime outside \(R\), or above \(e_p\) for \(p\in R\), excludes every such completion. In the rest of the argument assume all demands fit those capacities. Define \(B\) and \(\delta_p\) by

\[
B=v_2\left((2^d+1)U\prod_{q\in S_0}(q+1)\right),\qquad
\delta_p=e_p-v_p\left((2^d+1)U\prod_{q\in S_0}(q+1)\right),
\qquad
K=\prod_{p\in R}p^{\delta_p}.
\]

Every prime in \(S_0\) has demand exactly one. Thus none can divide \(q+1\) for any fresh simple prime \(q\in D=S\setminus S_0\). Taking the odd part of the forced-layer product gives \(c\prod_{q\in S_0}q/K\). The exact balance for \(S\) now gives

\[
\prod_{q\in D}(1+1/q)
=\frac{T}{1+2^{-a}},
\qquad
T=K(2^d+1)2^{1-B}.
\]

For odd \(d\), the seed \(2^d+1\) already contains \(3\), so \(3\notin D\). Each \(p\in R\) can be supplied by fresh simple primes only \(\delta_p\) times, counting valuations.

## The forest bound

Direct an edge from \(q\) to \(r\) when \(q,r\in D\) and \(r\mid q+1\). Each target has at most one supplier. Keep one outgoing edge at every vertex with children. The result partitions \(D\) into chains ending at exactly the original leaves. A leaf has \(L+1\) supported on \(2\) and \(R\). If its odd part is one, \(L\) is a Mersenne prime. Otherwise, assign the leaf to any repeated prime dividing \(L+1\). At most \(\delta_p\) leaves can be assigned to \(p\).

Along the chain starting at leaf \(L\) in the increasing direction, the \(i\)-th prime is at least \(2^i(L-1)+1\). The abundance of the whole chain is at most \((L+1)/(L-1)\) by telescoping the products on this lower sequence. Also every fresh \(q\) satisfies \(q>1/(T-1)\) if \(T>1\), since its individual factor is at most the full fresh abundance, which is strictly below \(T\). These observations give a finite upper envelope from the available Mersenne leaves and the first allowed leaves for each deficit. If \(T\le1\), the exact fresh ratio is impossible.

For an explicit general envelope when \(T>1\), let \(Y=\max(5,\lfloor 1/(T-1)\rfloor+1)\) and let \(k\ge3\) be the least odd integer with \(2^k-1\ge Y\). The \(j\)-th distinct leaf assigned to \(p\) is at least \(\max(Y,2jp-1)\). Bounding the Mersenne leaves by every odd index starting at \(k\) gives

\[
\prod_{q\in D}(1+1/q)
\le
\frac{1}{1-(4/3)2^{1-k}}
\prod_{p\in R}\prod_{j=1}^{\delta_p}
\left(1+\frac{2}{\max(Y,2jp-1)-1}\right).
\]

The right side may be sharpened by removing unavailable Mersenne leaves and using the first eligible primes for each repeated deficit. If the bound is below \(T/(1+2^{-3d})\), no proper odd multiple of \(d\) completes.

## Saturation excludes proper odd multiples

Assume \(K=1\) and \(d\ge3\) odd. If \(B\le d\), the residual ratio is at least \(2\) for every \(a\ge d\). All leaves are Mersenne primes other than \(3\), and their combined chain contribution is at most \(16/11\). To see this, the leaf \(7\) contributes at most \(4/3\), and the product over odd Mersenne indices \(m\ge5\) is at most

\[
\prod_{m=5,7,\ldots}(1-2^{1-m})^{-1}
\le (1-\sum_{m=5,7,\ldots}2^{1-m})^{-1}=12/11.
\]

If \(B\ge d+2\), the residual ratio is below one. Thus \(B=d+1\) and the forced layer completes \(d\). For a proper odd multiple \(a\ge3d\), each fresh prime exceeds \(2^d\), since the ratio is below \(1+2^{-d}\). Its Mersenne leaf index is therefore odd and at least \(d+2\). The same chains give

\[
\sum_{q\in D}\frac1{q-1}\le
2\sum_{m=d+2,d+4,\ldots}\frac1{2^m-2}
\le \frac{32}{45}\,2^{-d}.
\]

The last step uses \(2^m-2\ge(15/16)2^m\) for \(m\ge5\). On the other hand, the exact canceled quotient gives

\[
1-\prod_{q\in D}\frac{q}{q+1}
=2^{-d}\frac{1-2^{d-a}}{1+2^{-d}}
\ge \frac78\,2^{-d}.
\]

The left side is at most \(\sum_{q\in D}1/(q+1)\), contradicting the chain bound. This proves the antichain property used in [Left to Solve sibling note #816325](https://lefttosolve.com/api/desk/board?problem=Erdos1052.erdos_1052.R2.H2&since=0), with the extra observation that the saturated test resolves the binary ledger before a completion at \(d\) has been established.

## Four cores excluded for every odd exponent

For each \(c=3^e7^f\) with \(e,f\in\{3,4\}\), take \(d=1\). The seed is \(3\), and the prime factorizations used in the forced layer are

| Source | Successor factorization |
|---|---|
| \(3^3\) | \(28=2^2\cdot7\) |
| \(3^4\) | \(82=2\cdot41\) |
| \(7^3\) | \(344=2^3\cdot43\) |
| \(7^4\) | \(2402=2\cdot1201\) |
| \(41\) | \(42=2\cdot3\cdot7\) |
| \(1201\) | \(1202=2\cdot601\) |
| \(601\) | \(602=2\cdot7\cdot43\) |
| \(43\) | \(44=2^2\cdot11\) |
| \(11\) | \(12=2^2\cdot3\) |

In all four cases, \(B=9\), \(\delta_3=1\), and \(\delta_7=2\). Thus \(T=441/256\), and any completion at an odd \(a\ge5\) requires fresh abundance at least \(147/88\).

Each Mersenne leaf is at least \(31\), because \(3\) and \(7\) are repeated bases. Their combined chain bound is \(12/11\). The other leaves have odd parts supported on \(3,7\), with at most one total copy of \(3\) and two total copies of \(7\).

1. If there is no leaf feeding \(3\), or it is not \(5\), its optional chain contributes at most \(12/11\). Indeed, \(11\) is in the old layer, and \(17+1\) uses two copies of \(3\). Any admissible other leaf feeding \(3\) is at least \(23\). Assign all other non-Mersenne leaves to \(7\). The two possible leaves feeding \(7\) are distinct and at least \(13,27\), respectively. The total is at most \((12/11)^2(7/6)(14/13)=2352/1573\).
2. If the leaf feeding \(3\) is \(5\), its chain contributes at most \((6/5)(20/18)=4/3\). The next prime after \(5\) on this chain must be at least \(19\). Its successor is divisible by \(5\), and the only smaller pure candidate \(9\) is composite. Additional odd factors give a larger bound. There are no further copies of \(3\) available. If there is no \(13\)-leaf, the other leaves are at least \(97\), since their successors are \(2^j\cdot7\) or \(2^j\cdot7^2\), and \(27,55,111\) are composite. The total is at most \((12/11)(4/3)(98/96)^2=2401/1584\).
3. If both \(5\) and \(13\) are leaves, the next prime after \(13\) on its chain is at least \(103\). The smaller pure candidates \(25,51\) are composite, and any extra odd divisor in its successor raises the candidate to at least \(129\). A second \(7\)-leaf must be at least \(223\), since it cannot use \(7^2\), and \(27,55,111\) are composite. The total is at most \((12/11)(4/3)(14/13)(104/102)(224/222)=100352/62271\).

All three bounds are strictly below \(147/88\). At \(a=1\) and \(a=3\), the forced layers have positive repeated deficits. There is no extra seed factor after those exact layers, so no additional simple prime can occur. Indeed, any nonempty unreached simple set would have to supply its own primes, but the product of the odd parts of its successors is strictly less than the product of those primes. Hence neither layer completes. All odd exponents are excluded for these four cores.
