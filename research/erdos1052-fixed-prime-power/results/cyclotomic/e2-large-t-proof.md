# Bounding the two-adic valuation of the exponent for square cores

Write the balance for a fixed odd prime-power core \(q^e\) as

\[
 2^{a+1}q^e\prod_{p\in S}p=(2^a+1)(q^e+1)\prod_{p\in S}(p+1),
 \qquad \rho(S)=\frac{2}{(1+2^{-a})(1+q^{-e})},
\]

where \(S\) is the squarefree ordinary prime set. Each ordinary prime has exactly one supplier. A supplier is one of the two seeds or a shift \(p+1\). An upward path moves from an ordinary prime to the larger prime supplying it, if one exists. Shared ancestors may be counted twice for upper bounds. The abundance along a path starting at \(p\) is at most \(1+2/(p-1)\), by the telescoping comparison with \(1+2^i(p-1)\).

Let \(a=2^tm\), with \(m\) odd, and \(X=2^{2^t}\). Suppose \(t\ge1\), \(q\ne3\), and \(q\nmid X+1\). The ordinary seed factor \(X+1\) is \(2\bmod3\) and so contains a prime \(r\equiv2\bmod3\). The shift \(r+1\) is the unique supplier of ordinary 3. Thus there are no other ordinary primes \(2\bmod3\). Also \(r\ge2^{t+1}+1\), since 2 has order \(2^{t+1}\) modulo \(r\). Removing \(3,r\) leaves a path cover by Mersenne starts \(2^k-1\) with odd \(k\ge3\) and starts at primes whose shift has a factor \(q\). There are at most \(e\) such charged starts. Removing the two vertices does not block the cover. The only possible upward parent of 3 was the removed seed prime \(r\). For \(q\equiv2\bmod3\) and odd \(e\), the core seed already supplies 3 and the branch is immediately impossible.

## Uncharged Mersenne starting paths

Assume \(q\ge7\). For any upward step from a prime \(p\) in the remaining forest, if the only odd factor is \(p\) then the multiplier in the successor plus one is a power \(2^b\) with \(b\) odd, by reduction modulo 3. If there is any other odd factor, the multiplier is at least 14, whether that factor is ordinary or is \(q\). These bounds hold even for paths meeting charged starts later.

* From 7, the first candidate is 13, with any alternative at least 55. After 13, the candidate 25 is composite and the next step reaches at least 103. The cap is \((8/7)(14/13)(1+2/102)=64/51\), including the smaller alternative.
* From 31, the first candidate is 61, with any alternative at least 247. After 61, the candidate 121 is composite. Allow 487 or the next candidate at least 853, the latter bound including mixed multipliers. After 487, the candidate 973 is composite and the next step reaches at least 3895. Taking the maximum over the alternatives gives \((32/31)(62/61)(488/487)(1+2/3894)=2048/1947\).
* From 127, 253 and 1015 are composite. Allow a pure successor at least 4063 or a mixed successor at least 1777, giving cap \((128/127)(1+2/1776)=112/111\).
* Higher Mersenne starts have odd exponents at least 13 since exponent 9 is composite and \(2^{11}-1=23\cdot89\). Their reciprocal sum is at most \(8/(3\cdot8190)\) and their product is therefore at most \(12285/12281\).

The aggregate cap is \(B=6679429120/5013362101\). A charged start is at least \(2q-1\), and hence contributes no more than \(q/(q-1)\). For \(q\equiv2\bmod3\) it is at least \(4q-1\), because for odd positive \(v_q(p+1)\) the power of 2 must be even, and for even positive \(v_q(p+1)\) the odd factor is already at least \(q^2\). Its cap improves to \(1+1/(2q-1)\).

It follows that for each fixed \(q\ge7\), an unbounded sequence of \(t\) values would satisfy

\[
 2\le\frac43 B \left(1+\frac{1}{q-1}\right)^e(1+q^{-e}).
\]

Indeed at finite \(t\) the right-hand side is multiplied by \((1+1/r)(1+2^{-a})\), which tends uniformly to 1 as \(t\) grows. The omitted case \(q\mid X+1\) occurs for at most one \(t\) by the order of 2 modulo \(q\). The improved charge cap above can replace \(q/(q-1)\) in the bound.

## Consequence for \(e=2\)

For \(q\ge19\), the upper bound is at most its value at \(q=19\), which is \(2417953341440/1218246990543<2\). For \(q=17\) and \(q=11\), the improved caps from \(q\equiv2\bmod3\) give respectively \(30992551116800/16378653983967<2\) and \(266086645760/135360776727<2\). For \(q=13\), a charged start cannot be 25, and the next possible pure start is at least 103 while a mixed start is at least 181. The upper bound is then \(4274834636800/2301133204359<2\). For \(q=7\), remove Mersenne path 7 since 7 is the core prime, giving \(5218304000/2654132877<2\).

These inequalities imply \(t\le6\) except possibly the single \(t\) with \(q\mid X+1\), for every \(q\ge7\) at \(e=2\). Indeed at \(t\ge7\), \((1+1/r)(1+2^{-a})\le(1+1/257)(1+2^{-128})\), and the bound even after multiplication is still below 2. For the residual core \(q=5,e=2\), Hargrave's two independently implemented gap certificates already show \(a\le43\). The core 9 is excluded in H2.

## Independent exclusion for \(e=2,q=5,m>1\) in large \(t\)

This also describes a general two-packet route. Suppose \(X\ge q^2\), \(q\nmid 2^a+1\), and \(m>1\). Every squarefree packet charges in this range. The charge budget 2 forces \(m=\ell^h\), with one charge each in the \(d=1\) and \(d=\ell\) packets and a neutral core seed \(q^2+1\). Put \(R=q/2^{\lfloor\log_2q\rfloor}\). Since each packet's abundance is in \([1,2)\), and the normalized size of either seed differs from 1 by at most \(1/X\), the only possible common dyadic lane is \(R\). To see the adjacent-lane exclusions, put \(K=\lfloor\log_2q\rfloor\) and use \(X>2q\): \((R/2)(1+1/X)<1\) because \(R/2\le1-2^{-(K+1)}\), and \(2R/(1+1/X)>2\) because \(R\ge1+2^{-K}\).

The first packet contains 3 and has abundance \(R/(1+1/X)\), so \(R>4/3\). This immediately excludes \(q=5\) because \(R=5/4\). It also independently excludes every other core in this subbranch: the \(d=\ell\) packet has strictly larger abundance than \(R\), but it has no ordinary 3 and only one charge, giving the upper bound \(B(1+1/(q-1))\). The accompanying trial-division and exact-arithmetic replay checks all prime candidates \(q<1323\) satisfying \(4/3<R\le B(1+1/(q-1))\). The list is \(11,43,683\), and all larger \(q\) fail the inequality. The core closure for 43 already repeats 5 in \(43^2+1\). For 683, the seed has 5 and 46649, and the shift of 46649 supplies 5 twice. For 11 the neutral core has 31 and 61, so the \(d=\ell\) packet cannot use path 31. Using \(43\) as the least possible charged start yields upper bound \(B\cdot(1947/2048)\cdot(22/21)=10250240/7724749<4/3\).
