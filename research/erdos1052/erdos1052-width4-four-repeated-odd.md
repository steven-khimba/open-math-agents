# Odd fixed exponents with four repeated rows at width four

There are only finitely many binary transfers at residual width four with all four rows repeated. Together with the [two-repeated](erdos1052-width4-two-repeated-odd.md) and [three-repeated](erdos1052-width4-three-repeated-odd.md) exclusions, this bounds the transfer at residual width four. A four-row unbounded family with just one repeated base was already excluded by the [single fixed base theorem](erdos1052-width4-single-limit-base.md#two-fixed-repeated-bases-cannot-persist), because its repeated bases would all be fixed.

In a hypothetical unbounded sequence with all rows repeated, the fixed exponent is odd by the [even-phase exclusions](erdos1052-width4-even-fixed-exponent.md), and \(a\in\{3,7,31,127\}\) is the sole fixed base. Write \(C=a+1=2^\lambda\). All four row values grow, \(m\to\infty\) in the fixed row \(a^m\), and every moving repeated row must supply a moving base. A high row has dyadic cost greater than one.

## Directed cycles with all moving exponents odd

Suppose the moving supplier graph contains no reciprocal pair. Then it is a directed three-cycle, since every moving row has at least one moving recipient. Write \(p^e\to q\) for an edge. Eventually \(q\) is primitive at order \(2e\) by [fixed-primitive-support finiteness](erdos1052-four-row-fixed-successor.md#two-general-bounds). If \(e\) is odd, \(q\) cannot divide \(p+1\), so \(p+1\) is supported on \(\{2,a\}\). The positive form
\[
\log\frac{(p+1)^e}{p^e+1}
=e\log(1+1/p)-\log(1+p^{-e})
\]
has bases \(2,a,q\), coefficients \(O_a(e\log p)\), and size \(O(e/p)\). The order at \(q\) gives \(e\le(q-1)/2\), so [Matveev](https://www.mathnet.ru/eng/im314) yields
\[
\log p\ll_a \log q\,(1+\log q+\log\log p).
\]
Absorbing \(\log\log p\) gives \(\log p=O_a((1+\log q)^2)\).

If all three moving exponents are odd, every moving prime has successor base plus one supported on \(\{2,a\}\). Write \(a^m+1=C\prod p^{\alpha_p}\), over the nonempty set of recipients of the fixed row. The positive form
\[
\log\frac{C\prod(p+1)^{\alpha_p}}{a^m}
=\log(1+a^{-m})+\sum_p\alpha_p\log(1+1/p)
\]
has only fixed bases, coefficients \(O_a(m)\) and size \(O_a(m/\min p)\). Hence at least one recipient is polynomial in \(m\). Applying the estimate for an edge twice around the cycle bounds the logarithms of all three moving primes by polynomials in \(\log m\). The dyadic cost at each base is at most \(\log_2(p+1)\), so \(\log D\) is polynomial in \(\log m\). At the fixed receiving prime \(a\), LTE bounds the valuation from \(p^e+1\) by \(O_a(1+\log p+\log e)\): if \(a\mid p^e+1\), start at the bounded exponent \(\operatorname{ord}_a(p)/2\). Also \(\log e\le\log q\) for its moving recipient \(q\). Thus the valuation balance at \(a\) gives \(m\) at most polynomial in \(\log m\), a contradiction.

In particular, two or three high moving rows are impossible. They preclude a reciprocal pair by [reciprocity](erdos1052-k3-all-repeated-exclusion.md). In a directed three-cycle with at least two high rows, an even exponent at the only possible low row would also make its moving recipient low. Thus all three moving exponents would be odd, a case just excluded.

## A high moving row cannot receive only from the fixed row

There is now exactly one high moving row \(z^g\), with \(g\ge3\) odd; write \(h=v_2(z+1)\). The [odd-integer limit argument](erdos1052-width4-single-limit-base.md#when-all-four-rows-are-repeated) implies \(z\nmid D\) eventually, since the total cost is \(h+\lambda+2\). If no moving row supplies \(z\), then the fixed row supplies the full exponent \(g\). The two low moving rows \(p^e,q^f\) have to supply one another. The high row cannot return to \(a\) by reciprocity.

If the fixed row supplies both \(p,q\), neither can return to \(a\). Then \(p^e+1=2q^j\), \(q^f+1=2p^k\), with \(j<f\), \(k<e\) from the fixed inputs. This would give each power smaller than the other, since \(2q^{f-1}<q^f\) and \(2p^{e-1}<p^e\). If it supplies neither, the [sole-recipient result](erdos1052-width4-even-fixed-exponent.md#the-first-primitive-layer-at-an-odd-prime-power-exponent) gives \(g=1\). Consequently it supplies exactly one low moving base; name it \(p\). We have
\[
a^m+1=C p^\alpha z^g,\qquad
p^e+1=2q^j,\qquad
q^f+1=2a^c p^k,\qquad
z^g+1=2^h p^u q^v ,
\tag{1}
\]
with \(\alpha,j,k\ge1\), \(k+\alpha+u\le e\), and \(j+v\le f\).

Set \(Z=z^g\). The equations in (1), the valuation balance, and \(D<4C2^h\) are exactly those used in [the three-repeated calculation with a fixed supplier to the simple row and one repeat](erdos1052-width4-three-repeated-odd.md#the-fixed-row-supplies-the-simple-prime-and-one-repeat-at-a-prime-exponent), with \(Z\) in place of its simple prime \(r\). In that calculation, the uses of \(r\) are its two displayed equations, its dyadic cost, and the bound on what it can supply from \(r+1\). Primality of \(r\) and of \(m\) are unused. In particular the primitive support arguments give \(j=1\), \(q=(p^e+1)/2\), and bounded even \(f\) with \(c>0\). The same positive fixed-base form makes either \(Z\) or \(p^e\) polynomial in \(m\). If \(Z\) is polynomial, then \(D\le4C(Z+1)\) is polynomial, forcing \(c=m-O_a(1+\log m)\) and \(q\) exponential; then \(q\) would receive only the one copy from \(p^e\). If \(p^e\) is polynomial, then \(c=O_a(1+\log m)\) and \(a^{m-c}\mid D\) forces \(h\) at least linear in \(m\), contrary to the same 2-adic estimate for \(a^m+C p^\alpha+1\). This excludes (1).

## At most two fixed recipients

With exactly one high moving row receiving from a moving supplier, \(D=O_a(z)\) by the total dyadic cost. If the fixed row supplies all three moving bases, none can return to \(a\) by reciprocity. Thus \(D\ge a^m\). But the fixed successor has \(a^m+1=Cp^\alpha q^\beta z^\gamma\) with \(\alpha,\beta,\gamma\ge1\), making \(a^m/z\to\infty\). This contradicts \(D=O_a(z)\). Therefore at most two fixed recipients remain. Distinct primitive layers of \(a^m+1\) now force \(m\) to be an odd prime or a prime square.

## The remaining directed cycle and the fixed recipients

Name the two low moving rows \(p^e,q^f\) so that \(p\to z\to q\to p\); the only possible additional moving edge is \(p\to q\). Indeed, \(z\) requires a moving incoming and a moving outgoing edge, and their low endpoints must differ by reciprocity. The non-donor \(q\) then requires a moving edge to \(p\). We have \(h=v_2(z+1)\) and
\[
\begin{gathered}
a^m+1=C p^\alpha q^\beta z^\gamma,\qquad
p^e+1=2a^b q^j z^{g-\gamma},\\
q^f+1=2a^c p^k,\qquad z^g+1=2^h a^d q^w,
\tag{2}
\end{gathered}
\]
where \(e,g\ge3\) are odd, \(k,w,g-\gamma\ge1\), \(k+\alpha\le e\) and \(j+w+\beta\le f\). The exponent \(g-\gamma\) is exact since \(z\nmid D\). A positive exponent amongst \(\alpha,\beta,\gamma\) forces \(b,c,d\), respectively, to be zero by reciprocity with \(a\). In particular if \(\gamma>0\), then \(z+1=2^h\): the unique moving recipient \(q\) is primitive at order \(2g\), and \(z\) cannot return to \(a\). In this case \(z^g+1=(z+1)q^w\).

We use an observation about a planted low non-donor \(q=(a^n+1)/C\) with \(c=0\), as occurs for a sole recipient or a lower primitive layer. Then \(q^f+1=2p^k\). Since \(q\) has cost one and \(p\) is primitive at order \(2f\), \(f\) cannot be odd. Thus \(f\) is a power of two, and \(k=1\) for \(f\ge4\) by Yamada. For \(f=2\), writing \(n=3N+i\) and \(Y=a^N\) makes \(p^k\) a polynomial \((((a^iY^3+1)/C)^2+1)/2\) with six simple roots. Schinzel–Tijdeman again gives \(k=1\) eventually. Hence \(p=(q^f+1)/2\), \(p\equiv1\bmod a\), and \(q\nmid p+1\). [Yamada](https://publikacio.uni-eszterhazy.hu/3296/1/AMI_47_from211to218.pdf#page=5) · [Schinzel and Tijdeman](https://matwbn.icm.edu.pl/ksiazki/aa/aa31/aa3129.pdf#page=1)

### A sole fixed recipient is impossible

A sole recipient has valuation one and equals \((a^m+1)/C\) by the first primitive-layer result. If it is \(z\), then \(z+1\) is a power of two, impossible by [Yu's estimate](erdos1052-width4-two-repeated-odd.md) for a planted prime.

If it is \(q\), the observation gives \(p=(q^f+1)/2\). Since \(p\equiv1\bmod a\), \(b=0\). Since \(q\nmid p+1\), \(p+1=2z^i\) with \(i\ge1\). Here \(\gamma=0\); LTE gives \(z^{g-i}\le e\), so \(p^{e-1}/(2e)\le q^j\le q^f=2p-1\), impossible for \(e\ge3\) and growing \(p\).

If it is \(p=(a^m+1)/C\), then \(p+1\) has cost one and is supported on just one of \(q,z\) among odd primes. Both cannot divide it, since \(p^e+1\) needs a moving primitive recipient at order \(2e\), and \(a\) cannot divide \(p^e+1\). Thus \(p+1=2B^i\) with \(B=q\) or \(z\). Grouping \(m\bmod3\) in \(B^i=(a^m+C+1)/(2C)\), Schinzel and Tijdeman give \(i=1\) eventually. If \(B=z\), then
\[
2C(z+1)=a^m+3C+1.
\]
In particular \(a\nmid z+1\). The prime \(q\) is primitive at order \(2g\), so \(z+1=2^h\), contrary to Yu's 2-adic estimate for the displayed equation. If \(B=q\), then \(q=(p+1)/2\). If \(f\) is odd, primitivity of \(p\) gives \(q+1=2a^s\), contrary to \(4C a^s=a^m+3C+1\), since the right side is prime to \(a\) and grows. Otherwise \(f\) is a power of two because a smaller layer would have fixed primitive support. With \(c>0\) the order at \(a\) bounds \(f\). With \(c=0\), Størmer–Ljunggren gives \(k\le2\) eventually and \(q\asymp p\) also bounds \(f\). But \(p\mid q^f+1\) then gives \(p\mid2^f+1\), impossible.

### The two low moving bases cannot both receive from the fixed row

If \(\alpha,\beta\ge1\), then \(\gamma=b=c=0\). Thus \(q^f+1=2p^k\) and \(f\) cannot be odd, since \(q\) has cost one and \(p\) is primitive at order \(2f\). Consequently \(f\) is a power of two and \(k\le2\) eventually. As above, \(p+1\) must be \(2q^i\) or \(2z^i\), with \(i\ge1\). If \(p+1=2q^i\), the identity
\[
q^{f-ik}=2^{k+1}(p/(p+1))^k-q^{-ik}
\]
is impossible for growing \(q\) and \(k\le2\). Otherwise \(q\) must be primitive at order \(2e\), so \(j\ge1\). Then \(f\ge j+w+\beta\ge3\), hence \(f\ge4\) and \(k=1\). LTE gives \(z^{g-i}\le e\), and \(p^{e-1}/(2e)\le q^j\le q^f=2p-1\) is again impossible.

### The fixed exponent is not a prime square

If \(m=\ell^2\), the two primitive layers have distinct recipients. The lower prime is \((x+1)/C\) with \(x=a^\ell\), and the upper prime is raised to a power equal to \((x^\ell+1)/(x+1)<x^{\ell-1}\). The lower prime cannot be \(z\), since \(z\) receives from \(a\) here and its Mersenne equation is prohibited by Yu. Thus \(z\) is upper, \(z^\gamma<x^{\ell-1}\), and the lower prime is \(q\) or \(p\).

If \(q\) is lower, the planted non-donor observation gives \(p\equiv1\bmod a\), so \(b=0\). Neither \(q\) nor \(z\) can supply \(a\) either. Thus \(D\ge a^m\), whereas \(D=O_a(z)\) and \(z\le z^\gamma<a^m/x\). If \(p\) is lower, \(p+1=2B^i\) for \(B=q\) or \(z\) by the same primitive-support constraints as for a sole planted donor. The proofs there use only the planted identity with exponent \(\ell\), the form of the non-donor equation, and primitivity of \(q\) at order \(2g\); they exclude both \(B=q\) and \(B=z\) here as well.

### The second fixed recipient cannot be the non-donor

It remains to consider \(\gamma,\beta\ge1\), \(\alpha=0\). Here \(c=d=0\), \(z+1=2^h\), \(z^g+1=(z+1)q^w\), and \(q^f+1=2p^k\). As above, \(f\) is even and a power of two and \(k\le2\). Also \(q\nmid p+1\), since \(q\mid p+1\) would give \(q\mid2(-1)^k-1\). Write \(p+1=2a^s z^i\). From \(j+w+\beta\le f\),
\[
q^j z^{g-\gamma}
< (z+1)q^{f-\beta}/z^\gamma,
\qquad
p^e+1< 4C(z+1)p^k ,
\tag{3}
\]
where the second inequality uses \(a^m+1=Cq^\beta z^\gamma\), \(a^b\le a^m\), and \(q^f<2p^k\). Thus \(p=O_a(z)\), since \(e\ge3\) and \(k\le2\).

If \(i>0\), then \(i=1\) eventually by \(p=O_a(z)\), and \(p\asymp_a z\). Inequality (3) then forces \(e-k=1\), so \(e=3,k=2\) and \(f=2\) by Yamada. But \(z\mid p+1\) forces the moving primitive recipient of \(p^e+1\) to be \(q\), hence \(j\ge1\) and \(f\ge j+w+\beta\ge3\).

If \(i=0\), then \(p+1=2a^s\le2a^m\). Thus \(f=O_a(m)\) from \(q^f+1=2p^k\), and eliminating that equation in the fixed successor gives
\[
\frac{C^f(z+1)^{\gamma f}(2(p+1)^k)^\beta}{a^{mf}}
=(1+a^{-m})^f(1+1/z)^{\gamma f}
(1+1/p)^{k\beta}(1+q^{-f})^\beta .
\]
This is a positive fixed-base logarithmic form with polynomial coefficients in \(m\). Since \(q^f\ge p\) and \(p=O_a(z)\), its logarithm is \(O_a(m^{O_a(1)}/p)\), so \(p\) is polynomial in \(m\). Then \(q^f<2p^k\) is polynomial. The equation \(z^g+1=(z+1)q^w\) with \(w\le f\) makes \(z^g\) polynomial too, since \(z^{g-1}\le2q^w\) and \(g\ge3\). Now \(a^m+1=Cq^\beta z^\gamma\) is polynomial, a contradiction.

Thus \(m\) is prime and the exact fixed recipients in (2) are \(p,z\), with \(\alpha,\gamma>0\), \(\beta=b=d=0\). The moving high prime \(z\) is Mersenne.

## An odd non-donor exponent forces the high prime into the donor baseline

In the surviving configuration, \(p^e\) cannot return to \(a\), so \(p+1\) is either \(2q^i\) or \(2z^i\), with \(i\ge1\). Both moving primes cannot occur in \(p+1\) since \(p^e+1\) needs a moving primitive recipient at order \(2e\). Suppose \(p+1=2q^i\) and \(f\) is odd. Then \(q+1=2a^s\) with \(s\ge1\), since \(p\) is primitive at order \(2f\). If \(f\) is composite, every proper divisor \(d_0>1\) needs a primitive prime at order \(2d_0\); it can only be \(a\). This bounds composite \(f\). Hence \(a^{v_a(f)}=O_a(1)\), and LTE gives \(a^c=a^s a^{v_a(f)}=O_a(q)\).

The transfer is \(D\ge a^{m-c}\) because only \(q\) can supply \(a\). As \(D=O_a(z)\) and \(a^m+1=Cp^\alpha z^\gamma\), this gives \(p^\alpha z^{\gamma-1}=O_a(a^c)=O_a(q)\). With \(p+1=2q^i\), it forces \(i=\alpha=\gamma=1\). Thus \(p=4a^s-3\) and \(a^m+1=C p z\). Reducing this last identity modulo \(a^s\), and using \(z+1=2^h\), gives
\[
3C2^h\equiv 3C-1\bmod a^s.
\]
This is already impossible for \(a=3\). Otherwise \(a\nmid3C(3C-1)\). [Yu's estimate](https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf#page=3) on the fixed bases \(2,3C/(3C-1)\) gives \(s=O_a(1+\log h)=O_a(1+\log m)\). So \(p\) is polynomial in \(m\), while \(z=(a^m+1)/(Cp)\) is exponential. But \(C p 2^h=a^m+Cp+1\), and Yu at the two bases \(a,-1/(Cp+1)\), with the latter of height \(O_a(1+\log m)\), bounds \(h=O_a((1+\log m)^2)\). This contradicts \(z+1=2^h\) growing exponentially in \(m\).

## The final configuration

We now have
\[
a^m+1=C p^\alpha z^\gamma,\qquad
p^e+1=2q^j z^{g-\gamma},\qquad
q^f+1=2a^c p^k,\qquad
z^g+1=(z+1)q^w,\quad z+1=2^h ,
\tag{4}
\]
where \(\alpha,\gamma,k,w\ge1\), \(e,g\ge3\) are odd, and \(p,q\) are the two cost-one moving rows. The only possible supplier of \(a\) among them is \(q^f\). The valuation balance gives \(D\ge a^{m-c}\); the dyadic cost gives \(D<4C(z+1)\). Also \(p+1=2B^i\) with \(i\ge1\), where \(B\) is exactly one of \(q,z\). Both cannot occur at order two because a moving prime must occur at order \(2e\).

### The high prime cannot be polynomial in the fixed exponent

Suppose \(j\ge1\) and \(z\) is polynomial in \(m\). Then \(D=O_a(z)\) is polynomial, so \(c=m-O_a(1+\log m)\). In particular \(c>0\). If \(f\) is even, it must be a power of two: any smaller primitive layer of \(q^f+1\) would have fixed support, since \(p\) is primitive at order \(2f\). Thus \(2f=\operatorname{ord}_a(q)\) and \(f\) is bounded in terms of \(a\). Equation (4) makes \(q\) exponential in \(m\). If \(f\) is odd, the primitive order at \(p\) gives \(q+1=2a^s\). Each proper divisor \(d_0>1\) of \(f\) would require a primitive prime \(a\) at order \(2d_0\), since \(p\) is primitive at order \(2f\). Thus composite \(f\) is bounded, and \(v_a(f)=O_a(1)\) also for prime \(f\). LTE gives \(c=s+v_a(f)\), again making \(q\) exponential in \(m\).

By (4), \(j,w\ge1\) now make both \(p^e\) and \(z^g\) exponential in \(m\); so are \(q^f\) and \(a^m\). But the exact abundance identity gives
\[
4C(z+1)-D
=D\bigl((1+a^{-m})(1+p^{-e})(1+q^{-f})(1+z^{-g})-1\bigr).
\]
The right side tends to zero because \(D\) is polynomial in \(m\). The left side is a positive integer, a contradiction.

### The donor baseline contains the high prime

If \(p+1=2z^i\), then \(q\) must be primitive at order \(2e\) and hence \(j\ge1\). Comparing fixed powers gives the exact equality
\[
\frac{C 2^\alpha(z+1)^{i\alpha+\gamma}}{a^m}
=(1+a^{-m})(1+1/p)^\alpha(1+1/z)^{i\alpha+\gamma}.
\]
Its positive log is \(O_a(m^{O_a(1)}/z)\) since \(p\ge z\). Its coefficients on the fixed bases \(2,a\) are polynomial in \(m\): in particular \(i\log z=\log((p+1)/2)\) and \(p^\alpha z^\gamma=(a^m+1)/C\). Hence \(z\) is polynomial in \(m\) by Matveev, which was just excluded.

### The donor baseline contains the non-donor

Suppose \(p+1=2q^i\). The preceding odd non-donor argument excludes odd \(f\). For even \(f\), a smaller cyclotomic layer of \(q^f+1\) would have fixed primitive support, so \(f\) is a power of two. If \(c=0\), Størmer–Ljunggren gives \(k\le2\) and \(q^f+1=2p^k\); the identity \(q^{f-ik}=2^{k+1}(p/(p+1))^k-q^{-ik}\) is impossible for growing \(q\). Thus \(c>0\) and \(f\) is bounded by the order at \(a\). Also \(1\le i\le j<f\) and \(k=O_a(1)\): the bound on \(k\) follows from \(p=2q^i-1\ge q\) and \(p^k<q^f+1\).

Put \(L=f-ik\). Since \(q^f\ge p^k\) and \(p+1=2q^i\), \(L>0\); otherwise \(p+1\ge2p\). Eliminating \(q\) gives
\[
p^L=2^{f+i}a^{ci}\bigl(1-(2a^c p^k)^{-1}\bigr)^i(1+1/p)^{-f}.
\]
Using this in the fixed successor yields
\[
\frac{C^L 2^{(f+i)\alpha} a^{ci\alpha}(z+1)^{\gamma L}}{a^{m L}}
=(1+a^{-m})^L (1+1/z)^{\gamma L}
 (1+1/p)^{f\alpha}\bigl(1-(2a^c p^k)^{-1}\bigr)^{-i\alpha}.
\]
The log is positive and \(O_a(m^{O_a(1)}/\min(p,z))\). The left side uses only the fixed bases \(2,a\) with coefficients polynomial in \(m\). Hence either \(p\) or \(z\) is polynomial in \(m\) by Matveev. Since \(j\ge i\ge1\), the latter case is already excluded.

If \(p\) is polynomial in \(m\), so is \(q\), and bounded \(f\) makes \(c=O_a(1+\log m)\) by (4). It follows from \(a^{m-c}\le D<4C(z+1)\) that \(z\) is exponential in \(m\). The same inequality and \(a^m+1=C p^\alpha z^\gamma\) give \(p^\alpha z^{\gamma-1}=O_a(a^c)\), polynomial in \(m\). Thus \(\gamma=1\) and \(p^\alpha\) is polynomial in \(m\). From \(z+1=2^h\) we get
\[
C p^\alpha 2^h=a^m+C p^\alpha+1 .
\]
[Yu's estimate](https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf#page=3) at \(a,-1/(C p^\alpha+1)\) gives \(h=O_a((1+\log m)^2)\), contradicting that \(z\) is exponential in \(m\). This exhausts the final configuration.


## Consequence for bounded width

The [classification at width at most three](erdos1052-at-most-three-residual-rows.md) and the transfer bound here imply that any sequence with unbounded binary transfer eventually has at least five residual rows. For width at most four, the [fixed-transfer enumeration](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite) then gives a finite set of possible residual tuples. A tuple does not determine the simple binary forest or the exponent of two. Finiteness of complete numbers within a fixed transfer still has the open [binary-forest escape cases](erdos1052-fixed-transfer-dichotomy.md#the-escape-dichotomy).
