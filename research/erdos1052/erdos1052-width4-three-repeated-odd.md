# Odd fixed exponents when the fixed row supplies the simple prime

In an unbounded four-row sequence with exactly three repeated rows, suppose the fixed row supplies the simple prime. Then the fixed exponent must eventually be prime and its successor must also supply one moving repeated base.

Use the notation of the [two-repeated proof](erdos1052-width4-two-repeated-odd.md), with rows \(a^m,p^e,q^f,r\) where \(r\) is simple and \(C=a+1=2^\lambda\). The [fixed-base theorem](erdos1052-width4-single-limit-base.md#the-exponent-of-the-fixed-base) permits at most two recipients for the fixed origin, with \(m\) prime or a prime square. The moving repeated bases must each supply the other, since \(r\) already has its supplier. Both moving repeated rows therefore have cost one. The simple row cannot supply \(a\) by reciprocity with the high fixed row. Write
\[
p^e+1=2a^b q^j,\qquad
q^f+1=2a^c p^k,\qquad
r+1=2^h p^u q^v.
\tag{1}
\]
Here \(j,k\ge1\). The two unique moving primitive recipients eventually satisfy \(\operatorname{ord}_q(p)=2e\) and \(\operatorname{ord}_p(q)=2f\).

## The simple row is the sole recipient

Here \(m\) is prime and \(r=(a^m+1)/C\), so \(C2^h p^u q^v=a^m+C+1\) and \(h=O_a(1+\log m)\) by the [2-adic logarithm bound](erdos1052-width4-two-repeated-odd.md). Put \(D=a^{m-b-c}p^{e-k-u}q^{f-j-v}\). The residual abundance identity becomes
\[
\frac{4C2^h}{D}
=(1+(C+1)/a^m)(1+p^{-e})(1+q^{-f}).
\]
Since \(D<4C2^h\), the difference from \(1\) is at least \(1/D\), and \(D\) is polynomial in \(m\). As the first factor differs from \(1\) by an exponentially small quantity, at least one of \(p^e,q^f\) is polynomial in \(m\). Relabel to make it \(p^e\). Then \(q\le p^e+1\) by (1), and \(f\le(p-1)/2\) by the primitive order. Also \(b=O_a(1+\log m)\) by the size of \(p^e+1\). Odd-prime LTE at the fixed prime \(a\) gives \(c=O_a(1+\log q+\log f)\), since if \(c>0\) we may start at \(q^{\operatorname{ord}_a(q)/2}+1\), where the exponent is bounded in terms of \(a\). Hence \(c=O_a(1+\log m)\) as well. This makes \(D\ge a^{m-b-c}\) exponential in \(m\), a contradiction.

## The fixed exponent is a prime square

Write \(m=\ell^2\), \(x=a^\ell\), and label \(p\) as the moving repeated recipient. By the [first primitive layer result](erdos1052-width4-even-fixed-exponent.md#the-first-primitive-layer-at-an-odd-prime-power-exponent), the lower recipient is the prime \((x+1)/C\) and the upper layer is \((x^\ell+1)/(x+1)\). Also \(p^e\) cannot supply \(a\), so \(b=0\) in (1). If \(e\) were odd, primitivity of \(q\) and the cost one of \(p^e\) would give \(p+1=2\). Thus \(e\) is even and is a power of two, since \(q\) is the only odd factor of its successor. By Størmer–Ljunggren, \(j\le2\) eventually; if \(e\ge4\), Yamada's Lemma 2.4 gives \(j=1\). [Yamada](https://publikacio.uni-eszterhazy.hu/3296/1/AMI_47_from211to218.pdf#page=5)

If \(r\) is the lower prime, then \(h=O_a(1+\log\ell)\) by the 2-adic logarithm bound at \((x+1)/C\), so \(D<4C2^h\) is polynomial in \(\ell\). Since \(u+v\ge1\) in (1) and \(p^e+1=2q^j\le2q^2\), we have \(p=O_a(x)\). If \(q>\max(D,r+1)\), then its only possible supplier is \(p^e\), making \(f=j=2\) and \(e=2\). This would give \(q<p\). In either case \(q=O_a(x)\), and \(f\le(p-1)/2\) by primitivity. LTE at \(a\) now gives \(c=O_a(\ell)\) as in the sole-recipient case. This contradicts \(D\ge a^{\ell^2-c}\).

If \(p\) is the lower prime, then \(p=(x+1)/C\) and, since \(r\) is simple,
\[
r=\frac{x^\ell+1}{x+1}.
\]
Put \(M=uj+ev\). Raising \(r+1=2^h p^u q^v\) to \(j\) and using \(2q^j=p^e+1\) gives the fixed-base form
\[
2^{hj-v-\lambda M}a^{\ell(M-j(\ell-1))}
=\left(\frac{r+1}{x^{\ell-1}}\right)^j (1+1/x)^{-M}(1+p^{-e})^{-v}.
\]
The right side is strictly less than one for \(x\ge3\), \(\ell\ge3\). Its logarithm is \(O_a((j+M)/x+v/p^e)\) in absolute value. Here \(h=O_a(\ell^2)\) and \(M,v=O_a(\ell)\) by the sizes in (1), since \(p=(x+1)/C\), \(q\ge(p^e/2)^{1/j}\), and \(j\le2\). Thus the logarithm is exponentially small in \(\ell\) and the coefficients on \(2,a\) are polynomial in \(\ell\), contrary to [Matveev](https://www.mathnet.ru/eng/im314).
