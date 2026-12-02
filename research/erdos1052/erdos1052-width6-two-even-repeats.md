# Two even repeated exponents cannot occur in the four growing rows at width six

Suppose an unbounded-transfer family at width six has two growing repeated rows $p^e,t^f$ with even exponents, and two growing simple primes $q,r$. The [two-repeat reduction](erdos1052-width6-two-repeated.md#consequence-when-both-repeated-exponents-are-even) forces a chain $p^e\to q\to r$. Both repeated bases grow, and after passing to a subsequence $d=v_2(r+1)$ tends to infinity. The other repeated row supplies only $p$. We show that these conditions contradict the exact successor equations.

## The singleton successor and the first transfer to its base

The growing rows satisfy
$$
t^f+1=2p^v,\qquad p^e+1=2qt^a,\qquad
q+1=2Grp^bt^c,\qquad r+1=2^d Jp^k t^l.
$$
Here $1\le v\le e$, the other multiplicities are nonnegative, and $a+c+l\le f$ by the demand at $t$. The fixed $G,J$ are powers of three with $GJ\le27$. An even power successor is prime to three, explaining the absence of exterior factors in the first two equations. The even power $t^f$ also gives $p\equiv1\pmod4$.

Apply Størmer's theorem to $X=t^{f/2}$ in $X^2+1=2p^v$. If $v$ had an odd prime divisor, this would give a solution with odd exponent at least three. If $4\mid v$, Ljunggren's theorem forces $p^{v/4}=13$, impossible as $p$ grows. Hence $v\in\{1,2\}$ eventually, and $t^f<2p^2$. Both cited theorems are stated as Lemmas 2.1 and 2.2 in [Xin Zhang, *On Terai's conjecture*](https://www.jstage.jst.go.jp/article/kodaimath/41/2/41_413/_pdf/-char/en).

We first show $e\to\infty$. We always have $p^v\equiv 1/2\pmod t$. If $a>0$, then $p^e\equiv-1\pmod t$. If $a=0$, then $q=(p^e+1)/2$ and $q+1=(p^e+3)/2$ is divisible by neither $p$ nor three for large $p$. Thus $G=1,b=0$ and $p^e+3=4rt^c$. If $c>0$, this gives $p^e\equiv-3\pmod t$. If $c=0$, only $r$ can furnish a path back to $t$, and [mutual reachability](erdos1052-width6-two-repeated.md) therefore gives $l>0$. Now $r+1=(p^e+7)/4$ yields $p^e\equiv-7\pmod t$. In each case $t$ divides $K2^{e/v}+1$ with $K\in\{1,3,7\}$, using $v\mid e$. Bounded $e$ would bound $t$.

In fact $e=2^h$ eventually. If an odd prime $w$ divides $e$, put $D=p^{e/w}+1$. Since $q=(p^e+1)/(2t^a)>p^{e-2}/4$, we have $D<q$ for all sufficiently large $p,e$. Thus $D\mid2t^a<4p^2$. The positive even integer $e/w$ must be two. As $D=p^2+1$ has dyadic valuation one, $t\mid p^2+1$. Combining this with $p^v\equiv1/2\pmod t$ forces $t\mid 2^{2/v}+1\le5$, a contradiction. Consequently $h\to\infty$.

## The repeated donor cannot send directly to the other repeated base

If $a>0$, both $q$ and $t$ divide $p^{2^h}+1$, so $p$ has order $2^{h+1}$ at each prime. In particular $q,t\equiv1\pmod{2^{h+1}}$. The even exponent $f$ then gives $t^f\equiv1\pmod{2^{h+2}}$ and $p^v=(t^f+1)/2\equiv1\pmod{2^{h+1}}$. Since $v\in\{1,2\}$ and $p\equiv1\pmod4$, also $p\equiv1\pmod{2^h}$.

The equation $(q+1)/2=Grp^bt^c$ modulo $2^{\min(h,d)}$ now gives $1\equiv-G$. This contradicts fixed $G$ because $h,d\to\infty$. Hence $a=0$ eventually. The equations above reduce to
$$
p^e+3=4rt^c,\qquad r+1=2^d Jp^k t^l.
$$

## The terminal cannot return to its origin

Since $p\equiv1\pmod4$ we have $p^{2^h}\equiv1\pmod{2^{h+2}}$. Thus $rt^c\equiv1\pmod{2^h}$. With $r\equiv-1\pmod{2^d}$ this forces $t^c\equiv-1\pmod4$ eventually. In particular $c$ is odd and $t\equiv-1\pmod4$.

Suppose $k>0$. Reducing $p^e+3=4rt^c$ modulo $p$ gives $p\mid4t^c+3$. Multiplying by $t^{f-c}$ and using $t^f\equiv-1\pmod p$ also gives $p\mid3t^{f-c}-4$. If $c\ne f/2$, the smaller of $c,f-c$ is at most $f/2-1$. The corresponding integer $4t^c+3$ or $3t^{f-c}-4$ is nonzero and has absolute value $O(t^{f/2-1}+1)=o(p)$, since $t^{f/2}<\sqrt{2}\,p$ and $t\to\infty$. If $c=f/2$ and $v=1$, then $4t^c+3=O(\sqrt p)<p$ eventually. If $c=f/2$ and $v=2$, the integers $(4t^c+3)/p$ would tend to $4\sqrt2$. This also is impossible. Hence $k=0$.

## The two dyadic valuations cannot agree

Combining the last two successor equations gives
$$
p^e+3+4t^c=4\,2^d Jt^{c+l}.
$$
Since $t^{c+l}\le t^f<2p^2$, we have $2^d>p^{e-2}/(8J)$. In particular $d>2+v_2(t+1)$ eventually, since $t<2p^2$ and $e\to\infty$.

The left side is $(p^e-1)+4(t^c+1)$. The second summand has valuation $2+v_2(t+1)$ because $c$ is odd. The right side has higher valuation, so the first summand has exactly that same valuation. Since $p\equiv1\pmod4$, the dyadic lifting formula gives
$$
v_2(p-1)+h=2+v_2(t+1).
$$
On the other hand $p^v-1=(t^f-1)/2$. Applying the same formula with $f$ even, $t\equiv-1\pmod4$, and $v\in\{1,2\}$ gives
$$
v_2(p-1)+v_2(v)=v_2(t+1)+v_2(f)-1.
$$
Subtracting yields $h+v_2(f)=3+v_2(v)\le4$. This contradicts $h\to\infty$ and excludes both repeated exponents even. The argument is qualitative and has no Lean formalisation here.
