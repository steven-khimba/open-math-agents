# The high repeated row cannot supply the simple row in the mixed case

Consider the [three-repeat fixed width-eight set](erdos1052-width8-three-repeats.md), with an even row $a^e$, a low odd row $b^g$, and a high row $c^f$. The simple row cannot be supplied by $c^f$.

Suppose it were. The simple row cannot return to its direct high donor by [reciprocity](erdos1052-k3-all-repeated-exclusion.md). The even row cannot supply the high base $c$, so the low odd row must supply it by strong connectivity. Reciprocity then forbids $c$ supplying $b$. Since the low odd row needs at least two recipients and the simple column is already filled, it also supplies $a$. The even row has sole recipient $b$. Write
\[
 a^e+1=2b^i,\qquad b^g+1=2a^j c^k,\qquad
 c^f+1=2^d s a^\ell,\qquad s+1=2^z a^u b^v .
\]
Here $i,j,k>0$, $j+\ell+u\le e$ and $i+v\le g$. The exponent $e$ is a power of two by the primitive layers. The baseline at $b$ has one of $a,c$ and the primitive recipient uses the other. Thus $g$ is prime by the distinct higher layers. Write $H_g(b)=(b^g+1)/(b+1)$.

## The baseline of the low odd row uses $a$

Then $b\equiv-1\pmod a$, and the even row gives $1\equiv 2(-1)^i\pmod a$. Thus $a=3$ and $i$ is odd. [Cohn's lemma](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FC63F15647E84273C77B910D003C0192/S0017089500031207a.pdf/perfect_pell_powers.pdf#page=1) on $X^2+1=2Y^i$ gives $i=1$, since its higher-power exception would make $a=239$. Now $b+1=(3^e+3)/2$ has valuation one at 3 and only odd support 3, giving $b=5$ and $e=2$.

The alternating quotient $H_g(5)$ is a power of $c$ unless $g=3$, when lifting gives an additional copy of 3. In the first case reduction modulo 4 forces a square, which is impossible at negative base by [Bennett and Levin, Proposition 1](https://arxiv.org/pdf/1312.4037). Thus $g=3$, $H_3(5)=21=3\cdot7$, and $c=7$. The row $b^g$ now fills both copies of $a=3$, so $c^f$ and $s$ cannot send to $a$. Since $c^f$ only supplies $s$, we get $s=H_f(7)$, and strong connectivity requires $s\equiv-1\pmod5$. This would give $2^f\equiv1\pmod5$, impossible for odd $f$.

## The baseline uses $c$

Now $b+1=2c^r$ and $H_g(b)=a^j c^\epsilon$, where $\epsilon=1$ exactly when $g=c$. If $a\equiv1\pmod4$, then $\epsilon=0$ by $H_g(b)\equiv1\pmod4$, and $j$ is odd by the square exclusion. If $a\equiv3\pmod4$ and $\epsilon=0$, then $j$ would be even and the square exclusion applies again. Thus in this second case $g=c$ and $j$ is odd.

Cohn gives $i\le2$ except at $(a,e,b,i)=(239,2,13,4)$. In the exception $b+1=14$ gives $c=7$, and the primitive recipient $a=239$ would have order $2g$ for base 13. The exact order is $238=2\cdot7\cdot17$, contrary to $g$ prime.

If $i=1$ then $b=(a^e+1)/2$ and $b^2-b+1>a^e$. Hence $H_g(b)=a^j$ would exceed $a^e$, impossible by $j\le e$. The alternative has $a\equiv3\pmod4$, $g=c$ and primitive order $2c\mid a-1$. But $a^e+3=4c^r$ by the baseline at $b$. Here $a\ne3$, as otherwise this equation would force $c=3$ too. Even $r$ forces $a^{e/2}=1$ by difference of squares. Odd $r>1$ gives only $(a,e,c,r)=(37,2,7,3)$ by the [classification of $X^2+3=4Y^r$](https://arxiv.org/pdf/1812.11874) (Proposition 3.1), contrary to $a\equiv3\pmod4$. Thus $r=1$, which gives $c=(a^e+3)/4>a$ and contradicts $2c\mid a-1$.

If $i=2$, the [quartic argument](erdos1052-width8-zero-high-even-common-recipient.md) gives $e=2$. Then $a^2+1=2b^2$, so $c<b<a<\sqrt2\,b$. As $j$ is odd and $j\le e$, we have $j=1$. The pure quotient $H_g(b)=a$ is too large since $H_g(b)\ge b^2-b+1>a$. The other case is $H_c(b)=ac$. At $c\ge5$ even $b^{c-2}$ exceeds $ac$, so $c=3$. The equation is then $b^2-b+1=3a$, impossible for $b\ge7$ since $a<\sqrt2\,b$. The remaining $b=5$ gives $a=7$, $e=2$, $c=3$ and $g=3$.

At this last tuple, the low odd row supplies one copy of 7, so $\ell\le1$. If $\ell=0$, then $s=H_f(3)$ and $s+1=(3^f+5)/4$. This is indivisible by 5. It is also indivisible by 7 since $3^f\equiv2\pmod7$ would force $f\equiv2\pmod6$. The high group has no return to either other repeated row, contrary to strong connectivity. If $\ell=1$, then $7\mid3^f+1$, so $3\mid f$. The only possible odd recipients are $s,7$, giving $f=3$ or 9 by the distinct primitive layers. The first exponent gives 7 alone as odd output, and $3^9+1=4\cdot7\cdot19\cdot37$ has too many recipients. This removes the last tuple.

~~~python
assert pow(13,238,239) == 1
assert all(pow(13,238//p,239) != 1 for p in (2,7,17))
assert 3**2+1 == 2*5
assert 5**3+1 == 2*3**2*7
assert 7**2+1 == 2*5**2
assert {f for f in range(6) if pow(3,f,7) == 2} == {2}
assert 3**3+1 == 4*7
assert 3**9+1 == 4*7*19*37
~~~
