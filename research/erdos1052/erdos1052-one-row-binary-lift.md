# Extending a unitary perfect number by one odd row

Let $A(t)=(t+1)/t$. If $n$ and $N$ are unitary perfect, suppose that $N$ keeps every odd prime-power row of $n$, adds exactly one odd prime-power row $x=q^e$ at a new base, and raises $a=v_2(n)\ge1$ to $b=v_2(N)>a$. Then any sequence of such extensions has at most three steps and increases the binary exponent by at most five. Every even starting exponent is terminal. For example, $6\to60$ adds the row 5 and raises the binary exponent from one to two.

## The possible steps

Cancelling the common rows in the product of abundances gives $A(2^a)=A(2^b)A(x)$, hence

$$x=\frac{2^b+1}{2^{b-a}-1}.$$

Conversely, an odd prime power given by this formula at a new base suffices to make the extended number unitary perfect. Write $d=b-a$. Reducing $b$ modulo $d$ to $r$, we have $2^d-1\mid 2^r+1$. For $d\ge3$ the latter positive integer is smaller than the divisor, so $d\le2$.

For $d=1$, the new row is $2^b+1$. If $b$ is odd, the row must be a power of 3, and lifting the exponent gives $2^b+1=3^{1+v_3(b)}\le3b$. Since $b\ge2$, only $b=3$ survives. For even $b=2^t k$ with $k$ odd, write $u=2^{2^t}\ge4$. If $k>1$, both $u+1$ and $(u^k+1)/(u+1)$ are powers of the same odd prime $q$. The latter has valuation $v_q(k)$ by lifting the exponent and so is at most $k$. But $(u^k+1)/(u+1)>u^{k-1}/2>k$ for $k\ge3$. Thus the even targets are powers of two.

For $d=2$, divisibility by 3 requires $b$ odd. If $b=sk$ with $s$ an odd prime and $k>1$, both $(2^s+1)/3>1$ and $((2^s)^k+1)/(2^s+1)>1$ must be powers of the same odd prime. The quotient again has valuation $v_q(k)$ and exceeds $k$, a contradiction. Thus $b$ must be an odd prime.

## A bound on the whole chain

The candidate $1\to3$ adds $x=3$. The binary row already supplies 3 because $2^1+1=3$, so $3\mid n$ by the unitary perfect product identity. The candidate $2\to3$ adds $x=9$. When $a=2$, the odd rows have abundance $8/5$. There are at most three odd rows, since their successors are even and have total dyadic valuation $a+1=3$. If 3 were absent their abundance would be at most $(6/5)(8/7)(12/11)=576/385<8/5$. Thus this step also reuses an existing base.

Every viable size-one step therefore lands at an even power of two. No step leaves an even exponent, since size two would have an even target, and the sole candidate size-one step with an odd target was $2\to3$. Every viable size-two step lands at an odd prime at least five. Three consecutive such steps would have targets $b,b+2,b+4$, one divisible by 3. Consequently a chain consists of at most two size-two steps and a possible final size-one step. The result gives no restriction on chains that change existing odd prime powers or add several rows in a step.
