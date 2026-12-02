# Excluding zero high repeated rows at width eight

Take a fixed width-eight set with three low-cost repeated rows and a high simple row $s$. The [least-base argument](erdos1052-width8-zero-high-least-base.md) gives an even least repeated exponent, and an odd repeated donor $a^e$ supplies $s$. The [singleton exclusions](erdos1052-width8-zero-high-even-singleton-chains.md) force a branching even row, and the [baseline argument](erdos1052-width8-zero-high-outside-baseline.md) excludes $s\mid a+1$. We show that the remaining case is impossible.

## The odd donor has prime exponent

Since $a$ is low and $e$ is odd, $a\equiv1\pmod4$. The quotient
\[
 H_e(a)=\frac{a^e+1}{a+1}
\]
is therefore $1\bmod4$. It contains the simple factor $s\equiv3\pmod4$, so it also requires a repeated base $x\equiv3\pmod4$ with odd quotient valuation. There is exactly one such base among the other repeated rows. With one even exponent, the other odd low base is $1\bmod4$. With two even exponents, the branching even row supplies the other even row, which is therefore $1\bmod4$.

The baseline $a+1$ has a nontrivial odd factor since $a\equiv1\pmod4$. As $s$ lies outside it, at most two recipients are outside the baseline. Bang–Zsigmondy gives a distinct primitive recipient at order $2t$ for each divisor $t>1$ of $e$. Thus $e$ is prime or $e=\ell^2$ for an odd prime $\ell$. To exclude the square, first suppose $x\mid a+1$. Then lifting gives $v_x(H_e(a))=v_x(e)$, which cannot be odd and positive for a square $e$. If $x\nmid a+1$, the two primitive recipients at $e=\ell^2$ must be $s,x$, one for each of $H_\ell(a)$ and $H_\ell(a^\ell)$. A nonbaseline prime cannot occur in both factors: it would divide $\ell$ by reducing the second factor modulo the prime, but $\ell\mid H_\ell(a)$ would require $a\equiv-1\pmod\ell$ by Fermat's congruence. Therefore the factor containing $s$ has no other divisor $3\bmod4$. This contradicts that both alternating quotients are $1\bmod4$.

So $e$ is prime, and whenever $x\mid a+1$ we have $e=x$ by lifting and the odd quotient valuation.

## Two even exponents

Call the even branching base $x$ and the other even base $y$. They satisfy $x\equiv3\pmod4$, $y\equiv1\pmod4$. Indeed the branching row supplies $y$, and the quotient argument needs a base $3\bmod4$. No even row can supply $x$, so $y$ can only supply $a$: the simple row's supplier is already fixed. Write
\[
 x^F+1=2a^i y^j,\qquad y^G+1=2a^u
\]
with $i,j,u>0$, $j\le G$ and $i+u\le e$. The singleton exponent $G$ is a power of two by the primitive layers. [Cohn's lemma](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FC63F15647E84273C77B910D003C0192/S0017089500031207a.pdf/perfect_pell_powers.pdf#page=1) gives $u\in\{1,2\}$ because the higher-power exception would make $y=239\equiv3\pmod4$.

If $u=1$, then $a+1=(y^G+3)/2$, which cannot be divisible by $y$. Thus its sole odd baseline factor is $x$, so $a+1=2x^\mu$, $e=x$, and $y^G+3=4x^\mu$. Even $\mu$ gives the trivial square difference of three and forces $y^{G/2}=1$. The [classification of $X^2+3=4Y^\mu$ for odd higher powers](https://arxiv.org/pdf/1812.11874) (Proposition 3.1) shows that the only possibility with $\mu>1$ would be $y=37,G=2,x=7,\mu=3$. This makes $a=685$ composite. Thus $\mu=1$, $a=2x-1$ and $y^G=4x-3$. Reducing the branch equation modulo $x$ gives $2(-1)^i y^j\equiv1$. Raise this to the even exponent $G$ to obtain
\[
 x\mid 2^G(-3)^j-1 .
\]
For $y\ge13$, we have $x=(y^G+3)/4>6^G+1$ for every $G\ge2$, contradicting $j\le G$. The only smaller possible base $y\equiv1\pmod4$ is 5. For $G\ge4$, the power-of-two exponent gives $5^G\equiv1\pmod{16}$ and hence $x\equiv1\pmod4$, contrary to the branching base. Therefore $G=2,y=5,x=7,a=13$. Reduction of $7^F+1=2\cdot13^i5^j$ modulo 7 forces $j=2$ and $i$ even. The capacity at $a$ gives $i\le6$, whence $F<10$. Modulo 25, $7^2\equiv-1$ gives $F\equiv2\pmod4$, so $F=2$ or 6. The corresponding ratios $(7^F+1)/50$ are 1 and $13\cdot181$, neither allowed.

If $u=2$, the [quartic argument](erdos1052-width8-zero-high-even-common-recipient.md) gives $G=2$ and $y^2=2a^2-1$. Here $y>a+1$ because $a\ge5$, so the only odd factor of the baseline is again $x$. Put $a+1=2x^\mu$. We have $e=x$, $a\equiv-1\pmod x$, and $y^2\equiv1\pmod x$. The branch equation modulo $x$ gives $1\equiv\pm2$, so $x=3$. Consequently $i+u\le e=3$ gives $i=1$, and $j\in\{1,2\}$. In either case $y^j\equiv1\pmod{3^\mu}$: for $j=2$ this follows from $y^2=2a^2-1$, and for $j=1$ the branch equation first gives $y\equiv1\pmod3$, fixing the positive square-root class modulo $3^\mu$. Thus $3^F+1=2ay^j\equiv-2\pmod{3^\mu}$. If $\mu\ge2$, this contradicts $3^F+1\equiv1\pmod9$. If $\mu=1$, it gives $a=5,y=7$, contrary to $y\equiv1\pmod4$. Both cases are excluded.

## One even exponent

Let $b^f$ be the only even row, so $b$ is the least repeated base and the branching base $x\equiv3\pmod4$. Let $c^g$ be the other odd low row. It supplies both $a,b$, with one in the baseline and one outside it, and $g$ is prime by the distinct higher primitive layers. If the baseline at $c$ were supported on $a$, then the quotient $H_g(c)$ would be $b^v$ except for an extra factor of $a$ when $g=a$. Without the extra factor, $v$ is even by $H_g(c)\equiv1\pmod4$, so the quotient would be an impossible square at the negative argument $-c$. [Bennett and Levin, Proposition 1](https://arxiv.org/pdf/1312.4037) With $g=a$, the primitive order at $b$ gives $2a\mid b-1$, contrary to $b<a$.

Thus $c+1=2b^r$. The quotient $H_g(c)$ is $a^u$, apart from an extra factor $b$ if $g=b$. This extra factor is impossible modulo 4 since $a\equiv1\pmod4$, $b\equiv3\pmod4$. Hence $H_g(c)=a^u$ with $u$ odd by the same square exclusion. We have $H_g(c)\equiv1\pmod c$, so $c\mid a+1$ is impossible. The odd baseline at $a$ must be $b$ alone, giving $a+1=2b^\mu$ and $e=b$.

The branch equation $b^f+1=2a^i c^j$ modulo $b$ now gives $1\equiv2(-1)^{i+j}$ and hence $b=3$. Since $i+u\le e=3$ and $u$ is odd, we get $u=1$. The remaining equations are
\[
 c=2\cdot3^r-1,\qquad a=H_g(c),\qquad a+1=2\cdot3^\mu.
\]
They are a subcase of the [low simple child calculation at base 3](erdos1052-width8-two-repeats.md#low-simple-child). For completeness, the following is an independent replay at the one possible base.

Because $a>c$, we have $\mu>r$ and the alternating sum gives $g\equiv-1\pmod{3^r}$. Oddness of $g$ implies $g\ge2\cdot3^r-1=c$. The equation is $c^g+c+2=4\cdot3^{r+\mu}$. In the positive form $4\cdot3^{r+\mu}c^{-g}-1=(c+2)c^{-g}$ the coefficient bound is $2g^2$, by $r+\mu<g\log_3 c$ and $c\le g$. The degree-one three-argument [Matveev estimate](https://www.mathnet.ru/eng/im314) yields
\[
 g<2+1.5\cdot10^{11}(1+\log(2g^2)),
\]
using logarithmic heights $\log2,\log3,\log c$. At $g=2^{50}$ the right side is below $g$ and its ratio to $g$ decreases thereafter. Thus $g<2^{50}$ and $r\le31$.

If $\mu\ge64$, lift the congruence $(-c)^g\equiv c+2\pmod{3^{r+64}}$. Each next digit is determined since $v_3(-c-1)=r$ and $v_3((-c)^{3^k}-1)=r+k$. The exponent classes all have least representatives above $2^{50}$. If $\mu<64$ then $a+1<2\cdot3^{64}<2^{103}$ and $a>c^{g-2}$ gives $g<80$. The direct check is empty.

~~~python
assert (37**2+1)//2 == 685 and 685 % 5 == 0
assert 50*13**6 < 7**10
assert [(7**f+1)//50 for f in (2,6)] == [1,13*181]

residues = []
for r in range(1,32):
    c = 2*3**r-1
    target = c+2
    g0 = 0
    for bit in range(64):
        scale = 3**(r+bit)
        modulus = 3*scale
        old = pow(-c,g0,modulus)
        derivative = (pow(-c,3**bit,modulus)-1)//scale % 3
        assert (target-old)%scale == 0 and derivative != 0
        digit = ((target-old)//scale * pow(derivative,-1,3)) % 3
        g0 += digit*3**bit
        assert pow(-c,g0,modulus) == target%modulus
    residues.append(g0)

    for g in range(3,80,2):
        a = (c**g+1)//(c+1)
        odd = (a+1)//2
        while odd % 3 == 0:
            odd //= 3
        assert odd != 1
assert len(residues) == 31
assert min(residues) == 7178979843564162746649677 > 2**50
~~~

Both even-exponent patterns are excluded, so there is no fixed width-eight set with three low repeated rows and one simple row.
