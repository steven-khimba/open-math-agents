# A cross-base sieve for bounded two-adic exponent depth

Let \(\mathcal R\) be the repeated odd prime support, \(P=\min\mathcal R\), \(e_p=v_p(n)\), and \(k_p=v_2(e_p)\). For fixed \(k\ge0\), put
\[
 H_k=\sum_{\substack{p\in\mathcal R\\k_p=k}}\frac1p,\qquad
 J_k=\sum_{\substack{\ell\in\mathcal R\\\ell\equiv1\bmod2^{k+1}}}\frac1\ell,
 \qquad H=\sum_{p\in\mathcal R}\frac1p.
\]
There are constants depending only on \(k\) such that, uniformly in the unitary perfect number and all sufficiently large \(P\),
\[
 H_k\ll_k \frac{1+J_k}{\log P}\le O_k\!\left(\frac{1+H}{\log P}\right).
\]
In particular, for fixed \(K\), \(\sum_{k\le K}H_k\ll_K(1+H)/\log P\). The independent mixed-sieve necessity \(H\gg\log P\) for \(P\to\infty\) implies
\[
 \frac{\sum_{k\le K}H_k}{H}=O_K(1/\log P).
\]
Thus every fixed range of two-adic exponent valuations accounts for a vanishing fraction of the repeated-prime harmonic mass on an escaping sequence. The complementary high-depth mass is \((1-O_K(1/\log P))H\gg\log P\). In particular \(P\) cannot escape if every \(k_p\) is bounded by the same constant. This obstruction admits arbitrarily large odd parts of the exponents and arbitrarily many repeated bases.

## Collision and shell count

Fix \(k\) and count the chosen primes \(p\) having \(k_p=k\) in \([X,2X)\), where \(X\ge P\). For any odd nonrepeated prime \(\ell\), at most one chosen source can satisfy \(p^{2^k}\equiv-1\bmod\ell\), because \(e_p/2^k\) is odd, so each such source supplies the sole possible copy of \(\ell\) in the exact unitary equation. Remove the union of at most \(\pi(z)\) exceptional sources for all odd \(\ell\le z\), with \(z=X^{\delta_k}<X\). The others avoid zero modulo every odd \(\ell\le z\). At every nonrepeated \(\ell\equiv1\bmod2^{k+1}\) they additionally avoid the \(2^k\) roots of \(x^{2^k}+1\), which are exactly that many by cyclicity. They have no extra excluded residues at other \(\ell\).

Let \(\rho(\ell)\) be the resulting excluded-residue count. Always \(1\le\rho(\ell)<\ell\). By CRT the interval counting error for each squarefree \(d\) is at most \(\prod_{\ell\mid d}\rho(\ell)\). Use the Selberg upper bound sieve with level \(Y=X^{\varepsilon_k}\), whose main denominator is
\[
 J(Y)=\sum_{\substack{d\le Y\\d\mid\prod_{3\le\ell\le z}\ell}}
       \prod_{\ell\mid d}\frac{\rho(\ell)}{\ell-\rho(\ell)}.
\]
The usual error bound \(\sum_{d\le Y^2}3^{\omega(d)}\prod_{\ell\mid d}\rho(\ell)\)
is \(O_k(X^{1/4})\) upon choosing a sufficiently small fixed \(\varepsilon_k\), using \((3(1+2^k))^{\omega(d)}\le d^{\log_2(3(1+2^k))}\).

The unrestricted version of the denominator is \(\prod_{\ell\le z,\ \ell>2}(1-\rho(\ell)/\ell)^{-1}\). With divisor probability proportional to the summand, the mean \(\log d\) in the unrestricted sum is
\[
 \sum_{3\le\ell\le z}\frac{\rho(\ell)}\ell\log\ell
 \ll_k \log z
\]
by Chebyshev and partial summation. Choose a fixed \(\delta_k>0\) smaller than \(\varepsilon_k\) so that this is at most \(\tfrac12\log Y\) for large \(X\). Markov's inequality then retains at least half the unrestricted denominator. Thus the sifted count is
\[
 O_k\left(X\prod_{3\le\ell\le z}(1-\rho(\ell)/\ell)+X^{1/4}\right).
\]

Were all the extra residues kept, the product would be \(O_k(1/(\log z)^2)\) by Mertens' theorem in fixed progressions: the extra root count \(2^k\) times the progression density \(1/\varphi(2^{k+1})\) equals 1. At a repeated prime \(\ell\equiv1\bmod2^{k+1}\) removing the extra residues increases the product by
\[
 \frac{1-1/\ell}{1-(1+2^k)/\ell}
 =\exp(2^k/\ell+O_k(1/\ell^2)).
\]
The combined penalty is \(O_k(\exp(2^kJ_k))\) and separately \(O_k(\max(1,\log z/\log P))\), since even deleting all extra residues from \(P\) through \(z\) costs at most this much by the same progression Mertens estimate. No penalty is needed when \(z<P\). Include the at most \(\pi(z)\) exceptional sources, and divide by \(X\) to bound the reciprocal mass in the shell.

Write \(t=\log X\), \(t_0=\log P\). The shells with \(z<P\) sum to \(O_k(1/t_0)\), and the shells with \(z\ge P\) have bound
\[
 O_k\left(\min\left[\frac{\exp(2^kJ_k)}{t^2},\frac1{t_0t}\right]\right)
\]
plus a power-decaying error with summable shell reciprocals. Split at \(t=t_0\exp(2^kJ_k)\); the sum is \(O_k((1+J_k)/t_0)\) as claimed.

References: [Tao, Selberg upper-bound sieve, Theorem 30](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/), [Williams, Mertens' theorem for arithmetic progressions](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf). The independent mixed-sieve \(H\gg\log P\) is in mixed-sieve-repeat-scale.md.
