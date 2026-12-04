# Large primitive factors and the residual branch budget

Write \(\log\) for the natural logarithm. All constants in the asymptotic statements below are independent of the prime source base \(p\).

## Uniform input from Stewart

Apply [Stewart, *On divisors of Lucas and Lehmer numbers*, Theorems 1.1 and 1.2](https://doi.org/10.1007/s11511-013-0105-y) with \((\alpha,\beta)=(p,1)\) and \((a,b)=(p,1)\), respectively. In Theorem 1.1, \((p+1)^2\) and \(p\) are nonzero coprime integers, \(p\) is not a root of unity, \(\omega(p)=1\), and the field is \(\mathbb Q\), with discriminant 1. In Theorem 1.2 the threshold for the divisor prime depends only on \(\omega(p)=1\). Thus there are absolute effective thresholds in both applications. For large \(h\) the greatest prime divisor of \(\Phi_h(p)\) exceeds
\[
 h\exp\!\left(\frac{\log h}{104\log\log h}\right).
\]
For every sufficiently large prime \(r\ne p\) and every integer \(h\ge2\),
\[
 v_r(p^h-1)<r\exp\!\left(-\frac{\log r}{52\log\log r}\right)\log p+v_r(h).
\]
The published statements are on pages 293–294 of the journal article. The author's [preprint](https://arxiv.org/abs/1008.1274) numbers them Theorems 1 and 2, respectively.

## Size and imprimitive valuation of a layer

For \(x\ge2\), Möbius inversion gives the following identities and uniform bounds.
\[
 \begin{aligned}
 \log\Phi_h(x)&=\varphi(h)\log x+
     \sum_{d\mid h}\mu(h/d)\log(1-x^{-d}),\\
 \left|\log\Phi_h(x)-\varphi(h)\log x\right|
 &\le 2\sum_{d\ge1}x^{-d}\le 4/x,\\
 \left|\frac{d}{dx}\log\Phi_h(x)-\frac{\varphi(h)}{x}\right|
 &\le 2\sum_{d\ge1}d x^{-d-1}\le 8/x^2.
 \end{aligned}
\]

No prime divisor of \(\Phi_h(p)\) equals \(p\). For an odd prime \(r\ne p\), put \(d=\operatorname{ord}_r(p)\). If \(d\nmid h\) then \(v_r(\Phi_h(p))=0\). If \(h=d m\), apply odd-prime LTE to the Möbius product. This yields
\[
 v_r(\Phi_h(p))=
 \sum_{t\mid m}\mu(m/t)\bigl(v_r(p^d-1)+v_r(t)\bigr).
\]
For \(m=1\) this is the primitive case \(d=h\). For \(m>1\) the constant term vanishes. The convolution with \(v_r(t)\) equals 1 when \(m\) is a positive power of \(r\) and 0 otherwise. Indeed \(v_r(t)=\sum_{j\ge1}[r^j\mid t]\), and the sum of \(\mu(m/t)\) over \(t\mid m\) with \(r^j\mid t\) is \([m=r^j]\). Since \(d\mid r-1\), the sole possible odd imprimitive divisor is therefore the largest prime divisor of \(h\), and its valuation is one.

For odd \(p\), two-adic LTE says that \(v_2(p^k-1)\) depends only on \(v_2(k)\). In the Möbius sum this cancels if \(h\) has an odd factor greater than one. If \(h=2^j\) with \(j\ge2\), the only two contributing terms differ by one. Thus for \(h>2\) the factor 2 can only occur at a pure power-of-two index and then to valuation one. For \(p=2\) all layers have odd value. In particular the entire imprimitive contribution to \(\log\Phi_h(p)\) is at most \(\log h\) for \(h>2\). Every primitive prime at such an index satisfies \(r\equiv1\pmod h\), so \(r>h\).

## Almost all layer mass lies above the index by a growing factor

For sufficiently large \(h\), define
\[
 L(h)=\exp\!\left(\frac{\log h}{120\log\log h}\right),
 \qquad Y(h)=hL(h),
 \qquad
 M_h(p)=\prod_{\substack{r>Y(h)\\ \operatorname{ord}_r(p)=h}}
 r^{v_r(\Phi_h(p))}.
\]
There is an absolute \(K>0\) such that, for every prime \(p\) and every sufficiently large \(h\),
\[
 \log M_h(p)\ge (1-\eta(h))\varphi(h)\log p,
 \qquad
 \eta(h)=K\log h\,\log\log h\,
 \exp\!\left(-\frac{\log h}{390\log\log h}\right)=o(1).
\]

To prove this, a primitive prime \(r\le Y(h)\) has the form \(1+jh\) with \(1\le j\le L(h)\). It satisfies \(r\nmid h\) and \(v_r(\Phi_h(p))\le v_r(p^h-1)\). The function \(x\mapsto\log x/\log\log x\) is increasing for \(x>e^e\), as the derivative has the sign of \(\log\log x-1\). Thus each coefficient \(\exp(-\log r/(52\log\log r))\) in Stewart's bound is at most \(\exp(-\log h/(52\log\log h))\). Multiplying by the progression count, the upper bound \(r\le hL(h)\), and \(\log r\le\log(hL(h))\), the logarithmic mass of these primitive primes is at most
\[
 hL(h)^2\log(hL(h))\log p
 \exp\!\left(-\frac{\log h}{52\log\log h}\right).
\]
Use the classical totient bound \(\varphi(h)\gg h/\log\log h\) and \(1/52-2/120=1/390\). The elementary imprimitive loss \(\log h\) and the uniform size error \(4/p\) are smaller than the displayed relative error for large \(h\). For the totient estimate, see [Rosser and Schoenfeld, *Approximate formulas for some functions of prime numbers*, Theorem 15](https://projecteuclid.org/journals/illinois-journal-of-mathematics/volume-6/issue-1/Approximate-formulas-for-some-functions-of-prime-numbers/10.1215/ijm/1255631807.full).

## Restricted overlap between two layers

Let \((p,h)\) and \((p',k)\) be two prime-base layers and set \(\ell=\operatorname{lcm}(h,k)\). Let \(G_{\le Y}\) collect their common primitive primes \(r\le Y\), each with exponent \(\min(v_r(\Phi_h(p)),v_r(\Phi_k(p')))\). Any such prime is \(1\pmod\ell\). In particular \(G_{\le Y}=1\) if \(Y\le\ell\). If \(Y>\ell\) and \(\ell\) is sufficiently large, then
\[
 \log G_{\le Y}\le
 \frac{Y^2}{\ell}\log Y\,
 \exp\!\left(-\frac{\log\ell}{52\log\log\ell}\right)
 \min(\log p,\log p').
\]
There are at most \(Y/\ell\) progression slots. For every prime in one, \(r>\ell\) gives \(v_r(h)=v_r(k)=0\), and the smaller of the two Stewart bounds applies. This also supplies an order-only screening rule for a repeated-recipient cap \(Y\). A pair can share a primitive prime only if \(\gcd(h,k)\ge hk/(Y-1)\) when \(Y>1\). The bound concerns direct overlap and does not limit two disjoint simple branches from paying the same repeated prime later.

## Exact residual branch budget

Let \(N\) be unitary perfect, with binary row \(2^a\) and odd rows \(p^{e_p}\). Let \(R\) be its nonempty set of repeated odd bases and \(P=\max R\). Follow the odd outputs of \(2^a+1\) through simple rows, stopping at repeated bases. Let \(D=\prod_{p\in R}p^{d_p}\) be their total payment into repeated bases. Define the outstanding repeated demand by \(E=\prod_{p\in R}p^{e_p-d_p}\). Write \(b\) for the dyadic cost of all residual odd rows, where the residual consists of the repeated rows and the simple rows outside the binary forest. Thus its simple-row dyadic cost is
\[
 b_{\mathrm{simple}}=b-\sum_{p\in R}v_2(p^{e_p}+1).
\]

For each \(p\in R\), write \(e_p=2^{s_p}m_p\) with \(m_p\) odd. The factors \(\Phi_h(p)\) for \(h=2^{s_p+1}d\), \(d\mid m_p\), occur in \(p^{e_p}+1\). Take any nonempty finite set \(\mathcal L\) of those source-layer pairs with \(h\) sufficiently large and \(Y(h)\ge P\). Every prime in \(M_h(p)\) then exceeds \(P\), and hence is simple. Its valuation in the full unitary divisor sum is exactly one, so its exponent in \(M_h(p)\) is one. Its sole supplier is the repeated row \(p^{e_p}\). It cannot also appear as a root in another source or another selected layer of the same source. The same-source case also follows directly from distinct orders.

For each such root \(r\), follow all its simple descendants, stopping at repeated primes. Call that simple branch \(B_r\), its dyadic cost \(c_r\), and its product of payments into repeated bases \(T_r\). The branches are disjoint and lie outside the binary forest because every simple row has exactly one incoming unit and has a strictly decreasing simple successor path. In particular any common vertex would have a unique path of simple predecessors ending at two different roots. Valuation cancellation inside a branch gives the exact equality
\[
 r\prod_{q\in B_r}(q+1) = 2^{c_r}T_r\prod_{q\in B_r}q,
 \qquad
 \log_2 r=c_r+\log_2 T_r-\sum_{q\in B_r}\log_2(1+1/q).
\]
For any family of such branches, \(\sum_r c_r\le b_{\mathrm{simple}}\) and \(\prod_r T_r\mid E\) by the exact valuation budget at each repeated base. This gives
\[
 \begin{aligned}
 \sum_{(p,h)\in\mathcal L}(1-\eta(h))\varphi(h)\log_2 p
 &\le \sum_{(p,h)\in\mathcal L}\log_2 M_h(p)\\
 &\le b-\sum_{p\in R}v_2(p^{e_p}+1)+\log_2 E
       -\sum_r\sum_{q\in B_r}\log_2(1+1/q).
 \end{aligned}
\]
For large enough \(h\) each selected layer gives a nonempty family of roots, so dropping the last term gives a strict upper bound. The threshold is uniform in the source prime and the error depends only on the layer index. Successor layers with \(Y(h)<P\) are outside this argument, and \(\log_2 E\) remains in the upper bound.
