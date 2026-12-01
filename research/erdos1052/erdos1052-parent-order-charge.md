# Incoming charge from small-base parents

Let \(n\) be unitary perfect, \(a=v_2(n)\), and let \(x\) be a simple odd prime component. Its full incoming valuation is one, so it has a unique immediate supplying component \(b^e\). This includes \(b=2,e=a\) for direct binary supply. The estimates below only count immediate suppliers. All logarithms are natural.

## A split by multiplicative order

Let \(\mathcal P\) be any set of parent pairs \((b,e)\) from this solution, with \(H\ge3\) and \(D\ge1\). The charge of simple \(x\ge H\) with parent in \(\mathcal P\) is at most
\[
 O\left(
 \frac{1}{H\log H}\sum_{(b,e)\in\mathcal P}
       \log(b+1)\!\!\sum_{\substack{d\mid e,\ d\le D\\ e/d\ \mathrm{odd}}}
                            \varphi(2d)
 +(1+\log\log(3+a))^2 \sum_{(b,e)\in\mathcal P}
                \sum_{\substack{d\mid e\\d>D}}\frac1d
 +\frac{a+1}{a^2}
 \right).
\]
In particular the first term is at most \(O(D^2\sum_{\mathcal P}\log(b+1)/(H\log H))\).

For each assigned \(x\), write \(\operatorname{ord}_x(b)=2d\). Then \(d\mid e\), \(e/d\) is odd, and \(x\equiv1\bmod 2d\). A prime with order exactly \(2d\) belongs to \(\Phi_{2d}(b)\), since it cannot divide \(b^j-1\) at any proper divisor \(j\) of \(2d\). The distinct such receiving primes of one parent and order therefore have product at most \(|\Phi_{2d}(b)|\le(b+1)^{\varphi(2d)}\). This bound uses only their distinct prime values. For \(x\ge H\), the charge \(1/(x+1)\) is at most \(\log x/(H\log H)\), giving the low-order term by multiplicative packing.

For high orders, use the [Montgomery–Vaughan Brun–Titchmarsh bound](https://doi.org/10.1112/S0025579300004708). For \(Q\ge2\), the progression \(1\bmod Q\) has at most one integer in \(Q<x\le2Q\), apart from the inadmissible value \(1\) below this interval. In each following dyadic block \(2^jQ<x\le2^{j+1}Q\), the count divided by \(2^jQ\) is \(O(1/((j+1)\varphi(Q)))\). Summing the blocks to \(a^2\) bounds the reciprocal charge there by \(O((1+\log\log(3+a))/\varphi(Q))\). If \(Q>a^2\) the progression contributes nothing through \(a^2\). For \(Q\le a^2\), one has \(Q/\varphi(Q)\ll 1+\log\log(3+a)\). Indeed the Euler factors at primes through \(\log(3Q)\) give this bound by Mertens' estimate. There are at most \(\log Q/\log\log(3Q)\) larger prime divisors, whose Euler factors have bounded product. Applying this with \(Q=2d\) gives the high-order term. The dyadic valuation balance gives at most \(a+1\) simple odd rows in all, so their charge beyond \(a^2\) is at most \((a+1)/a^2\), without another sum over parents.

## Quantitative consequences for slow-growing parents

Fix \(\theta>0\), \(L>0\), and \(0<\alpha<1\) with \(L\alpha<1\). Among \(x\ge a^\theta\), the simple rows immediately supplied by parents with
\[
 b\le a^\beta,\qquad e\le\exp((\log a)^L),\qquad
 0<\beta<\frac{\alpha\theta}{2+\alpha}
\]
have charge tending to zero uniformly as \(a\to\infty\). In particular this holds with any fixed polylogarithmic bound \(b\le(\log a)^B\), for each fixed \(B>0\). The binary origin also has vanishing direct charge above \(a^\theta\), since \(b=2,e=a\) satisfy these bounds with \(L=1\).

For the high-order sum, the divisor Rankin estimate is
\[
 \sum_{\substack{d\mid e\\d>D}}\frac1d
 \le D^{-\alpha}\prod_{p\mid e}(1-p^{-(1-\alpha)})^{-1}.
\]
It follows from \(1\le(d/D)^\alpha\) on the tail, then extending each \(p\)-power sum to infinity. To bound the product, its logarithm is \(O_\alpha(\sum_{p\mid e}p^{\alpha-1})\). Put \(U=\log(3e)\). The primes at most \(U\) contribute \(O_\alpha(U^\alpha)\) by summing over all integers. There are at most \(\log e/\log U\) larger distinct prime divisors, each contributing at most \(U^{\alpha-1}\), which gives the same order. Hence the product is at most \(\exp(O_\alpha((\log(3e))^\alpha))\), or \(a^{o(1)}\) under the exponent bound.

Choose \(\gamma\) with
\[
 \frac\beta\alpha<\gamma<\frac{\theta-\beta}{2}
\]
and use \(D=a^\gamma\) in the order split. The sum of \(\log(b+1)\) through \(a^\beta\) over prime bases is \(O(a^\beta)\) by Chebyshev's bound. There are at most \(O(a^\beta)\) bases as well. The low-order term tends to zero because \(2\gamma+\beta<\theta\), and the high-order term does so because \(\alpha\gamma>\beta\).

### A larger exponent range for polylogarithmic bases

For each fixed \(\theta,B>0\) there is a constant \(c=c(\theta,B)>0\) for which the charge still tends to zero uniformly for \(x\ge a^\theta\) whose immediate parent satisfies
\[
 b\le(\log a)^B,\qquad e\le E=\exp(a^{c/\log\log a}).
\]
In the Rankin estimate use \(s=\max(2,\log\log(3E))\), \(\alpha=1/s\), and \(U=\log(3E)\). For \(p\le U\) we have \(p^\alpha\le\exp(1)\), so the small-prime sum in the logarithm of the product is \(O(1+\log\log U)\) by Mertens' estimate. The constant in \(-\log(1-p^{-1+\alpha})\ll p^{-1+\alpha}\) is absolute since \(\alpha\le1/2\). Larger primes dividing \(e\) number at most \(\log E/\log U\) and each contributes \(O(1/U)\). Thus the Euler product is \(O(s^C)\), with \(C\) absolute. Taking \(D=a^{\theta/4}\) gives a factor \(\exp(-(\theta/4)\log a/s)\). Since \(s\le2c\log a/\log\log a\) for sufficiently large \(a\), this is at most \((\log a)^{-\theta/(8c)}\). Choose \(c\) small enough to beat \(s^C\), the number of bases through \((\log a)^B\), and the progression loss. The low-order term again tends to zero directly.

## Charge of receivers of high dyadic phases

Independently of the parent base or its size, the combined charge of simple children of parents with \(v_2(e)\ge s\) is
\[
 O\left(\frac{1+\log\log(3+a)}{2^s}+\frac1a\right).
\]
Indeed all these simple primes are \(1\bmod2^{s+1}\) by the order condition, so the progression bound applies once to their union, with \(\varphi(2^{s+1})=2^s\). The tail beyond \(a^2\) uses the same dyadic row budget. This gives vanishing charge whenever \(2^s/(1+\log\log(3+a))\) tends to infinity, without any restriction on sharing a parent.

A nonvanishing charge of simple rows at scales \(x\ge a^\theta\) therefore cannot come entirely from direct binary supply, from parents in the stated moderate-base and exponent range, or from very high incoming exponent phases. [The packed-parent partial-balance model](erdos1052-height-gap-model.md#two-cost-one-parents-suffice-for-the-named-repair) has a large-base parent of phase one and is compatible with these restrictions. The full balance must still rule out such large-base or unusually large-exponent supply.
