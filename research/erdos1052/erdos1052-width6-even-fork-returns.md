# Mersenne grandchildren in the width-six even fork

In the [even single-child fork](erdos1052-width6-even-tree.md#one-direct-child-with-two-grandchildren), suppose the odd transfers to the two fixed physical rows are all powers of 3. Use $p^e\to q\to\{s,t\}$, where $p$ grows, $e$ is even, and $q,s,t$ are growing simple primes. The existing fork argument excludes a return by $q$ and simultaneous returns by $s,t$.

Since $p\ne3$, $p^e+1\equiv2\pmod3$. Thus its exterior factor is one and $q=(p^e+1)/2\equiv1\pmod3$. The exterior factor from $q$ is also one, so $q+1=2st$. Write $x=p^{e/2}$; then $x^2+3=4st$. For either growing prime $l=s,t$, quadratic reciprocity gives $(\frac{-3}{l})=(\frac{l}{3})=1$, hence $l\equiv1\pmod3$. Therefore neither grandchild can supply 3. All growing-to-fixed exterior factors are one.

In particular every nonreturning grandchild is a Mersenne prime, with odd prime dyadic cost for a sufficiently large row. If just $s$ returns, write $s=2^c p^v-1$ and $t=2^d-1$. Then

$$p^v\bigl(2^{c+2}(2^d-1)-p^{e-v}\bigr)=2^{d+2}-1.$$

Here $v\le e$ by the incoming bound. In particular $\operatorname{ord}_p(2)\mid d+2$ is odd, so the binary row itself cannot supply $p$. Also $k=(2^{d+2}-1)/p^v$ is coprime to $t$, since $\gcd(d,d+2)=1$. These restrictions still allow indirect binary supply.

## Quadratic separation of the two Mersenne costs without a return

If neither grandchild returns, write them as $2^c-1,2^d-1$ with $c<d$ distinct growing odd primes. We show that for every $\epsilon>0$, eventually

$$ d>(1-\epsilon)c^2.$$

The proof uses the square identity alone, once the grandchildren are known to be Mersenne. Put $M=2^{(c+d)/2+1}$. Then

$$x^2=M^2-2^{c+2}-2^{d+2}+1=1-4\cdot2^c+2^{d+2}(2^c-1).$$

Thus $x/M\to1$. Also $x^2\equiv1\pmod{2^{c+2}}$ gives $x\equiv\pm1\pmod{2^{c+1}}$, since exactly one of $x-1,x+1$ has dyadic valuation one.

First rule out any subsequence with $d/c\to\tau<3$. The positive difference $M-x=(2^{c+2}+2^{d+2}-1)/(M+x)$ is $O(2^{(d-c)/2})=o(2^{c+1})$. Since $2^{c+1}\mid M$, its congruence forces $M-x=1$ eventually. But $2M=2^{c+2}+2^{d+2}$ is impossible by $2^{(c+d)/2}<2^c+2^d$.

For larger separations let $C_k=\binom{2k}{k}/(k+1)$ be the Catalan numbers. At $z=2^c$, define the integer

$$S_j=1-2\sum_{i=1}^{j}C_{i-1}z^i,\qquad j\ge1.$$

The identity $(1-2\sum_{i\ge1}C_{i-1}z^i)^2=1-4z$ holds in formal power series by the Catalan recurrence. Thus $S_j^2\equiv1-4z\pmod {2^{(j+1)c}}$. Put $m=\min(d+2,(j+1)c)$. The square identity gives $x^2\equiv S_j^2\pmod {2^m}$. Both are odd, so $x\equiv\pm S_j\pmod {2^{m-1}}$. If $x+|S_j|<2^{m-1}$, this forces $x=|S_j|$.

If $d/c\to3$, take $j=2$. Then $m/c\to3$, while $\log_2 x/c\to2$ and $|S_2|\sim2^{2c+1}$. Hence $x=|S_2|$ eventually. Comparing to $x\sim M$ gives $2^{(d-3c)/2}\to1$, so $d=3c$ eventually, contradicting primality. For a finite limit $\tau>3$, choose an integer $(\tau+1)/2<j<\tau$; the interval has length greater than one. Then $jc>(d+c)/2+\Omega(c)$ and $m-jc=\Omega(c)$. Thus $x=o(|S_j|)$ and $x+|S_j|=o(2^{m-1})$. This is a contradiction. It follows that $d/c\to\infty$ in any surviving family.

Finally suppose $d\le(1-\epsilon)c^2$ along a subsequence and set $j=\lceil(d+c)/(2c)\rceil+1$. Then $jc\ge(d+c)/2+c$, and $(j+1)c<d$ eventually since $d/c\to\infty$. Hence $m=(j+1)c$. Using $1\le C_i\le4^i$ and summing a geometric upper bound gives $2^{jc}\le|S_j|\le 2^{jc+2j+2}$. Here $2j\le(1-\epsilon)c+5$, so $|S_j|=o(2^{m-1})$. Also $x=o(|S_j|)$ by the choice of $j$. Their square congruence yields the same contradiction. This proves the claimed quadratic separation. It leaves arbitrarily large ratios $d/c^2$ and the one-return case open.
