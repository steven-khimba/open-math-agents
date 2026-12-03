# A growing two-adic exponent depth on the harmonic mass

Use the notation of exponent-depth-sieve.md. Let \(P\) be the least repeated prime, \(T=\{p\in\mathcal R:d_p>p^C\}\) for fixed \(C>0\), \(H_T=\sum_{p\in T}1/p\), and
\[
  H_{T,k}=\sum_{\substack{p\in T\\v_2(e_p)=k}}\frac1p.
\]
The mixed-sieve necessity gives \(H_T\gg_C\log P\) when \(P\) escapes. The uniform estimate below gives, for \(Q=2^{K+1}\le\log P\),
\[
 \frac{\sum_{k\le K} H_{T,k}}{H_T}
    \ll_C \frac{Q(\log(2Q))^2}{\log P}.
\]
Thus for every fixed \(\eta>0\), almost all high-demand harmonic mass lies at depths exceeding
\[
 K(P)=\left\lfloor \log_2\log P-(2+\eta)\log_2\log\log P\right\rfloor.
\]
The low-depth fraction is \(O_C((\log\log P)^{-\eta})\). The same proof applies to the whole repeated harmonic mass, with only nonrepeat targets kept in the sieve. If we use only the ordinary Siegel–Walfisz theorem rather than Page's PNT at its larger effective modulus range, the result still holds with \(K=\lfloor\alpha\log_2\log P\rfloor\) for any fixed \(\alpha<1\).

## Uniform progression estimates

Set \(q=2^{k+1}\) and \(m=\varphi(q)=q/2\). Page's standard prime number theorem in arithmetic progressions with an exceptional term gives
\[
 \vartheta(x;q,1)=x/m+O(xe^{-c\sqrt{\log x}})
\]
uniformly for \(\log x\ge A(\log(2q))^2\), for large enough absolute \(A\). Indeed, all real characters of power-of-two modulus factor through modulus 8: the odd squares are exactly the units congruent to 1 mod 8, and a real character is trivial on all squares. Thus only the fixed primitive real conductors 4 and 8 could supply an exceptional character. Their real zeroes stay a fixed distance from 1, so no exceptional term is needed for sufficiently large \(x\). The usual difference between prime powers and primes is absorbed into the displayed error. Take \(A\) large enough to beat the factor \(m\).

Write \(y=\exp(A(\log(2q))^2)\). Partial summation gives, for \(v\ge u\ge y\),
\[
 \begin{aligned}
 m\!\!\sum_{\substack{u<\ell\le v\\\ell\equiv1\bmod q}}\frac1\ell
   &=\log(\log v/\log u)+O(1),\\
 m\!\!\sum_{\substack{u<\ell\le v\\\ell\equiv1\bmod q}}\frac{\log\ell}{\ell}
   &=\log(v/u)+O(1).
 \end{aligned}
\]
The uniformity follows directly from, for example,
\(m\int_u^\infty e^{-c\sqrt{\log t}}dt/t=O(1)\), with the \(\vartheta\) boundary terms handled in the same way. Below \(y\), sum over all integers \(1+jq\) to obtain the elementary bound
\[
 m\!\!\sum_{\substack{\ell\le y\\\ell\equiv1\bmod q}}
       \frac{\log\ell}{\ell}\ll(\log y)^2.
\]
For \(q\le\log P\) and fixed \(\delta>0\), these estimates apply with \(P\) and \(z=X^\delta\) once \(X\ge P\) is sufficiently large, and \((\log y)^2=o(\log z)\) uniformly.

## Uniform Selberg count and harmonic summation

Fix \(k\) with \(q\le\log P\) and count source primes \(p\in T\), \(v_2(e_p)=k\), in \([X,2X)\). Avoid \(0\bmod\ell\) for each odd \(\ell\le z\). At every \(\ell\notin T\) with \(\ell\equiv1\bmod q\), also avoid the \(m\) roots of \(x^{2^k}+1\). Each source taking such a root supplies at least one direct copy of \(\ell\), so there are at most \(d_\ell\le\ell^C\) exceptions at a moderate repeated target and at most one at a simple target. Thus before sifting we throw away \(O_C(z^{C+1})\) primes.

Choose the Selberg level \(Y=X^{1/32}\) and \(z=X^{\delta_C}\) for small positive fixed \(\delta_C\). The excluded residue count \(\rho(\ell)\) satisfies \(1\le\rho(\ell)<\ell\), so the CRT error for squarefree \(d\) is at most \(\prod_{\ell\mid d}\rho(\ell)\le d\). The Selberg error is bounded by
\[
 \sum_{d\le Y^2}\tau_3(d)d
 \ll Y^{2(2+\log_2 3)}=O(X^{1/4}),
\]
independently of \(q\). In the unrestricted Selberg denominator the mean \(\log d\) is \(\sum_{\ell\le z}(\rho(\ell)/\ell)\log\ell\). By the preceding bounds and ordinary Chebyshev this is \(O(\log z+(\log y)^2)\). Therefore a sufficiently small fixed \(\delta_C\) makes the mean at most \(\tfrac12\log Y\) and keeps the thrown-away \(O_C(z^{C+1})\) primes below \(O_C(X^{1/4})\). Markov's inequality retains half the full Euler-product denominator. The upper bound for sifted primes is \(O_C(X\prod(1-\rho(\ell)/\ell)+X^{1/4})\).

If all extra residues were kept, the first progression estimate with \(u=y\) gives the upper bound \((\log y)/(\log z)^2\) for the Euler product, keeping the ordinary prime sieve contribution even below \(y\). Removing the extra residues at a target \(\ell\in T,\ \ell\equiv1\bmod q\) costs
\[
 \frac{1-1/\ell}{1-(1+m)/\ell}
   =\exp(m/\ell+O(q^2/\ell^2)).
\]
The sum of error terms over \(\ell\ge P\) is \(O(q^2/P)=o(1)\), uniformly up to \(q=\log P\). Thus the combined cost is at most \(O(e^{mH_T})\), and by using all progression primes from \(P\) to \(z\) it is separately \(O(\max(1,\log z/\log P))\), since \(P\ge y\). For \(z<P\) there is no cost. Sum dyadic shell bounds after division by \(X\), using \(\tau=\log X\), splitting at \(\tau=\log P\,e^{mH_T}\). This yields
\[
 H_{T,k}\ll_C (\log(2q))^2\,\frac{1+qH_T}{\log P}.
\]
The error contributes a negligible geometric tail. Summing the powers of two up to \(Q\) gives the stated relative estimate.

For the simpler alternative using Siegel–Walfisz with a fixed exponent \(B\), change the cutoff to \(y=\exp(\max(2,q^{1/B}))\). The same proof replaces \((\log(2q))^2\) by \(q^{1/B}\), as long as \(q^{2/B}=o(\log P)\). For \(Q=(\log P)^\alpha\), select \(B\) so \(\alpha(1+1/B)<1\).

References: [Drappeau and Fiorilli, first moment of primes in arithmetic progressions, Page's estimate (1.4)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/tlm3.12030), [Tao, Selberg upper-bound sieve, Theorem 30](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/). The input \(H_T\gg_C\log P\) is in mixed-sieve-repeat-scale.md.
