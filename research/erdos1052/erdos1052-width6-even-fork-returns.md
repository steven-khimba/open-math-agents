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

Finally suppose $d\le(1-\epsilon)c^2$ along a subsequence and set $j=\lceil(d+c)/(2c)\rceil+1$. Then $jc\ge(d+c)/2+c$, and $(j+1)c<d$ eventually since $d/c\to\infty$. Hence $m=(j+1)c$. Using $1\le C_i\le4^i$ and summing a geometric upper bound gives $2^{jc}\le|S_j|\le 2^{jc+2j+2}$. Here $2j\le(1-\epsilon)c+5$, so $|S_j|=o(2^{m-1})$. Also $x=o(|S_j|)$ by the choice of $j$. Their square congruence yields the same contradiction. This proves the claimed quadratic separation. A complementary quadratic norm argument below excludes the remaining no-return range.

## Finiteness of the two-Mersenne square equation

In fact the square equation

$$x^2=4(2^c-1)(2^d-1)-3,\qquad 2\le c\le d,$$

has only finitely many integer solutions. This excludes the no-return fork. The proof uses the norm of an algebraic integer in a quadratic order and works for composite exponents too. It suffices to take $x>0$.

Set $A=2^c$, $s=A-1$, $D=1-4A$ and $K=\mathbf Q(\sqrt D)$, using the embedding with $\operatorname{Im}\sqrt D>0$. Consider

$$\alpha_0=(1+\sqrt D)/2,\qquad \beta=(x+\sqrt D)/2.$$

Their norms are $A$ and $s2^d$. Both have odd trace. The order $R=\mathbf Z[\alpha_0]$ has odd discriminant $D$, so it has odd index in the maximal order $\mathcal O_K$. The polynomial $X^2-X+A$ of $\alpha_0$ splits into distinct linear factors modulo 2. Thus 2 splits in $\mathcal O_K$. Each of $\alpha_0,\beta$ has its entire dyadic norm at just one prime above 2, since divisibility at both primes would force even trace. Take $\alpha$ to be $\alpha_0$ or its conjugate so that $\alpha$ and $\beta$ have positive valuation at the same prime. Write $d=nc+r$ with $0\le r<c$.

The following two algebraic integers have complementary residual dyadic norms:

$$\gamma_n=\beta\bar\alpha^{n}/2^{nc},\qquad \gamma_{n+1}=\beta\bar\alpha^{n+1}/2^d,$$
$$N(\gamma_n)=s2^r,\qquad N(\gamma_{n+1})=s2^{c-r}.$$

Indeed, for $m=n,n+1$ the valuations of $\beta\bar\alpha^m$ at the two primes above 2 are $d,mc$. Division by $2^{\min(d,mc)}$ preserves integrality. The resulting element is also in $R[1/2]$, because $x$ is odd and $\beta\in R$. The odd index gives $\mathcal O_K\cap R[1/2]=R$. Consequently for each $m$ we can write $\gamma_m=(u_m+w_m\sqrt D)/2$ for rational integers $u_m,w_m$. This preserves the factor $\sqrt{|D|}$ in its imaginary part even when $D$ has a large square divisor.

### A polynomial bound on the number of norm divisions

Since $\beta=\alpha^n\gamma_n$, put $z_1=\alpha/\bar\alpha$ and $z_2=\gamma_n/\bar\gamma_n$. The exact identity $z_1^n z_2=\beta/\bar\beta$ differs from 1 by $\sqrt{|D|}/|\beta|\ll 2^{-d/2}$ and is unequal to 1. Both algebraic numbers have degree at most two and absolute logarithmic heights $O(c)$ uniformly in $K$. Indeed, $\alpha$ and $\gamma_n$ are imaginary quadratic algebraic integers with both archimedean absolute values $\sqrt A$ and $\sqrt{s2^r}<2^c$, respectively. Passing to the quotient by the conjugate at most doubles the height.

Take principal complex logs. An integral multiple of $2\log(-1)$ with coefficient $O(n+1)$ adjusts $n\log z_1+\log z_2$ to the principal log of $\beta/\bar\beta$. This nonzero linear form has absolute value $O(2^{-d/2})$ for large $d$. The [Baker–Wüstholz bound for complex logarithmic forms](https://doi.org/10.1515/crll.1993.442.19), with at most three logarithms in degree two, bounds the negative logarithm of its absolute value by $O(c^2\log(2n+2))$. Terms with zero logarithm can be omitted. Since $d\ge nc$, this gives $n\ll c\log(2n+2)$, hence $n\ll c\log(2c)$. In particular bounded $c$ admits only bounded $d$. All constants in this step are absolute and effective.

### The odd norm exponent cannot occur at a small angle

It remains to exclude $c\to\infty$. Let $r_n=r$ and $r_{n+1}=c-r$. The argument of $\alpha$ differs from $\pi/2$ or $-\pi/2$ by $O(A^{-1/2})$, and the argument of $\beta$ differs from zero by $O(2^{-d/2})$. The expression for $\gamma_m$ shows that its argument differs from a multiple of $\pi$ for even $m$, or an odd multiple of $\pi/2$ for odd $m$, by $O((m+1)/\sqrt A)$. This tends to zero because $m\le n+1\ll c\log(2c)$.

For the even index $m$ in $\{n,n+1\}$, the imaginary part therefore gives

$$|w_m|\ll(m+1)2^{(r_m-c)/2}.$$

Here $|\gamma_m|=\sqrt{s2^{r_m}}$ and $|\operatorname{Im}\gamma_m|=|w_m|\sqrt{|D|}/2$. Also $w_m\ne0$: a real algebraic integer in this imaginary quadratic field is a rational integer, whereas $s2^{r_m}$ is not a square since its odd part $2^c-1$ is $3\bmod4$. Thus $2^{c-r_m}\ll(m+1)^2$. For the other, odd index $m'$, write $r'=c-r_m$. The power $2^{r'}$ is now polynomially bounded in $c$.

The angle at $m'$ gives $|u_{m'}|\ll(m'+1)2^{r'/2}$. The norm alone gives $|w_{m'}|\ll2^{r'/2}$. In particular both coefficients are polynomially bounded in $c$. Write $u=u_{m'}$, $w=w_{m'}$. The exact norm equation is

$$4A(w^2-2^{r'})=w^2-u^2-4\cdot2^{r'}.$$

The right side has polynomial size in $c$, while $A=2^c$. Hence the integer $w^2-2^{r'}$ must vanish eventually. Substitution then gives $u^2=-3\cdot2^{r'}$, a contradiction. This proves finiteness. It does not enumerate all finite solutions. For example, $(c,d,x)=(2,3,9),(2,7,39)$ satisfy the equation.

## Exponent descent for a returning grandchild

Suppose $s+1=2^c p^v$, $v\ge1$, and $t+1=2^d$. Write $e=2^a$, as established by the sole direct child argument. The four physical rows $p^e,q,s,t$ give the exact abundance

$$A=(1+p^{-e})(1+1/q)(1+1/s)(1+1/t)=2^{c+d+2}/p^{e-v}.$$

In particular $e>v$. Put $T=\log(2p^e)$. The ordered-row argument used for the [three-row group](erdos1052-width5-two-simple.md#logarithmic-estimates-for-the-group) applies with four physical rows and one repeated base. Before consuming each row, subtract the already consumed log-abundances from $(c+d+2)\log2-(e-v)\log p$. The positive remaining log-abundance is at most four divided by the next row. Matveev gives a bound for the logarithm of that row of the form $O(\log p\log(2T))$ times the product of the logarithmic heights of the already consumed rows. Here all coefficients are $O(T)$, since $p^e$ is the largest row. Four iterations give $T\ll(\log p\log(2T))^8$. In particular $T,e,v,c,d$ are bounded by a fixed power of $\log p$, and $a=O(\log\log p)$.

Choose $L=\lceil e/v\rceil-1$ and $r=e-Lv$, so $1\le r\le v$. Modulo $s$ we have $2^cp^v\equiv1$ and $p^e\equiv-3$. Hence $s\mid p^r+3\cdot2^{Lc}$. Positivity gives

$$2^c p^v-1\le p^v+3\cdot2^{Lc},\qquad v\log_2p\le (L-1)c+O(1).$$

The second inequality follows by dividing the first by $2^c$, using $c\ge1$. Thus $L\ge2$ eventually and $e>2v$. Also $2^{d+2}\ge p^v+1$. The square identity gives $2^{\min(c,d)+2}\mid p^{2^a}-1$, so dyadic LTE gives

$$\min(c,d)\le a+v_2(p^2-1)-3\le a+\log_2(p+1)-2.$$

If $v\ge2$, the lower bound on $d$ therefore makes $c$ the smaller cost for large $p$. Then $c\le(1+o(1))\log_2p$. Substitution in the descent proves $v^2\le(1+o(1))e$. For fixed $v\ge2$, if $e\le v(v+1)$ on a subsequence then $L-1\le v-1$ and the same inequality gives $v\le v-1+o(1)$, a contradiction. Thus eventually $e\ge3v$, also for $v=1$ since $e>2$ and $e$ is a power of two. This assertion follows on every sequence: take subsequences with $v$ fixed or tending to infinity.

## The cofactor of the Mersenne successor

Set $D=e-v$, $W=kp^v=2^{d+2}-1$. There is an absolute $\eta>0$ such that, for sufficiently large $p$,

$$\log(2k)\ge \eta\,v\log p/\log(2T).$$

It suffices to prove this when $k\le p^{v/4}$. Here $W\le p^{5v/4}$, $t=(W-3)/4$, and $s=(p^e+3)/(W-3)$. Since $e\ge3v$, the contributions from $q,p^e,s$ to $Wv\log A$ tend to zero: for $s$ they are at most $vW^2/p^e\le v p^{-v/2}$ and for $q,p^e$ they are smaller. Expanding the fixed logarithm at $t$ gives $Wv\log(1+1/t)=4v+O(v/W)$. Also $WD\log(1+1/W)=D+O(D/W)$. All error terms vanish since $e$ is polylogarithmic in $p$. With

$$\Lambda=v\log A-D\log(1+1/W)=[v(c+d+2)-D(d+2)]\log2+D\log k,$$

we have $W\Lambda=5v-e+o(1)$. The integer $5v-e$ is nonzero since $e$ is a power of two. Thus $0<|\Lambda|\ll e/W$. The fixed-arity [Matveev estimate](https://www.mathnet.ru/eng/im314) bounds $-\log|\Lambda|$ by $O(\log(2k)\log(2T))$ since both coefficients are $O(T^2)$. When $k=1$ a nonzero multiple of $\log2$ gives the same bound. Comparing the estimates yields the claim, using $\log e=o(\log p)$. If $k>p^{v/4}$ the lower bound already holds.

In particular $d\ge v\log_2 p+\Omega(v\log p/\log\log p)-O(1)$. Even for $v=1$, this exceeds $a+\log_2(p+1)-2$ eventually. Thus $c<d$ in every surviving family. The unique lower dyadic term of $p^e-1=4(2^{c+d}p^v-2^cp^v-2^d)$ has valuation $c+2$, giving the exact cost

$$c=a+v_2(p^2-1)-3.$$

Also $d+2=O(T)<p$ eventually. Writing $h=\operatorname{ord}_p(2)\mid d+2$, odd-prime LTE yields $v\le v_p(2^{d+2}-1)=v_p(2^h-1)=v_p(2^{p-1}-1)$. In particular $v\ge2$ requires a base-2 Wieferich prime.

## Bounded $e$ is impossible with one return

If $e$ were bounded, pass to a subsequence with $e,v$ fixed. For $v\ge2$, both grandchildren are $\gg p^2$ by $s+1=2^cp^v$ and $t=(kp^v-3)/4$. For $v=1$, the descent gives $c\gg_e\log p$, so $s\gg p^{1+\delta_e}$ for some fixed $\delta_e>0$. Also $c\le\log_2p+O_e(1)$ by the preceding cost identity, and $4st=p^e+3$ yields $t\gg_e p^{e-2}$. Here $e\ge4$. Thus in either case the least physical group row is at least $p^{1+\delta}$ for some fixed $\delta>0$ and all sufficiently large $p$. The growing group is closed under odd transfer and has just one repeated base. The rational dyadic coefficient $(c+d+2)/(e-v)$ has bounded reduced denominator. The [restricted-denominator approximation at one base](erdos1052-bounded-denominator-finiteness.md#a-dyadic-approximation-at-one-base) rules this out. It follows that $e=2^a\to\infty$ in any surviving one-return family, and that $c\ge a$ tends to infinity too. The argument leaves unbounded $e$ with indirect binary supply open.

## Exact return multiplicity and the cofactor at the first binary order

In the one-return case put $h=\operatorname{ord}_p(2)$ and $K=(2^h-1)/p^v$. Then, along any surviving family,
$$
v=v_p(2^{p-1}-1),\qquad
v\ll\log(2e),\qquad
\log(2K)\gg \frac{v\log p}{\log(2e)}.
$$
In particular the odd cofactor already grows at the first exponent $h$ with $2^h\equiv1\pmod p$. This also excludes a growing family of Mersenne primes $p$ as returning bases.

First, the identities $k=2^{c+2}t-p^{e-v}$ and $p^v k=4t+3$ give
$$s k=p^{e-v}+3\cdot2^c.$$
Reducing modulo $p$ gives $k\equiv-3\cdot2^c\pmod p$. Thus $p\nmid k$ and $v=v_p(2^{d+2}-1)$. Since $h\mid d+2<p$ and $h\mid p-1$, LTE gives the first equality and shows $K$ is an odd positive integer coprime to $p$.

Write $C=c+d+2$ and $D=e-v$. The rows $s,t$ are at least $(p^v-3)/4$, and $q,p^e$ are larger than this lower bound as well. Thus $0<\log A=C\log2-D\log p\ll p^{-v}$. With $p$ last in [Matveev's weighted coefficient bound](erdos1052-terminal-component-determinant.md), the parameter $\max(1,D,C\log2/\log p)$ is $O(e)$. The bound on this nonzero form gives $v\log p\ll\log p\log(2e)$.

Now put $W=Kp^v=2^h-1$ and form
$$\Lambda=v\log A-D\log(1+1/W)=(vC-Dh)\log2+D\log K.$$
We have $|\Lambda|\ll e/p^v$. If $K>1$, its oddness shows that $\Lambda\ne0$. Taking $K$ last in Matveev gives weighted parameter $O(e)$ because $|vC-Dh|\log2\le D\log K+1$ for large $p$. Hence $-\log|\Lambda|\ll\log(2K)\log(2e)$. Since $e$ is polylogarithmic in $p$, comparison gives the claimed cofactor bound.

If $K=1$, then $p^v+1=2^h$ forces $v=1$. An even $v$ gives $p^v+1\equiv2\pmod8$, and for odd $v>1$ the quotient $(p^v+1)/(p+1)$ is an odd integer greater than one. With $v=1$ the quantity $\Lambda$ is an integer multiple of $\log2$. But $0<\log A\ll1/p$ and $D\log(1+1/p)\sim D/p$ with $D\to\infty$. Hence $-\log2<\Lambda<0$ eventually, a contradiction.

One more size bound follows by removing the returning row. Since $v\ll\log(2e)$ and $c\ll a+\log p$, we have $\log s\ll (v+1)\log p=o(e\log p)$. Therefore $4st=p^e+3$ implies $\log t\sim e\log p$. The remaining positive log-abundance is
$$
0<(d+2)\log2+\log s-e\log p
=\log(1+1/t)+\log(1+1/q)+\log(1+p^{-e})\ll1/t.
$$
With $p$ last the coefficient parameter is $O(e)$, so Matveev gives $\log t\ll(\log s)(\log p)\log(2e)$. Thus $e\ll (v+1)\log p\log(2e)\ll\log p(\log\log p)^2$. These bounds still allow unbounded $p,e$.
