# Two high fixed repeats with a singleton recipient

In the [four-repeat fixed set at width eight](erdos1052-width8-four-repeats.md), suppose exactly two repeated rows are high and at least one high row has only one odd recipient. The only possible shape is that both high rows are singleton and send to the same low even row. The calculation below is conditional on the fixed-set reduction and does not exclude that final shape.

Write $H_n(x)=(x^n+1)/(x+1)$ for odd $n$. An odd low row needs two recipients. If it has just two, then exactly one belongs to its baseline $x+1$ and the other is primitive. Its exponent is prime, since each divisor $t>1$ of the exponent gives a distinct primitive order $2t$ by [Bang–Zsigmondy](https://zenodo.org/records/2131326). For a prime exponent, the baseline prime occurs in the quotient to valuation one if it equals the exponent, and to valuation zero otherwise. For any odd exponent, the total part of the quotient supported on baseline primes divides the exponent, by lifting at each baseline prime.

Two short arguments will be used. The exclusions of even powers and of higher powers at the negative base $-3$ come from [Bennett–Levin, Proposition 1](https://arxiv.org/pdf/1312.4037). The negative bases of the low odd rows are outside its exceptional cases because those rows have bases $1\bmod4$.

## Two useful local configurations

Suppose two low odd rows $a^e,b^g$ send to each other, each has one high recipient, and each also receives from a high row. If both baselines are at the high recipients, the odd low bases are $1\bmod4$ and the high bases are $3\bmod4$. Thus $H_e(a)=b^j,H_g(b)=a^k$, with no high factor in either quotient by reduction modulo 4. Square exclusion gives odd $j,k$. The receiving capacities give $e-k,g-j\ge1$, and these two differences are even. Multiplying the two successor equations gives
\[
 a^{e-k}b^{g-j} < (a+1)(b+1),
\]
which is incompatible with $a^{e-k}b^{g-j}\ge a^2b^2$.

Now suppose the mutual pair consists of an even row $x^n$ sending only to a low odd row $y^m$, and the latter sending to $x$ and a high base $z$. Assume a row outside the pair also supplies $x$. This setup forces $(x,y,z)=(7,5,3)$. To prove it, write $x^n+1=2y^i$. Primitive orders force $n$ to be a power of two, since each divisor of the odd part of $n$ gives an order at $y$. [Cohn's lemma](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FC63F15647E84273C77B910D003C0192/S0017089500031207a.pdf/perfect_pell_powers.pdf#page=1) gives $i=1,2$ or $(x,n,y,i)=(239,2,13,4)$. If $i=2$, the [quartic argument](erdos1052-width8-zero-high-even-common-recipient.md) gives $n=2$. Write $j$ for the valuation at $x$ of $y^m+1$, so $j\le n-1$.

If the baseline of $y$ is at $x$, then $y\equiv-1\pmod x$, so $1\equiv2(-1)^i\pmod x$. This gives $x=3$ and odd $i$, hence $i=1$. The baseline $y+1=(3^n+3)/2$ has valuation one at 3 and only odd support 3, giving $y=5,n=2$. Since $H_m(5)\equiv1\pmod4$ and $z\equiv3\pmod4$, its valuation at 3 must be positive to prevent a forbidden pure even power of $z$. This gives $j\ge2$, a capacity violation.

If the baseline is at $z$, then $y+1=2z^r$ and $H_m(y)=x^j z^\epsilon$ with $\epsilon=1$ exactly when $m=z$. At $i=1$ we have $x^n=2y-1$. The pure quotient $\epsilon=0$ exceeds $2y-1$. For $\epsilon=1$ and $m\ge5$,
\[
 H_m(y)>y^{m-2}\ge y^3,\qquad
 x^jz\le(2y-1)(y+1)/2<y(y+1),
\]
so $m=z=3$. The bound $y^2-y+1\le3(2y-1)$ then gives $y=5$ and $x^n=9$, contradicting distinct bases $x,z$.

At $i=2$ we have $n=2,j=1$ and $x<\sqrt2\,y$. If $\epsilon=0$ then $H_m(y)>x$. If $\epsilon=1$ and $y\ge7$, then
\[
 H_m(y)\ge y^2-y+1>\tfrac34y(y+1)>xz.
\]
Thus $y=5$, $x=7$ and $z=3$. The exceptional $i=4$ case has $y=13$ and $z=7$, but the order at $x$ is $\operatorname{ord}_{239}(13)=238$, not twice a prime, excluding it. This proves the claimed reduction.

## The singleton high row sends to the other high row

Label the high rows $c^f$ and $d^t$, with $c$ sending only to $d$. Then $c$ is Mersenne, $H_f(c)=d^q$ with odd $q$, and $f$ is prime. If $d$ is Mersenne, the [singleton Mersenne edge theorem](erdos1052-width8-three-repeats.md#a-singleton-edge-between-mersenne-bases) gives $c^f=27$ and $d=7$. The total cost is seven, below the [finite transfer cutoff](erdos1052-width8-four-repeats.md#finite-transfer-check). If $d$ is not Mersenne it must send to both lows, since it cannot return to $c$.

If both lows are odd, each sends to the other low and to $c$. A baseline at a low peer $b$ would force the exponent at its sender to be $b$. Indeed the primitive quotient at the high recipient $c$ is a square by reduction modulo 4 unless it also contains $b$. Then $c\equiv1\pmod b$ by the primitive order, so $d^q=H_f(c)\equiv1\pmod b$, while $d^t\equiv-1\pmod b$. Raising the last two congruences to $t$ and $q$ respectively gives a contradiction since $q$ is odd. Both low baselines are therefore at $c$, and the first local argument excludes the mutual pair.

If one low is even, it can send only to the odd low, which must send to the even row and to $c$. The second local argument gives $(x,y,c)=(7,5,3)$. Here $H_f(3)=d$ by Bennett–Levin since the source has absolute value three. Since $d$ sends to 5 with odd exponent, we have $d\equiv-1\pmod5$. This gives $3^f+1=4d\equiv1\pmod5$, impossible.

## Both high rows are singleton with different low recipients

Write the edges as $c\to a$ and $d\to b$. Both lows are odd. If one were even, only the odd low could send into either high, yet reciprocity forbids it sending into the high that supplies it. Therefore $a$ sends to $d,b$ and $b$ sends to $c,a$.

A baseline at the other low $b$ would force the exponent of $a$ to be $b$ by the square argument above. The primitive recipient $d$ would then satisfy $d\equiv1\pmod b$, contrary to $d\to b$. Interchanging the roles excludes the other low baseline. The first local argument gives a contradiction.

## Exactly one high row is singleton and sends to a low row

Let $c\to a$ be the singleton edge. The branching row $d$ must send to $c$ and exactly one low. If it sends to both lows, neither low can send to it and there is no incoming edge at $d$.

If $d\to c,b$, then $a$ must be odd and send to $d,b$. If $b$ is even, it only sends to $a$ and the second local argument forces $(b,a,d)=(7,5,3)$. But $c$ cannot have singleton recipient 5 by primitive order $2f\ge6$. If $b$ is odd, it sends to $a,c$. A baseline at the low peer would force the exponent to be that peer, as before. If this happens at $a$, the resulting $d\equiv1\pmod b$ contradicts $d\to b$. If it happens at $b$, then $c\equiv1\pmod a$ contradicts $c\to a$. The first local argument again excludes the two high baselines.

If $d\to c,a$, then $a$ can only send to $b$, so $a$ is even and $b$ is odd. Write
\[
 a^e+1=2b^i,\qquad H_f(c)=a^k,\qquad d^t+1=2^z a^u c^\ell.
\]
We have $a\ge7$ by the primitive order at $a$, and $k,u,\ell\ge1$. The row $b$ sends to $d$ and at least one of $a,c$.

### The row at $b$ does not send to $a$

Its sole recipients are $c,d$. The two high bases are both $3\bmod4$, so the quotient at $b$ requires a positive valuation at its baseline prime to avoid a forbidden square at the primitive recipient. Thus the exponent $g$ of $b$ equals the baseline prime. If the baseline were $c$, the primitive recipient would satisfy $d\equiv1\pmod c$, contrary to $d\to c$. Hence $g=d$, $b+1=2d^r$ and $H_d(b)=d c^m$. As $c$ also receives from $d$, we have $m\le f-1$ and
\[
 c^m\le c^{f-1}<2a^k,\qquad
 H_d(b)<2a^k d\le a^k(b+1).
\]
Here and below $H_f(c)>c^{f-1}/2$ follows directly from its quotient formula.

If $i=1$, then $a^k\le a^{e-1}=(2b-1)/a\le(2b-1)/7$. This yields $H_d(b)<b^2-b+1$, impossible. If $i=2$, the quartic argument gives $e=2$, hence $k=1$ and $a<3b/2$. For $d\ge5$ this yields $H_d(b)<(3/2)b(b+1)<b^3<H_d(b)$. If $d=3$, then $H_3(b)<6a<9b$, so $b=5$ as $b\equiv1\bmod4$. Now $a=7$ and $H_f(c)=7$ forces $c=3$, a collision. In the Cohn exception we have $a=239$, $b=13$, $e=2$, $k=1$ and $d=7$, but $13^5>2\cdot239\cdot7$, again contradicting the quotient bound.

### The row at $b$ also sends to $a$

Write $j=v_a(b^g+1)>0$. The capacity $j+k+u\le e$ gives $e\ge3$, and the singleton even exponent is a power of two. Thus $e\ge4$. Cohn and the quartic argument give $i=1$, so $2b=a^e+1$. As $a\ge7$, the baseline $b+1=(a^e+3)/2$ does not have a factor $a$. It has at least one of $c,d$.

The part of $H_g(b)$ on baseline primes divides $g$. If $d$ contributes no prime factor outside the baseline, the remaining prime factors of $H_g(b)$ give a product at most $a^j c^m$, where $m=0$ if $c$ does not occur outside the baseline. For $m>0$ the two sources of $c$ give $m\le f-1$, so this product is less than $2 a^{j+k}\le2a^e$. If $d$ does occur outside the baseline, then $c$ lies in the baseline. Now $\ell\le f-1$ because $c$ receives from both $b,d$, and the part outside the baseline is at most
\[
 a^j d^t < 2^{z+1}a^{j+u+k}\le2^{z+1}a^e.
\]
Also in this branch
\[
 \frac{d^2}{2}<H_t(d)=\frac{d^t+1}{d+1}
 \le a^u c^\ell <2a^{e-j}.
\]
It follows from $2^z\le d+1$ that in either branch
\[
 \frac{H_g(b)}g <2a^e\big(2a^{(e-1)/2}+1\big)
 <\frac{a^{2e}+3}{12}=\frac{H_3(b)}3.
\]
For the middle inequality, $a^{(e+1)/2}\ge7^{5/2}>100$ gives $a^e>48a^{(e-1)/2}+24$. Finally $H_g(b)/g$ is increasing in odd $g\ge3$ since $H_{g+2}(b)=b^2H_g(b)-b+1>bH_g(b)$ for $b\ge5$. This proves the contradiction.

## Exact checks

~~~python
assert pow(13, 238, 239) == 1
assert all(pow(13, 238 // p, 239) != 1 for p in (2, 7, 17))
assert 7**5 > 100**2
assert 5**2 - 5 + 1 <= 3*(2*5 - 1)
assert all(y*y - y + 1 > 3*(2*y - 1) for y in range(7, 100))
assert all(4*(y*y - y + 1) > 3*y*(y + 1) for y in range(7, 100))
assert 7**2 + 1 == 2*5**2
assert 239**2 + 1 == 2*13**4
assert 13**5 > 2*239*7
~~~
