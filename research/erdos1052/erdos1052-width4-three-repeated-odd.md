# Odd fixed exponents with three repeated rows at width four

There are only finitely many binary transfers at residual width four with exactly three repeated rows. The [even-exponent proof](erdos1052-width4-even-fixed-exponent.md) covers the even phase of a hypothetical unbounded sequence. This note excludes the odd phase. The preceding reductions to a prime fixed exponent and two moving repeated recipients are completed in the final section.

## The fixed row supplies the simple prime

Use the notation of the [two-repeated proof](erdos1052-width4-two-repeated-odd.md), with rows \(a^m,p^e,q^f,r\) where \(r\) is simple and \(C=a+1=2^\lambda\). The [fixed-base theorem](erdos1052-width4-single-limit-base.md#the-exponent-of-the-fixed-base) permits at most two recipients for the fixed origin, with \(m\) prime or a prime square. The moving repeated bases must each supply the other, since \(r\) already has its supplier. Both moving repeated rows therefore have cost one. The simple row cannot supply \(a\) by reciprocity with the high fixed row. Write
\[
p^e+1=2a^b q^j,\qquad
q^f+1=2a^c p^k,\qquad
r+1=2^h p^u q^v.
\tag{1}
\]
Here \(j,k\ge1\). The two unique moving primitive recipients eventually satisfy \(\operatorname{ord}_q(p)=2e\) and \(\operatorname{ord}_p(q)=2f\).

### The simple row is the sole recipient

Here \(m\) is prime and \(r=(a^m+1)/C\), so \(C2^h p^u q^v=a^m+C+1\) and \(h=O_a(1+\log m)\) by the [2-adic logarithm bound](erdos1052-width4-two-repeated-odd.md). Put \(D=a^{m-b-c}p^{e-k-u}q^{f-j-v}\). The residual abundance identity becomes
\[
\frac{4C2^h}{D}
=(1+(C+1)/a^m)(1+p^{-e})(1+q^{-f}).
\]
Since \(D<4C2^h\), the difference from \(1\) is at least \(1/D\), and \(D\) is polynomial in \(m\). As the first factor differs from \(1\) by an exponentially small quantity, at least one of \(p^e,q^f\) is polynomial in \(m\). Relabel to make it \(p^e\). Then \(q\le p^e+1\) by (1), and \(f\le(p-1)/2\) by the primitive order. Also \(b=O_a(1+\log m)\) by the size of \(p^e+1\). Odd-prime LTE at the fixed prime \(a\) gives \(c=O_a(1+\log q+\log f)\), since if \(c>0\) we may start at \(q^{\operatorname{ord}_a(q)/2}+1\), where the exponent is bounded in terms of \(a\). Hence \(c=O_a(1+\log m)\) as well. This makes \(D\ge a^{m-b-c}\) exponential in \(m\), a contradiction.

### The fixed exponent is a prime square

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

## The fixed row supplies a sole moving repeat

Now \(p=(a^m+1)/C\), and put \(K=C+1\) as in the [two-repeated proof](erdos1052-width4-two-repeated-odd.md). The row \(p^e\) cannot return to \(a\), and \(p+1\) is not a power of two by the 2-adic logarithm bound. Also \(p\equiv1\bmod a\).

### The other repeat supplies the simple prime

The only odd recipient of \(p^e+1\) is then \(q\), which is primitive at order \(2e\). If \(e\) is odd, \(p+1\) would be a power of two. Otherwise \(e\) is a power of two, and \(p^e+1=2q^i\). Yamada gives \(i=1\) for \(e\ge4\). For \(e=2\), write \(m=3n+s\), \(0\le s<3\). Then \(q^i\) is the value at \(Y=a^n\) of
\[
F(Y)=\frac{((a^sY^3+1)/C)^2+1}{2}.
\]
The possible roots of \(F'\) have \(Y=0\) or \(a^sY^3+1=0\), neither of which gives \(F(Y)=0\). The polynomial has six simple zeros, and Schinzel and Tijdeman give \(i=1\) eventually. [Schinzel and Tijdeman, Corollary 2](https://matwbn.icm.edu.pl/ksiazki/aa/aa31/aa3129.pdf#page=1)

Thus \(q=(p^e+1)/2\). The rows at \(p,q\) have cost one, so \(r\) must be high, and its supplier \(q^f\) has odd \(f\ge3\). The prime \(p\) cannot divide \(q+1\) since \(2(q+1)=p^e+3\). If \(r\) did not divide \(q+1\), then \(q+1=2a^b\le2a^m=O_a(p)\), contrary to \(q=(p^e+1)/2\). Hence \(q+1=2a^b r\). Using \(q^f+1=2 a^c p^k r\) and \(k\le e-1\), because \(p\) also receives from the fixed row, gives
\[
\tfrac12 q^{f-1}\le\frac{q^f+1}{q+1}=a^{c-b}p^k\le a^m p^{e-1}=O_a(p^e).
\]
This is impossible for \(f\ge3\).

### The sole recipient supplies the simple prime

The other moving repeat \(q^f\) supplies \(p\) to avoid fixed primitive support. If \(p^e\) supplies only \(r\), then \(e\) is even: odd \(e\) would make \(p+1\) a power of two, since \(r\) is primitive at the top. Hence \(p^e+1=2r\) and \(r\) has cost one. The row \(q^f\) is the only high moving row. The [odd-integer limit argument](erdos1052-width4-single-limit-base.md#when-all-four-rows-are-repeated) applies with the three other costs summing to \(\lambda+2\), so \(q\nmid D\) eventually. Thus \(r\) must supply the entire exponent \(f\) of \(q\). Since \(2(r+1)=p^e+3\), \(r\) cannot supply \(p\), and we get
\[
p^e+3=4a^b q^f.
\]
As \(q^f+1\) is divisible by \(p\), this gives \(p\mid3+4a^b\). With \(b\le m\) and \(p=(a^m+1)/C\), we have \(m-b=O_a(1)\). It follows that \(p\mid3a^{m-b}-4\), a bounded nonzero integer.

It remains that \(p^e\) supplies both \(q\) and \(r\). Mutual supply at \(p,q\) forces both costs to be one. Thus \(r\) is high, \(e\) is odd, and \(p+1\) has cost one. Exactly one of \(q,r\) divides \(p+1\). At least one must divide because \(p^e\) cannot supply \(a\); both cannot divide because \(p^e+1\) needs a moving primitive recipient at order \(2e\).

If \(q\mid p+1\), then \(p+1=2q^w\). Grouping \(m\bmod3\) in \(q^w=(a^m+K)/(2C)\) gives a polynomial with three simple roots for each residue, so Schinzel and Tijdeman force \(w=1\) eventually. Thus \(q=(p+1)/2\). Now \(q^f+1=2a^c p^k\), with \(p\) primitive at order \(2f\). If \(f\) is odd, \(q+1=2a^d\), so \(4C a^d=a^m+K+2C\). Here \(a\nmid K+2C=3C+1\), so \(d=0\), impossible. If \(f\) is even, it is a power of two since a smaller layer would have fixed primitive support. If \(c>0\) the order at \(a\) bounds \(f\); otherwise \(k\le2\) eventually by Størmer–Ljunggren and \(q=(p+1)/2\) also bounds \(f\). But \(p\mid q^f+1\) would then give \(p\mid2^f+1\), impossible.

If \(r\mid p+1\), then \(p+1=2r\), so \(2C(r+1)=a^m+3C+1\). Yu's 2-adic estimate gives \(h=v_2(r+1)=O_a(1+\log m)\), while \(a\nmid r+1\) since \(a\nmid3C+1\). Reciprocity with the high row prevents \(r\) supplying \(p\). We therefore have
\[
p^e+1=(p+1)q^j,\quad
q^f+1=2a^c p^k,\quad
r+1=2^h q^w=(p+3)/2,\quad
D=a^{m-c}p^{e-1-k}q^{f-j-w}.
\tag{2}
\]
The transfer \(D<4C2^h\) is polynomial in \(m\), whereas \(p\) grows exponentially. Thus \(k=e-1\), and \(q^L\le D\) for \(L=f-j-w\ge0\). Put \(B=2^h\). Eliminating \(q^{f-j}=q^L(p+3)/(2B)\) from (2) gives
\[
\bigl(4B a^c(p+1)-q^L p(p+3)\bigr)p^{e-1}
= q^L(p+3)+2B(p+1).
\]
The right side is positive and \(O_a(m^{O_a(1)}p)\). The left side is a positive integer multiple of \(p^{e-1}\ge p^2\), impossible. This excludes every sole-recipient case.

## The fixed exponent is a prime square and the fixed row supplies both repeats

Write \(m=\ell^2\) and \(x=a^\ell\). The lower recipient is \((x+1)/C\), and the upper recipient, say \(Q\), receives a value \(Q^\beta=(x^\ell+1)/(x+1)\). Each recipient is barred from returning to \(a\). Name the moving repeat supplying \(r\) the donor; the other moving repeat must supply the donor to avoid fixed successor support.

Suppose the lower prime \(P=(x+1)/C\) is the non-donor. Its only odd recipient \(Q\) is primitive at the top, so its exponent \(f\) cannot be odd, since \(P+1\) is not a pure power of two by Yu at exponent \(\ell\). Then \(P^f+1=2Q^v\) and \(f\) is a power of two. As in the sole-recipient argument, Yamada for \(f\ge4\) and Schinzel–Tijdeman for \(f=2\) give \(v=1\). Now \(Q=(P^f+1)/2\) is \(1\bmod4\) and \(P\nmid Q+1\). Both repeated rows have cost one, so \(r\) must be high and the donor exponent \(e\) at \(Q\) is odd. Since \(Q+1\) has cost one and cannot contain \(a\) or \(P\), it must be \(2r\). Hence \(Q^e+1=(Q+1)P^j\), with \(j\le f-1\) since the fixed row supplies \(P\). But then \(Q^{e-1}/2\le P^j\le P^f=2Q-1\), impossible for \(e\ge3\).

Suppose instead the upper recipient \(Q\) is the non-donor, so \(Q^f+1=2^d P^v\). For even \(f\), \(v\le2\) eventually by Størmer–Ljunggren, which is impossible since
\[
x^2-x+1\le Q^\beta\le Q^f<2P^2=2(x+1)^2/C^2.
\]
For odd \(f\), primitivity of \(P\) gives \(Q+1=2^d\). The row at \(Q\) is high and supplies \(P\), so reciprocity prevents \(P\) from supplying \(Q\). Thus \(P^e+1\) has only the odd recipient \(r\), primitive at the top. As \(P+1\) is not a pure power of two by Yu, \(e\) is even, \(P^e+1=2r\), and \(r\) has cost one. Since \(P\equiv1\bmod a\), the congruence \(2(r+1)=P^e+3\equiv4\bmod a\) forbids supply from \(r\) to \(a\). No other row can supply \(a\), so \(a^m\mid D\). Yet \(D<4C2^d=4C(Q+1)\) while \(Q\le Q^\beta<x^{\ell-1}=a^m/x\), a contradiction.

## The fixed row supplies the simple prime and one repeat at a prime exponent

Name the repeated recipient \(p\). We have \(a^m+1=Cp^\alpha r\), with \(\alpha\ge1\). The setup (1) applies, with \(b=0\) because \(p^e\) cannot return to \(a\). As in the prime-square case with the simple recipient, \(e\) is a power of two, \(j\le2\) by Størmer–Ljunggren, and \(j=2\) requires \(e=2\).

If \(f\) is odd, primitivity of \(p\) gives \(q+1=2a^w\) for \(w\ge1\). By LTE,
\[
\tfrac12 q^{f-1}\le\frac{q^f+1}{q+1}=a^{v_a(f)}p^k\le f p^{e-1}.
\]
Here \(k\le e-\alpha\le e-1\). If \(j=2\) then \(e=2\) and \(q\asymp p\). If \(j=1\) then \(q=(p^e+1)/2\). Both cases contradict the inequality for large \(p,q\) and all odd \(f\ge3\), since \(q^{f-1}/f\) increases with \(f\) and already grows too fast at \(f=3\). Thus \(f\) is even and is a power of two, since a smaller layer would have fixed primitive support.

If \(j=2\), then \(e=2\), \(k=1\), and \(q^2=(p^2+1)/2\). For \(c=0\) the equation \(q^f+1=2p\) is impossible by size. Otherwise \(2f=\operatorname{ord}_a(q)\) bounds \(f\). Reduction of \(q^f+1\) mod \(p\) gives \(p\mid2^{f/2}+1\), impossible for growing \(p\). Therefore \(j=1\) and \(q=(p^e+1)/2\). For \(c=0\), \(q^f+1=2p^k\) is again impossible because \(f\ge2\) and \(k\le e-1\). Thus \(c>0\) and \(f\) is bounded by the order at \(a\).

Set \(R=\alpha+u+ev\) and \(J=ef-k>0\). The two identities
\[
\frac{2^{f+1}a^c}{p^J}=(1+p^{-e})^f(1+q^{-f}),\qquad
\frac{C2^{h-v} p^R}{a^m}
=\bigl(1+(C p^\alpha+1)/a^m\bigr)(1+p^{-e})^{-v}
\]
follow from \(2q=p^e+1\) and (1). Eliminating \(p\) gives
\[
\frac{(C2^{h-v})^J(2^{f+1}a^c)^R}{a^{mJ}}
=\bigl(1+(C p^\alpha+1)/a^m\bigr)^J
 (1+p^{-e})^{fR-vJ}(1+q^{-f})^R.
\tag{3}
\]
Here \(fR-vJ=f(\alpha+u)+vk>0\). Also \(J\log p=O_a(m)\) by the first identity and \(c\le m\). Since \(J\ge e+1\), \(u+\alpha\le e\), \(v\le f\), and \(f\) is bounded, all the coefficients in the fixed-base form (3) are polynomial in \(m\). The form is positive and \(O_a(m^{O_a(1)}(1/r+p^{-e}))\), as \(a^m+1=Cp^\alpha r\) and \(q^f\gg p^e\). Matveev therefore makes either \(r\) or \(p^e\) polynomial in \(m\).

If \(r\) is polynomial in \(m\), then \(D<4C2^h\le4C(r+1)\) is also polynomial, so \(c=m-O_a(1+\log m)\) from \(a^{m-c}\mid D\). This forces \(q\) exponential in \(m\), since \(q^f+1=2 a^c p^k\) with bounded \(f\). It cannot receive from \(D\) or \(r\), so its only input would be the single copy from \(p^e\), contradicting \(f\ge2\).

If \(p^e\) is polynomial in \(m\), then \(q=(p^e+1)/2\) is polynomial and \(c=O_a(1+\log m)\), since \(a^c\mid q^f+1\) with bounded \(f\). Now \(a^{m-c}\mid D<4C2^h\) forces \(h\) to grow at least linearly in \(m\). On the other hand,
\[
C2^h p^{\alpha+u}q^v=a^m+C p^\alpha+1 .
\]
Apply [Yu's 2-adic estimate](https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf#page=3) to \(a^m(-1/(C p^\alpha+1))-1\). The second base has logarithmic height \(O_a(1+\log m)\), since \(p^\alpha\le p^e\), and the exponents are \(m,1\). It gives \(h=O_a((1+\log m)^2)\), a contradiction.

## The fixed exponent is prime and the fixed row supplies both repeats

Name the donor to \(r\) as \(p^e\), so the non-donor \(q^f\) supplies \(p\). Neither repeat can return to \(a\). Write
\[
a^m+1=C p^\alpha q^\beta,\qquad
q^f+1=2^d p^k,\qquad p^e+1=2^c q^j r,
\tag{4}
\]
with \(\alpha,\beta,k\ge1\), \(k+\alpha\le e\), and \(j+\beta\le f\). The prime \(p\) is primitive at order \(2f\).

If \(f\) is even, \(d=1\) and \(k\le2\) eventually by Størmer–Ljunggren. Supply from the even power makes \(p\equiv1\bmod4\). Both moving repeated rows have cost one, so \(r\) is high and \(e\) is odd. Exactly one of \(q,r\) then divides \(p+1\), since there is a moving primitive recipient at order \(2e\). If it is \(r\), then \(p+1=2r\) and \(p^e+1=(p+1)q^j\). But
\[
p^{e-1}/2\le q^j\le q^{f-1}<2p^2/q
\]
is impossible for growing \(q\) and \(e\ge3\). Otherwise \(p+1=2q^w\), and \(q^f+1=2p^k\) gives \(q^{f-wk}=2^{k+1}(p/(p+1))^k-q^{-wk}\). Its right side approaches \(2^{k+1}\), with \(k\in\{1,2\}\), while its left side is a power of growing \(q\). This is impossible.

Thus \(f\) is odd. Then \(q+1=2^d\) since \(p\) is primitive at order \(2f\). The row at \(q\) is high, so it cannot receive from \(p\) by reciprocity. Therefore \(j=0\) in (4), and \(p^e+1=2^c r\), with \(r\) primitive at order \(2e\). We also have \(q^f+1=(q+1)p^k\).

### The donor exponent is odd

Here \(p+1=2^c\). As the row at \(p\) is high, reciprocity forbids \(r\) from supplying \(p\), so \(r+1=2^h a^s q^v\). The positive form
\[
\log\frac{C(p+1)^\alpha(q+1)^\beta}{a^m}
=\log(1+a^{-m})+\alpha\log(1+1/p)+\beta\log(1+1/q)
\]
has fixed bases \(2,a\), coefficients \(O_a(m)\) and size \(O_a(m/\min(p,q))\). Thus \(\min(p,q)\) is polynomial in \(m\).

In fact \(q<p\). For odd \(f\), the quotient \((q^f+1)/(q+1)\) is congruent to \(f\bmod(q+1)\). If \(q\ge p\), then \(2^c\mid2^d\) and \(p^k\equiv(-1)^k\bmod 2^c\), which would give \(f\equiv(-1)^k\bmod 2^c\). This is impossible because \(3\le f\le(p-1)/2\) by the primitive order. Thus \(q\) is polynomial in \(m\).

Write \(L_p=\log p\), \(L_q=\log q\). Eliminating \(r\) gives
\[
p^e+p+2=(p+1)2^h a^s q^v.
\]
The positive comparison of the right side to \(p^e\), using \(2,a,p,q\), is \(O(p^{1-e})\) and has coefficients \(O(eL_p)\). Matveev yields \(e\ll_a L_q(1+\log e+\log L_p)\), hence \(e=O_a(L_q(1+\log L_p+\log L_q))\) by absorption. Also \(f L_q\le k L_p+O(L_q)\) because \(q^f+1=(q+1)p^k\), so \(\log f=O_a(1+\log L_p+\log L_q)\). Comparing \((q+1)(p+1)^k\) to \(q^f\) gives a positive form \(O(k/p)\) because \(q^f>p\). Its bases are \(2,q\), and its coefficients are \(O(f L_q+kL_p)=O(fL_q)\). Therefore
\[
L_p\ll_a L_q(1+\log f+\log L_q)+\log k
\ll_a L_q(1+\log L_p+\log L_q).
\]
Absorbing \(\log L_p\) gives \(L_p=O_a(L_q(1+\log L_q))\). Since \(L_q=O_a(1+\log m)\), this bounds \(\alpha L_p+\beta L_q\le eL_p+fL_q\) by a polynomial in \(\log m\), contradicting the fixed successor in (4).

### The donor exponent is even

Now \(p^e+1=2r\), and \(r\) has cost one and cannot supply \(p\), since \(2(r+1)=p^e+3\). The row \(q^f\) is the only high moving row, so \(q\nmid D\) eventually by the odd-integer limit argument. Thus \(r\) supplies \(v=f-\beta\) copies of \(q\), and
\[
p^e+3=4a^s q^{f-\beta},\qquad D=a^{m-s}p^{e-\alpha-k}.
\tag{5}
\]
The positive log of \(4a^s q^{f-\beta}/p^e\) is \(O(p^{-e})\), with coefficients \(O(e\log p)\) on \(2,a,p,q\). Matveev gives \(e\ll_a\log q(1+\log e+\log\log p)\). As \(p,q<a^m\), this bounds \(e=O_a(m(1+\log m))\). The relation \(q^f+1=(q+1)p^k\) and \(k\le e\) also bound \(f\) polynomially in \(m\).

Eliminate \(p\) between the fixed successor and \(q^f+1=(q+1)p^k\):
\[
\frac{C^k(q+1)^{k\beta+\alpha(f-1)}}{a^{mk}}
=(1+a^{-m})^k(1+1/q)^{k\beta+\alpha f}(1+q^{-f})^{-\alpha}.
\tag{6}
\]
The logarithm is positive because \((1+1/q)^f>1+q^{-f}\), and is \(O_a(m^{O_a(1)}/q)\). The left side uses only \(2,a\), with coefficients polynomial in \(m\). Thus \(q\) is polynomial in \(m\) by Matveev. Since \(D<4C(q+1)\), \(s=m-O_a(1+\log m)\). The first equation of (5), together with \(e\ll_a\log q(1+\log e+\log\log p)=O_a((1+\log m)^2)\), makes \(p\) grow faster than any fixed power of \(m\). In particular \(p\nmid D\) and \(e=\alpha+k\), \(D=a^{m-s}\).

Multiply the first equation of (5) by \(C(q+1)q^\beta\) and substitute \(p^e=p^\alpha p^k\) from (4). This gives
\[
4C(q+1)-D =
\frac{D}{q^f}+\frac{1}{a^s q^f}+\frac{1}{a^s}
+\frac{3C(q+1)q^{\beta-f}}{a^s}.
\]
The right side tends to zero, since \(D=O_a(q)\), \(f\ge3\), \(\beta\le f\), and \(a^s\) grows exponentially while \(q\) is polynomial in \(m\). This contradicts the positive integer on the left. The odd phase with three repeated rows is exhausted.
