# Outside funding in a high forest under a power-of-two donor

Let \(p^e\) be an odd prime-power row in a unitary perfect number, with \(e=2^t\), \(t\ge4\). Retain any nonempty collection of returning simple vertices below its simple roots, together with the ancestors of those vertices. Select some or all of each retained return valuation, and let \(H\) be their total and \(b=e-H\). Assume every retained simple base is \(1\bmod 2e\). The topology, number of roots, and number of selected vertices are unrestricted.

Write \(N\) for the retained count, \(P\) for the product of its roots, \(C=(p^e+1)/P\), and \(\mathcal A=\prod_v(1+x_v^{-1})\) for the retained abundance. Each retained successor has dyadic cost one. Thus its multiplier after retaining children and selected returns is \(2u_v\) with \(u_v\) odd. Put \(U=\prod_vu_v\) and \(A=2^N U\). Cancellation gives \(\mathcal A=Ap^H/P\), and hence

\[
 CA=p^b(1+p^{-e})\mathcal A,\qquad 0<D:=CA-p^b,\qquad CA<2p^b.
\]

The strict upper bound is the abundance of the retained forest together with the original row, which omits the binary row. Since \(C\) is even, \(A<p^b\), so \(N<b\log_2p\) and \(U<p^b/2^N\).

Every \((x_v+1)/2\) and every retained child is \(1\bmod e\). Their product identity gives \(U p^H\equiv1\pmod e\). Since Euler's totient of \(e=2^t\) divides \(e\), the odd base \(p\) satisfies \(p^e\equiv1\pmod e\). Consequently

\[
 U\equiv p^b\pmod e.
\]

Let \(E'=\min(e,2^{N+1})\). This divides both \(e\) and \(CA\), so \(E'\mid D+U\) and \(D+U\ge E'\).

## Uniform outside-funding lower bound

If \(b\log_2p\ge2t\), the bound below already holds. Otherwise \(N<2t\). The [ranked return inequality](erdos1052-return-forest-congruence.md), applied to the selected valuations, gives

\[
 e\le2^N\bigl(b+\log_p(2(N+1))\bigr).
\]

Indeed the number of positive selected sites is at most \(N\), and the ranked error is at most \(\log_p(2(N+1))\). As \(b\log_2p<2t\) and \(p\ge3\), the parenthesis is at most \(4t\) for \(t\ge4\). Hence \(2^N\ge e/(4t)\) and \(E'\ge e/(2t)\).

The distinct retained bases in increasing order are at least \(1+2e j\). Thus \(\log\mathcal A\le H_N/(2e)\), where \(H_N\le1+\log N\). Together with \(p^{-e}\le1/e\) and \(N<2t\), this yields

\[
 \log((1+p^{-e})\mathcal A)\le(3+\log N)/(2e)<1/2.
\]

Use \(e^x-1\le2x\) for \(0\le x\le1/2\) and \(3+\log N\le2t\), obtaining \(D\le2t p^b/e\). Also \(U<p^b/2^N\le4t p^b/e\). The lower bound on \(D+U\) now gives

\[
 p^b\ge\frac{e^2}{12t^2},\qquad b\log_2p\ge2t-2\log_2t-\log_2 12.
\]

If \(C/2>1\), every odd prime factor of \(C/2\) has multiplicative order \(2e\) for base \(p\), since \(e\) is a power of two. Hence \(C>4e\), and \(CA<2p^b\) with \(A\ge2^N\) strengthens the bound in this case to \(p^b>e^2/(2t)\).

## Low omitted payments

Let \(L\) be the subproduct of \(U\) consisting of odd prime factors at bases outside the class \(1\bmod 2e\), counted with multiplicity. These are precisely the low odd payments in the retained multipliers; they may include additional unselected returns. Every other factor of \(U\) is \(1\bmod e\). Therefore

\[
 p^b\equiv L\pmod e,\qquad E'\mid D+L.
\]

If \(L=1\), the order of \(p\) modulo \(2^t\) divides \(b\), so by LTE

\[
 b\ge2^{\max(0,t-v_2(p^2-1)+1)}.
\]

More generally, if \(L=p^h\), then \(h<b\) since \(L\le U<p^b\), and the same bound applies to \(b-h\). If the prime base \(p\) and support of \(L\) are both fixed, [Kunrui Yu's nonzero 2-adic logarithmic form bound](https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf) gives \(t=O_{p,\mathrm{supp}(L)}(\log(b+2))\): apply it to \(p^b/L-1\), which is nonzero and has valuation at least \(t\), while every exponent in \(L\) is \(O_p(b)\) by \(L<p^b\). Thus outside valuations grow at least as a positive power of \(e\) under this fixed-support assumption. The elementary quadratic-in-\(e\) bound on the product \(p^b\) above requires neither fixed support nor a fixed base.

## If some retained bases are low

Keep the same quantities, except write \(k\) for the total dyadic cost and \(A=2^kU\). Let \(S\) be the product of the odd successors of low retained rows and \(T\) the product of low nonroot retained bases. Here low means different from \(1\bmod 2e\). Reduction of the retained successor product modulo \(e\) gives \(TUp^{e-b}\equiv S\pmod e\), because the high odd successors and high retained bases are all 1 modulo \(e\). Hence \(TU\equiv p^b S\pmod e\). The positive integer \(SD+TU\) is divisible by \(E'=\min(e,2^{k+1})\), since \(E'\mid CA\). Combining \(E'\le SD+TU\) with \(U<p^b/2^k\) gives
\[
 p^b>\frac{E'}{S((1+p^{-e})\mathcal A-1)+T/2^k}.
\]
Thus low rows affect the estimate through their successor product and their contribution to abundance, even when the same branch and return counts are retained.
