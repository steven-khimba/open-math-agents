# Odd fixed exponents with two repeated rows at width four

There are only finitely many binary transfers at residual width four with exactly two repeated rows. The [even-exponent proof](erdos1052-width4-even-fixed-exponent.md) covers the even phase of a hypothetical unbounded sequence. This note excludes the odd phase.

Use the [single fixed base theorem](erdos1052-width4-single-limit-base.md) to take an unbounded sequence with residual rows \(a^m,p^e,q,r\), where \(a\) stays fixed, \(p,q,r\) grow, \(q,r\) are simple, and \(m\to\infty\) is odd. The base \(a\) is Mersenne, \(C=a+1=2^\lambda\) with \(\lambda\ge2\), and the fixed row has cost \(\lambda\). If its successor has only one odd prime divisor, then \(m\) is prime and that sole recipient is the prime \((a^m+1)/C\), with valuation one, by the [first primitive layer result](erdos1052-width4-even-fixed-exponent.md#the-first-primitive-layer-at-an-odd-prime-power-exponent). We use the residual [valuation balance and reciprocity](erdos1052-width4-even-fixed-exponent.md#valuation-and-primitive-divisor-constraints) and the [fixed-primitive-support bound](erdos1052-four-row-fixed-successor.md#two-general-bounds).

For a sole recipient \(y=(a^m+1)/C\), put \(K=C+1\). Then
\[
C(y+1)=a^m+K,\qquad v_2(y+1)=O_a(1+\log m).
\tag{1}
\]
The valuation bound is Yu's estimate on the nonzero 2-adic form \(a^m(-1/K)-1\), with fixed odd rational bases \(a,-1/K\). In particular \(y+1\) cannot be a pure power of two as \(m\) grows, because it grows exponentially in \(m\). We also use Matveev for real logarithmic comparisons. [Yu, Theorem 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf#page=3) · [Matveev](https://www.mathnet.ru/eng/im314)

## Two recipients

The fixed row cannot supply both simple primes, since that would leave \(p^e+1\) with fixed odd support. Thus it supplies the repeated base \(p\) and one simple prime \(q\). Neither \(p^e\) nor \(q\) can supply \(a\) by reciprocity with the high fixed row. The repeated row \(p^e\) must supply \(r\), since \(q\) already has its supplier. Consequently \(p^e+1=2^c r\), with \(r\) primitive at order \(2e\), and \(r+1=2^d a^b p^u\).

For even \(e\), both \(p^e\) and \(r\) have cost one, so
\[
p^e+3=4a^b p^u .
\]
Reduction modulo \(p\) gives \(u=0\) for large \(p\). Write \(b=3k+i\), \(0\le i<3\). For each \(i\), the equation \(p^e=4a^i(a^k)^3-3\) has only finitely many solutions with \(e\ge2\) by Schinzel and Tijdeman, since the polynomial in \(a^k\) has three simple zeros. [Schinzel and Tijdeman, Corollary 2](https://matwbn.icm.edu.pl/ksiazki/aa/aa31/aa3129.pdf#page=1)

For odd \(e\), \(p+1=2^c\) because \(r\) is primitive at order \(2e\). The moving prime \(p\) is therefore Mersenne and has cost \(c\ge2\). Reciprocity with \(r\) gives \(u=0\), and \(p^e+1=(p+1)r\). Thus
\[
p^e+p+2=(p+1)(r+1)=2^{c+d}a^b .
\]
The positive logarithmic comparison of the right side to \(p^e\) is \(O(p^{1-e})\), with bases \(2,a,p\) and coefficients \(O(e\log p)\). Matveev and absorption of \(\log e\) give \(e=O_a(1+\log\log p)\). The second comparison
\[
\log\frac{2^{c+d}a^b}{(p+1)^e}
=\log\frac{p^e+p+2}{(p+1)^e}
\]
is negative for \(e\ge3\), by the binomial theorem, and is \(O(e/p)\) in absolute value. Its bases are only \(2,a\). The coefficients are \(O(e\log p)\), so Matveev now gives \(\log p=O_a(1+\log e+\log\log p)\), impossible as \(p\) grows.

## One recipient, which is repeated

Here \(p=(a^m+1)/C\) and \(p^e\) cannot supply \(a\). The two simple primes are both in the forest of \(p^e\); either \(p^e\) supplies both, or they form a chain \(p^e\to r\to s\), where \(s\) denotes the second simple prime.

In the fork, even \(e\) would make both simple primes \(1\bmod4\) and hence bound the total residual cost by \(\lambda+3\). For odd \(e\) at least one of the simple primes divides \(p+1\), by (1). Both cannot divide it, since \(p^e+1\) needs a moving primitive recipient at order \(2e\). Call the baseline prime \(r\), so \(p+1=2^c r\) with \(c=O_a(1+\log m)\). The row \(r\) cannot supply \(p\) since \(r+1<p\), or the other simple prime since it already has a supplier. Thus \(r+1=2^d a^j\), and
\[
a^m+K+C2^c=C2^{c+d}a^j .
\]
The positive fixed-base log comparing the right side to \(a^m\) is \(O_a(m^{O_a(1)}a^{-m})\) with coefficients \(O_a(m)\). This contradicts Matveev.

In the chain \(p^e+1=2^c r\) with \(r\) primitive at order \(2e\). Odd \(e\) would give \(p+1=2^c\), impossible by (1). For even \(e\), \(c=1\) and \(r\) also has cost one. The congruence \(2(r+1)\equiv3\bmod p\) forbids \(r\to p\); hence
\[
r+1=2a^b s,\qquad s+1=2^h a^d p^v,\qquad
p^e+4a^b+3=2^{h+2}a^{b+d}p^v.
\tag{2}
\]
If \(v>0\), then \(p\mid4a^b+3\), forcing \(m-b=O_a(1)\) since \(b\le m\) and \(p=(a^m+1)/C\). Multiplying by \(a^{m-b}\) gives \(p\mid3a^{m-b}-4\), a bounded nonzero integer. Thus \(v=0\). Comparing the right side of (2) to \(p^e\) gives a positive form \(O_a(p^{1-e})\) on \(2,a,p\), with coefficients \(O_a(e\log p)\), so \(e=O_a(1+\log\log p)\). Now use only the fixed bases in the positive logarithm
\[
\log\frac{C^e 2^{h+2}a^{b+d}}{a^{me}}
=e\log(1+a^{-m})+\log(1+(4a^b+3)/p^e).
\]
It is \(O_a(ea^{-m})\) with coefficients \(O_a(em)\), another contradiction.

## One recipient, which is simple

Here \(q=(a^m+1)/C\). It cannot supply \(a\) by reciprocity, and \(p^e\) must supply \(r\), so \(q\) cannot supply \(r\). Write
\[
q+1=2^h p^v,\qquad p^e+1=2^c a^b r,\qquad r+1=2^d a^j p^u.
\tag{3}
\]
We have \(v\ge1\), since \(q+1\) cannot be a power of two by (1). Also \(h=O_a(1+\log m)\), \(u+v\le e\), and \(b+j\le m\).

If \(e\) is odd, \(r\) is primitive at order \(2e\) and \(p+1\) is supported on \(\{2,a\}\). The positive fixed-base form
\[
\log\frac{C2^h(p+1)^v}{a^m}
=\log(1+K/a^m)+v\log(1+1/p)
\]
is \(O_a(v/p)\) with coefficients \(O_a(m)\), since \(p\le q+1\) and \(v\log p=O_a(m)\). Matveev gives \(\log p=O_a(1+\log m)\). For composite \(e\), every proper divisor \(d_0>1\) of \(e\) needs its own primitive prime at order \(2d_0\); it must be \(a\). This bounds composite \(e\). If \(e\) is unbounded, take prime \(e>a\). Then any factor \(a\) in \(p^e+1\) already occurs in \(p+1\), with the same valuation by LTE. Thus \(p^e+1=(p+1)r\). Equation (3) gives \(p^e+p+2=(p+1)(r+1)\); reducing it mod \(p\) shows that \(u>0\) is impossible. The logarithm of \((p+1)(r+1)/p^e\), on bases \(2,a,p\), is positive and \(O(p^{1-e})\) with coefficients \(O(e\log p)\). As before this gives \(e=O_a(1+\log\log p)\), also valid for bounded \(e\). But \(a^m+K=C2^h p^v\) with \(v\le e\) would then bound \(m\log a\) by \(O_a((1+\log m)(1+\log\log m))\).

If \(e\) is even, both \(p^e\) and \(r\) have cost one. Any smaller primitive layer of \(p^e+1\) would have fixed support, so \(e\) is a power of two. If \(b>0\), the order \(2e\) at \(a\) bounds \(e\). From \(C2^h p^v=a^m+K\) and \(p^e\equiv-1\bmod a^b\) we get
\[
a^b\mid K^e-(-1)^v(C2^h)^e.
\]
The right side is nonzero, since \(K\) is odd and \(C2^h\) is even. It is polynomial in \(m\) when \(b>0\), because \(e\) is bounded and \(h=O_a(1+\log m)\). Thus \(a^b\) is polynomial in \(m\) in all cases. Eliminating \(r\) gives
\[
p^e+2a^b+1=4a^{b+j}p^u.
\]
If \(u>0\), then \(p\mid2a^b+1\). This is impossible for \(b=0\). If \(b>0\), then \(p\) grows exponentially in \(m\) by \(C2^h p^v=a^m+K\) and \(v\le e=O_a(1)\), again impossible. Thus \(u=0\).

Now \(D=a^{m-b-j}p^{e-v}\) by valuation balance, and \(D<4C2^h\) by the total dyadic cost. Substituting \(C2^h p^v=a^m+K\) into the last successor equation gives
\[
(4C2^h-D)a^{b+j}=Kp^{e-v}+C2^h(2a^b+1).
\tag{4}
\]
The right side is polynomial in \(m\), since \(p^{e-v}\le D\). The left side is at least \(a^{b+j}\ge a^m/D\), which grows exponentially. This contradiction exhausts the two-repeated case.
