# Large primitive roots in fixed-height cyclotomic packets

Fix the repeated odd prime \(q\) and fix \(t=v_2(a)\ne1\). If a primitive root has a bounded ordinary subtree, then its logarithm is sublinear in the logarithm of its primitive packet in each of the following situations.

1. Fix odd \(b\) and let primes \(\ell\to\infty\) with \(b\ell\mid a/2^t\). Take a primitive root of \(\Phi_{2^{t+1}b\ell}(2)\).
2. Fix odd prime \(r\) and let \(h\to\infty\) with \(r^h\mid a/2^t\). Take a primitive root of \(\Phi_{2^{t+1}r^h}(2)\).

There is no bound on the charge. The proof uses the same successive exceptional-torus argument as for [the Aurifeuillean packets at height one](r1-primitive-subtree-irreducibility.md). The change is the following binomial irreducibility test.

## Fixed label and an escaping prime

Put \(x=2^{2^t}\) and use as seed polynomial \(H(X)=\Phi_{2b}(X)\), where the actual seed coordinate is \(X=x^\ell\). For \(\ell\nmid b\) the quotient \(H(x^\ell)/H(x)\) is the growing primitive packet. Choose a connected exceptional torus translate through an actual point. A monomial parametrization puts the seed coordinate in the form

\[
 X=2^{e_0}T_1^u,\qquad e_0=2^t\ell_0,
\]

where \(u>0\). Since \(T_1\) is a rational S-unit at actual points, \(u\mid 2^t(\ell-\ell_0)\). In particular no odd prime divisor of \(u\) can divide \(e_0\) along an escaping sequence of prime \(\ell\): that would force the same prime to divide every \(\ell\).

For a root \(V\) of \(H(2^{e_0}T_1^u)\), write \(V^u=2^{-e_0}\zeta\), where \(\zeta\) is a primitive \(2b\)-th root of unity. The field \(K=\mathbb Q(\zeta)=\mathbb Q(\zeta_b)\) is unramified at 2 since \(b\) is odd. At a prime above 2 the right side has normalized valuation \(-e_0\). This rules out being a \(\lambda\)-th power in \(K\) for any odd prime \(\lambda\mid u\). If \(2\mid u\) and \(t=0\), the same valuation rules out a square. If \(t\ge2\), a square would give a square root of \(\zeta\) in \(K\), since \(2^{-e_0}\) is already a square. Such a square root has order \(4b\) and generates a cyclotomic extension of twice the degree. Finally, if \(4\mid u\), a number of the form \(-4z^4\) has valuation 2 modulo 4 above 2. That is incompatible with \(v_2(e_0)=t\ne1\). Capelli's binomial criterion now gives \([K(V):K]=u\). Since \(V^u\) generates \(K\) over \(\mathbb Q\), the restricted polynomial is irreducible over \(\mathbb Q\). [Capelli's composition and binomial irreducibility theorems](https://doi.org/10.4153/CMB-1964-042-9)

The fixed factors to strip after evaluating this polynomial are exactly \(C=H(x)>1\), with their multiplicities. Indeed \(H(x^\ell)/H(x)=\Phi_{2b\ell}(x)\) for \(\ell\nmid 2b\). Every prime divisor of this quotient has order \(2^{t+1}b\ell\) for 2, once \(\ell\) is sufficiently large. To verify the last assertion, the quotient divides \((x^{b\ell}+1)/(x^b+1)\). For any divisor prime \(p\ne\ell\), lifting the exponent means it cannot divide \(x^b+1\). Also \(p=\ell\) cannot divide the numerator for large \(\ell\), since reducing modulo \(\ell\) would force \(\ell\mid x^b+1\). If a fixed prime dividing \(b\) divides the numerator, then for large \(\ell\) the prime \(\ell\) is coprime to the order of \(x\) modulo that fixed prime, so the fixed prime also divides \(x^b+1\), which is already excluded. Thus the divisor prime does not divide \(2b\ell\) for large \(\ell\), and the roots of \(Z^{2b\ell}-1\) are simple modulo it. Its cyclotomic factor detects the exact order \(2b\ell\) of \(x\). Since \(x=2^{2^t}\), the order of 2 is \(2^{t+1}b\ell\).

## Fixed odd prime and growing valuation

Use \(H(X)=\Phi_{2r}(X)\) and \(X=2^{2^t r^{h-1}}\). This evaluates to \(\Phi_{2^{t+1}r^h}(2)\). In monomial coordinates through an actual point of exponent \(h_0\), the fixed intercept is \(e_0=2^t r^{h_0-1}\), and \(u\mid 2^t(r^{h-1}-r^{h_0-1})\). The proof above applies with \(b=r\) except possibly at the odd prime \(r\mid u\). In that case \(r\mid e_0\), since for \(h>h_0\) the difference has exactly \(r\)-valuation \(h_0-1\). Thus an \(r\)-th root of \(2^{-e_0}\zeta_{2r}\) in \(\mathbb Q(\zeta_{2r})\) would give an \(r\)-th root of \(\zeta_{2r}\) there. Such a root has order \(2r^2\), so it generates a larger cyclotomic field. This rules out the last possible Capelli exception, and the restricted polynomial is irreducible again.

Here there is no fixed analog of \(H(x)\) to strip. A prime divisor is primitive except possibly \(r\), but reducing the numerator \(2^{2^t r^h}+1\) modulo \(r\) gives \(2^{2^t}+1\). If \(r\nmid2^{2^t}+1\) it is absent. Otherwise lifting the exponent gives exactly one factor \(r\) in the cyclotomic quotient. Set \(C=1\) or \(r\) accordingly. The remaining roots have exact order \(2^{t+1}r^h\), by the same separation of cyclotomic factors modulo primes away from the order.

## Consequence for bounded ordinary subtrees

Use the polynomial of a fixed ordinary subtree as in the [Aurifeuillean argument](r1-primitive-subtree-irreducibility.md). Its height and the seed coordinate height have the order stated in the theorem. On any exceptional torus containing an escaping subsequence, a common factor forces the entire irreducible restricted seed polynomial to divide the restricted subtree polynomial. Clear its quotient's fixed coefficient denominators. Every growing primitive divisor eventually avoids these denominators and the fixed primes 2 and \(q\). Localized evaluation then forces the prime root to equal the whole stripped seed.

The leading seed term is a pure power of 2. The same minimal-subblock S-unit argument as in the Aurifeuillean case fixes the ratio of the product of ordinary shifts to that leading term. Taking limits in the bounded subtree then forces its fixed ordinary part to be empty and gives the exact equality \(1=C2^Bq^J\), with \(J\ge0\) and \(B\) an integer. This is impossible whenever \(C>1\). If \(C=1\) in the prime-power case, it forces \(J=0\) and \(B=0\). Here \(H(X)=\Phi_{2r}(X)=(X^r+1)/(X+1)\), so the proposed neutral gain has

\[
 \log\rho=\log(1+X^{-1})-\log(1+X^{-r})
 =X^{-1}-\tfrac12X^{-2}+O(X^{-3}).
\]

The following second-order argument excludes this for bounded subtrees.

## A second-order restriction for bounded neutral forests

Let \(V\) tend to infinity through powers of 2. Suppose a neutral ordinary forest had boundedly many vertices and gain satisfying

\[
 \log\rho = C_1 V^{-1}+C_2 V^{-2}+O(V^{-3}),\qquad C_1>0,\ C_2\le0.
\]

Every ordinary prime is at least a fixed positive multiple of \(V\) because its gain alone is bounded by the whole gain. After passing to a subsequence, each prime vertex either has bounded ratio to \(V\) or has ratio tending to infinity. A vertex of bounded ratio cannot have two ordinary children, since both would be at least a fixed positive multiple of \(V\). Nor can it have an escaping-ratio child. Each bounded-ratio leaf is a Mersenne prime with exponent at a bounded distance from \(\log_2V\), because its shift is a pure power of 2. The binary valuation of a bounded-ratio unary vertex is also bounded since its child is comparable to \(V\). After fixing all these exposed valuations, the bounded-ratio vertices all have form \(p=2^kV-c\) with fixed integer \(k\) and positive integer \(c\). This follows by composing \(p=2^b p_{\mathrm{child}}-1\).

Their log-gain terms are therefore

\[
 \log(1+1/p)=2^{-k}V^{-1}+(c-\tfrac12)2^{-2k}V^{-2}+O(V^{-3}).
\]

The sum of their first-order coefficients must equal \(C_1\), because every escaping-ratio term is \(o(V^{-1})\) and only boundedly many vertices occur. At least one bounded-ratio vertex is present, and all their second-order coefficients are positive. Their partial gain already exceeds the whole proposed gain for large \(V\), a contradiction.

Thus coprimality persists on every exceptional translate containing an escaping sequence in both situations. Reapply the S-unit gcd estimate through these translates until dimension zero, as for the Aurifeuillean roots. [Levin and Wang, Theorem 1.12(a)](https://arxiv.org/abs/1903.03876)

## The growing prime-power packet at height one

The same conclusion holds when \(t=1\) and the valuation of an odd prime \(r\) grows. Put \(n=r^{h-1}\), \(Y=2^{(n-1)/2}\), and let \(\tau\) be a primitive \(r\)-th root of unity. Define the two integer polynomials

\[
 G_\sigma(Y)=\operatorname{Norm}_{\mathbb Q(\tau)/\mathbb Q}
              (2Y^2+2\sigma\tau Y+\tau^2).
\]

Their product is \(\Phi_{2r}(4Y^4)=\Phi_{4r^h}(2)\) at the actual value of \(Y\). Indeed, pointwise multiplication of the two quadratics gives \(4Y^4+\tau^4\), and the conjugates of \(-\tau^4\) are exactly the primitive \(2r\)-th roots. The normalized \(G_-(Y)\) is strictly above 1 for large \(Y\), since

\[
 \frac{G_-(Y)}{2^{r-1}Y^{2(r-1)}}=1+Y^{-1}+O_r(Y^{-2}).
\]

The coefficient follows from \(\sum_{k=1}^{r-1}\tau^k=-1\). Thus a neutral gain of exactly the normalized reciprocal is impossible for this sign.

On an actual-point-centered torus let \(Y=2^{A_0}T_1^u\), where \(2A_0+1=r^{h_0-1}\). A reciprocal root \(V\) of \(G_\sigma(2^{A_0}T_1^u)\) has

\[
 V^u=2^{A_0}(-\sigma\pm i)/\tau',
\]

with \(\tau'\) primitive of order \(r\). Its fourth power recovers \(\tau'\), since 4 is invertible modulo \(r\), and then it recovers \(i\). Thus \(V^u\) generates \(K=\mathbb Q(\tau,i)\). At a prime of \(K\) over 2 the ramification index is 2, because the odd cyclotomic factor is unramified there. The normalized valuation of \(V^u\) is \(2A_0+1\), an odd power of \(r\). This rules out a square, every odd-prime power except a possible \(r\)-th power, and the \(-4K^4\) exception, since the valuation of \(-4\) is 4. If \(r\mid u\), the integral difference \((r^{h-1}-r^{h_0-1})/2\) divisible by \(u\) gives \(r\mid2A_0+1\) for \(h>h_0\). The coefficient \(2^{A_0}(-\sigma\pm i)\) is \((1+i)^{2A_0+1}\) times a fourth root of unity, hence an \(r\)-th power in \(K\). The remaining factor \((\tau')^{-1}\) cannot be an \(r\)-th power in \(K\), since that would introduce a primitive \(r^2\)-th root. Capelli proves degree \(u\) over \(K\), and hence irreducibility over \(\mathbb Q\).

Accordingly a common factor on any exceptional torus would force a prime root to equal the whole stripped \(G_\sigma(Y)\). The only possible bounded divisor to strip is the single exceptional factor \(r\), as above. If it occurs, \(1=r2^Bq^J\) is impossible. Otherwise \(J=B=0\) by the same S-unit and bounded-subtree gain argument, contradicting the strict positive normalization for \(\sigma=-1\). For \(\sigma=1\), expanding \(\log(1+\tau/Y+\tau^2/(2Y^2))\) in each factor gives \(\log\rho=Y^{-1}+O(Y^{-3})\): the quadratic terms vanish and \(\sum\tau=-1\). The second-order restriction excludes this sign as well. Thus every primitive root of either sign with bounded ordinary subtree has \(\log p=o(r^{h-1})\).
