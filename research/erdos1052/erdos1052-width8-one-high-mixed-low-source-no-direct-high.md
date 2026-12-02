# The low simple donor cannot reach the high base only through its child

Take the [three-repeat fixed width-eight set](erdos1052-width8-three-repeats.md), with an even row $a^e$, a low odd row $b^g$, and a high row $c^f$. The [other low-donor topology](erdos1052-width8-one-high-mixed-low-source-direct-high.md) has been excluded, so suppose $b^g$ supplies the simple row $s$ and does not directly supply $c$. This case is also impossible.

The even row cannot send to $c$ and the simple column is already filled. Thus $a^e$ sends only to $b$. The low odd row needs a second recipient besides $s$, so it also sends to $a$. By strong connectivity, $s$ sends to $c$, the only possible supplier of $c$ within the fixed set. Write the equations
\[
 a^e+1=2b^i,\qquad b^g+1=2s a^j,\qquad
 s+1=2^z a^u b^v c^w,\qquad
 c^f+1=2^d a^p b^q ,
\]
where $i,j,w>0$ and $j+u+p\le e$. The singleton exponent $e$ is a power of two. At $b$ exactly one of $a,s$ is in the baseline, and the sole recipient outside it forces $g$ prime.

## The baseline of $b$ uses $a$

Here $b\equiv-1\pmod a$ gives $1\equiv 2(-1)^i\pmod a$, so $a=3$ and $i$ is odd. [Cohn's lemma](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FC63F15647E84273C77B910D003C0192/S0017089500031207a.pdf/perfect_pell_powers.pdf#page=1) gives $i=1$ since the higher exception has $a=239$. Then $b+1=(3^e+3)/2$ has valuation one at 3 and only odd support 3, giving $b=5,e=2$. If $g=3$, the quotient at 5 gives $s=7$, which has no odd output. Otherwise $g\ge5$ and $s=(5^g+1)/6\equiv1\pmod4$, so $z=1$. The total cost is $d+3\ge16$ by the fixed-transfer screen, whence $c\ge8191$. Since $s$ supplies $c$, we also have $s\ge2c-1$. The four-row abundance satisfies
\[
 A_S\le(1+1/9)(1+1/5^5)(1+1/(2c-1))(1+1/c^3)<8/7.
\]

The high row is saturated by $s$. For if $w<f$, the deficit $D$ includes $c$, and writing $c+1=2^dH$ with $H$ odd gives
\[
 D/c=\frac{8(c+1)}{Hc A_S}.
\]
For $H=1$ this lies strictly between 7 and 9, impossible for an odd integer. With $H\ge3$ it is below three, hence one. But then $A_S=8(c+1)/(Hc)$ is above $8/7$ for $H\le7$, and below one for $H\ge9$. This proves $w=f$.

Also $s\equiv1\pmod5$, so $v=0$. Since $j=1$ and $e=2$, the capacity gives $p+u\le1$. In $c^f+1=2^d3^p5^q$ both $p,q$ are positive: neither base 3 nor base 5 can be a sole recipient of a repeated high row, since it would need primitive order $2f\ge6$. Thus $p=1,u=0$. Now $5^g+7=12c^f$ and $c^f+1=2^d\cdot3\cdot5^q$ give $5^g+19=36\cdot2^d5^q$, impossible modulo 5.

## The baseline uses $s$

Here $b+1=2s$ and $H_g(b)=(b^g+1)/(b+1)=a^j s^\epsilon$ by lifting, where $\epsilon=1$ exactly at $g=s$. At $i=1$ we have $a^e=2b-1$. The pure quotient $\epsilon=0$ overflows because $H_g(b)\ge b^2-b+1>2b-1$. If $g=s\ge5$, then $H_g(b)>b^{g-2}\ge b^3$, while $a^j s\le(2b-1)(b+1)/2<b(b+1)$. Thus $s=3,b=5,a=3,e=2,g=3$. This is inconsistent with $H_3(5)=21=3a^j$ since $a=3$.

At $i=2$, the [quartic argument](erdos1052-width8-zero-high-even-common-recipient.md) gives $e=2$ and $a<\sqrt2\,b$. If $\epsilon=0$, square exclusion makes $j$ odd and hence one, again too small for the quotient. [Bennett and Levin, Proposition 1](https://arxiv.org/pdf/1312.4037) If $g=s\ge7$, then $H_g(b)>b^{g-2}\ge b^5$, whereas $a^j s<2b^2s=(b+1)b^2$. Thus $s=3$ or 5. The latter gives composite $b=9$; the former cannot supply $c$.

The exceptional higher input valuation from Cohn is $(a,e,b,i)=(239,2,13,4)$. Here $a$ would be the primitive recipient of the prime exponent $g$ at $b$, but the exact order of 13 modulo 239 is $238=2\cdot7\cdot17$, not twice a prime. This excludes the last input valuation, and therefore the simple donor cannot be the low odd row.

~~~python
from fractions import Fraction as F
c = 8191
assert F(10,9)*F(5**5+1,5**5)*F(2*c,2*c-1)*F(c**3+1,c**3) < F(8,7)
assert 8*(c+1) < 9*c
assert 5**3+1 == 6*21
assert pow(13,238,239) == 1
assert all(pow(13,238//p,239) != 1 for p in (2,7,17))
~~~
