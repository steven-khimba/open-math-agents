# Reverse heights of simple prime rows

In a unitary perfect number, a simple odd prime \(x\) has exactly one immediate supplier \(w\), counting the binary component as a possible supplier. This follows from the full incoming valuation at \(x\) being one. Write \(w+1=kx\). If the supplier is an odd prime then \(k\) is even and \(w=kx-1>x\).

Let \(K_Z\ge1\) be a cutoff for each dyadic block \(Z\le x<2Z\), with \(K_Z\le\log Z\) and
\[
 \sum_{Z=2^m}\frac{K_Z}{(\log Z)^2}<\infty .
\]
Then the total charge \(1/(x+1)\) of the simple rows in these blocks with \(w+1\le K_Zx\) has a uniformly vanishing tail. For instance one can take
\[
 K_Z=\frac{\log Z}
       {\log\log Z\,(\log\log\log Z)^{1+\varepsilon}}
 \qquad(\varepsilon>0)
\]
for sufficiently large \(Z\). This is a restriction on the actual incoming supplier of a charged row, independent of how its outgoing valuation is allocated.

## Uniform upper-bound sieve and the coefficient average

Here is the quadratic sieve calculation for the prime forms. Let \(b\) be fixed, and sieve an interval of length \(Z\) by excluding \(\nu(p)\) residues at each admitted prime \(p\), with \(1\le\nu(p)\le b<p\). For squarefree moduli supported on the admitted primes, the Chinese remainder theorem gives the density \(g(d)=\prod_{p\mid d}\nu(p)/p\) and the counting error at most \(\nu(d)=\prod_{p\mid d}\nu(p)\). Put \(z=Z^{1/8}\) and use the [quadratic upper-bound weights](erdos1052-rough-terminal-sieve.md#a-uniform-sieve-estimate) on squarefree \(d\le z\). Their main term is \(Z/G(z)\), where
\[
 G(z)=\sum_d \prod_{p\mid d}\frac{\nu(p)}{p-\nu(p)} .
\]
The bound \(|g(d)\lambda_d|\le1\) for the weights makes the total error \(O(z^4)\). Indeed
\(\nu([d,e])/(g(d)g(e))=de/\nu((d,e))\le de\).

For completeness, take \(R=z^\gamma\) with \(\gamma>0\) a sufficiently small constant depending only on \(b\). The unrestricted product over admitted primes up to \(R\) corresponds, after normalizing its squarefree-product weights, to including each prime independently with probability \(\nu(p)/p\). The expected log of the resulting product is at most \(b\sum_{p\le R}\log p/p=O_b(\log R)\). Choose \(\gamma\) so at least half the total product weight belongs to integers at most \(z\), by Markov's inequality. It follows that
\[
 G(z)\ge\frac12\prod_{p\le R,\ p\ \mathrm{admitted}}(1-\nu(p)/p)^{-1}.
\]
When \(\nu(p)=b\) except at a set of bad primes, the product over the good model is \(\gg_b(\log Z)^b\), by comparison with the \(b\)-th power of the Mertens product. The reciprocal penalty at a bad prime is \((p-\nu(p))/(p-b)\) if all admitted primes satisfy \(p>b\).

For the two forms \(x,kx-1\), take all odd primes as admitted. There are two forbidden residues at \(p\nmid k\) and one at \(p\mid k\). Thus the number of prime pairs in the block with fixed \(k\) is
\[
 O\left(\frac{Z}{(\log Z)^2}F(k)+Z^{1/2}\right),
 \qquad
 F(k)=\prod_{\substack{p\mid k\\p>2}}\left(1+\frac1{p-2}\right).
\]
The bound is uniform in \(k\). Expanding the squarefree divisor product gives
\[
 \sum_{k\le K}F(k)
 \le K\prod_{p>2}\left(1+\frac1{p(p-2)}\right)=O(K).
\]
The infinite product converges absolutely. Therefore the prime-supplier cases in the block contribute charge \(O(K_Z/(\log Z)^2+K_ZZ^{-1/2})\).

If \(w\) is a repeated prime power or the binary component, then \(w\le2ZK_Z\). There are \(O(\sqrt{ZK_Z}\log(2ZK_Z))\) prime powers of exponent at least two in this range, by summing the trivial base bound for each exponent. Every such supplier has at most \(\log(2ZK_Z)/\log Z\) distinct prime factors of \(w+1\) above \(Z\), which is bounded for \(K_Z\le\log Z\). The binary component with exponent one cannot supply a prime at these heights. The contribution of these remaining cases is \(O((1+\log Z)^2/\sqrt Z)\), giving the stated summability.

## Longer incoming chains and repeated suppliers

Fix \(h\ge1\). Suppose \(x\) has \(h\) successive prime suppliers. Write \(x_0=x\), \(x_i=k_ix_{i-1}-1\), and \(A_i=\prod_{j\le i}k_j\), with \(A_0=1\). Then \(x_i=A_ix-B_i\), where \(B_i/A_i=\sum_{j\le i}1/A_j\). The ratios are strictly increasing from \(0\) and less than \(1\). Thus the \(h+1\) forms have pairwise nonzero determinants.

For a fixed multiplier tuple with \(A_h\le K\), use the same sieve with \(b=h+1\), admitting only primes above \(2b\). Outside the prime factors of the coefficients and determinants the forms have exactly \(b\) distinct roots. The product of these coefficients and the absolute determinants is an integer \(\Delta\le K^{O_h(1)}\). If a form has a common prime divisor of its coefficient and constant, it cannot be prime in the range of interest, since this divisor is at most \(K\) and the form's values exceed \(Z\). Otherwise the bad-prime penalty is bounded by
\[
 \prod_{p\mid\Delta,\ p>2b}\left(1+\frac{O_h(1)}p\right)
 \ll_h (1+\log(2K))^{O_h(1)}.
\]
To see this last bound, split at \(U=\max(3,\log(2\Delta))\). The sum \(1/p\) over \(p\le U\) is bounded by \(1+\log U\) using all integers. The sum over \(p>U\) dividing \(\Delta\) is \(O(1)\), since there are at most \(\log\Delta/\log 2\) distinct prime divisors. There are at most \(K(1+\log K)^{h-1}\) ordered multiplier tuples, by summing \(K/(k_1\cdots k_{h-1})\) over \(k_i\le K\). Thus for any fixed \(0<\varepsilon<h\), these \(h\)-step chains with
\[
 A_h\le(\log Z)^{h-\varepsilon}
\]
have summable block charge. The main term is bounded by \((\log Z)^{-1-\varepsilon}\) times a fixed power of \(1+\log\log Z\), and summing the sieve errors contributes a polylogarithmic factor times \(Z^{-1/2}\). The product cutoff is equivalent up to a bounded factor to a cutoff on the ratio \(x_h/x\), since \(A_h(x-1)<x_h\le A_h x\).

For two steps the average penalty can be sharpened. With multipliers \(k,l\), the forms are \(x,kx-1,klx-l-1\), and the bad primes divide \(kl(l+1)\). Their penalty is at most \(f(k)f(l)f(l+1)\), with \(f(n)=\prod_{p\mid n,\ p>6}(1+C/p)\) for an absolute \(C\). The first and second moments of \(f\) over integers are bounded on average by the same squarefree-divisor expansion used for \(F\). Hence Cauchy–Schwarz bounds the sum of \(f(l)f(l+1)\) over \(l\le T\) by \(O(T)\). Partial summation gives
\[
 \sum_{kl\le K} f(k)f(l)f(l+1)
 \ll K\sum_{l\le K}\frac{f(l)f(l+1)}l
 \ll K(1+\log K).
\]
The two-step prime chains therefore have vanishing charge tail under the sharper condition \(\sum_{Z=2^m} K_Z(1+\log K_Z)/(\log Z)^3<\infty\), for \(K_Z\le(\log Z)^2\).

A repeated immediate supplier has a stronger elementary lower height. For any fixed integer \(J\ge2\) and \(0<\eta<J-1\), the simple rows with supplier \(w\) of exponent at least \(J\) and \(w+1\le x^{J-\eta}\) have vanishing charge. In the block, only \(O_J(Z^{1-\eta/J}\log Z)\) prime powers of exponent at least \(J\) are available. Each has at most \(J+1\) possible receiving primes \(x\) in the block, by multiplying distinct factors above \(Z\). The block charge is \(O_J(Z^{-\eta/J}\log Z)\).

## Charge when the supplier has few other odd factors

Fix \(0\le\beta<1\). Restrict to simple rows \(x>H\) whose immediate supplier \(w\) satisfies \(\operatorname{odd}(w+1)\le x(\log x)^\beta\), where \(\operatorname{odd}\) denotes the odd part. Choose \(\beta<\gamma<1\). Except on charge \(o_H(1)\), uniformly in the solution, the one-step estimate above gives \(w+1>x(\log x)^\gamma\), up to a constant from using dyadic blocks. Hence
\[
 v_2(w+1)\gg_\beta\log\log H
\]
on the remaining rows. Their suppliers are distinct. If a single supplier served two of these primes \(x\le y\), its odd part would be at least \(xy\), contradicting \(y\ge x>(\log x)^\beta\) for large \(H\). The binary supplier has zero dyadic cost and so cannot occur on the remaining rows.

Since the sum of all odd suppliers' dyadic costs is \(a+1\), where \(a=v_2(n)\), the charge in this class is at most
\[
 o_H(1)+O_\beta\!\left(\frac{a+1}{H\log\log H}\right).
\]
In particular it vanishes for \(H=a/\sqrt{\log\log a}\) as \(a\to\infty\). The case \(\beta=0\) includes all suppliers whose odd part is exactly the receiving prime.

## The finite-depth obstruction

The [near-saturated partial-balance model](erdos1052-height-gap-model.md#the-full-abundance-can-approach-two-from-below) can be extended to any prescribed finite reverse depth. For each newly named auxiliary prime \(y\) whose incoming column has not been filled, choose a further prime \(z\equiv y-1\bmod y^2\), with \(z\equiv1\bmod4\) and with \(z\equiv1\) modulo the other named odd bases. Chinese remaindering and [Dirichlet's theorem](https://doi.org/10.2307/1969454) give arbitrarily large such \(z\). Choose \(z\) greater than every earlier row's successor, so it has no earlier supplier, and avoid it in all later unrelated padding steps. Its successor then supplies exactly one unit at \(y\), and the balances at the preceding named columns are preserved. Repeating this construction finitely many times yields actual chains with arbitrarily large successive quotients and arbitrarily small additional charge. Choose the binary exponent and finish the dyadic budget after these steps, as in the partial model. The same positive selected charge and arbitrary closeness to abundance 2 from below can be retained.

Thus the charge estimates exclude short incoming jumps even at fixed finite reverse depths. They do not bound how far such chains may have to be continued before the full valuation equations close them.
