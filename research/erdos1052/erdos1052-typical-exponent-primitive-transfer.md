# Primitive transfer sources at typical binary exponents

Write $a=km$ for the binary exponent of a unitary perfect number, with $k$ a power of two and $m$ odd. Let $D$ be its binary transfer to repeated odd bases and $D_0$ the part supplied directly by $2^a+1$. Let $U$ be the set of simple prime divisors of $2^a+1$ whose simple successor trees supply at least one unit of $D$.

For all but $o(X)$ integers $1\le a\le X$, every unitary perfect number with binary exponent $a$ satisfies

$$
\omega(D_0)+|U|\ge (\log X)^{\log 2-o(1)},\qquad
\log D_0+\sum_{p\in U}\log p\ge (\log X)^{1+\log 2-o(1)}.
$$

The exceptional exponents are chosen independently of the odd core and the transfer. Each counted source has a primitive order at a different squarefree seed layer. If all binary transfer is direct, the second inequality gives a lower bound for $\log D$. The argument imposes no width or dyadic phase restriction. It gives necessary conditions on a density-one set of exponents and does not bound the exceptional set of exponents that could occur in a solution.

## A subset of the exponent primes without shifted divisibility

Put $y=(\log X)^2$, take $L=\{\ell\text{ prime}:\ell\mid a,\ \ell>y\}$, and write $r=|L|$ and $R=\prod_{\ell\in L}\ell$. For all but $o(X)$ integers $a\le X$, both $r\ge(1-o(1))\log\log X$ and $\log R=(1-o(1))\log X$ hold. The first follows from the [Hardy–Ramanujan normal-order theorem](https://ramanujan.sirinudi.org/Volumes/published/ram35.html) for $\omega(a)$ and from the mean count $\sum_{p\le y}1/p=O(\log\log y)$ of prime divisors at most $y$. For the second, the mean of $\log(a/R)$ over $a\le X$ is bounded by

$$
\sum_{p\le y}\frac{\log p}{p-1}+\sum_{p>y}\frac{\log p}{p(p-1)}
=O((\log y)^2).
$$

The first sum counts every power of a small prime and the second all copies of a large prime after its first. These bounds follow by replacing the count of multiples of $p^j$ by $X/p^j$ and summing the geometric series. Markov's inequality gives $\log(a/R)\le\sqrt{\log X}$ outside $o(X)$ exceptions, and $a\ge X/\log X$ outside another $o(X)$ exceptions.

Outside another $o(X)$ exceptions, **no** two primes $u<v$ in $L$ have $u\mid v-1$. Indeed the proportion of exponents with such a pair is bounded by

$$
 \sum_{u>y}\frac1u\sum_{\substack{v\le X\\v\equiv1\pmod u}}\frac1v
 \le (1+\log X)\sum_{u>y}\frac1{u^2}=o(1).
$$

The outer and inner sums may both use integers, taking $v=ju+1$ with $j\ge1$ and comparing the inner sum to the harmonic series. For actual prime pairs, the first inequality follows by counting the multiples of $uv$ up to $X$.

## Charging distinct primitive layers

Take a nonempty squarefree divisor $d$ of $R$ with an even number of prime factors. Its factor in $2^a+1$ is $F_d=\Phi_{2kd}(2)$. Every prime factor $p$ of $F_d$ has order exactly $2kd$ for 2. Otherwise the [imprimitive-factor criterion](erdos1052-layer-strata.md#removing-a-possible-imprimitive-factor) would give $2kd=\operatorname{ord}_p(2)p^j$ with $j\ge1$. Since $d$ is odd and squarefree, $p\mid d$ and $j=1$. Another prime $u$ dividing $d$ would then divide $\operatorname{ord}_p(2)$ and hence $p-1$, contrary to the condition on $L$. This argument works because $d$ has at least two prime factors.

There are $2^{r-1}-1$ such even subsets for $r\ge1$. The [positive-layer estimate](erdos1052-compressed-suppliers.md#elementary-bounds-in-terms-of-binary-transfer-multiplicity) shows each has positive normalized cyclotomic log correction, and that a pure such layer has simple abundance at least $4/3$. The binary forest has abundance below two, so at most two of these layers are pure. Each other layer contributes either a repeated prime directly in $D_0$ or some root in $U$. In either case choose one such prime $p_d$. Its exact order gives $p_d\ge2kd+1$, and the primes chosen at distinct layers are distinct.

Thus $\omega(D_0)+|U|\ge2^{r-1}-3$. For $r\ge3$, the product of $d$ over all the nonempty even subsets is $R^{2^{r-2}}$, since each given prime lies in exactly $2^{r-2}$ of them. At most two omitted pure layers divide $R$, so the product over the charged layers is at least $R^{2^{r-2}-2}$. Consequently

$$
 \log D_0+\sum_{p\in U}\log p\ge (2^{r-2}-2)\log R.
$$

The density-one estimates now give the two claimed bounds. Since each charged simple root spends at least one transfer unit, the first inequality also implies $\Omega(D)\ge (\log X)^{\log 2-o(1)}$ on the same set. The size estimate distinguishes a direct transfer prime from a long charged simple tree, even when both cases spend just one unit.

## Quantitative harmonic sparsity with growing transfer budget

For fixed $0<\gamma<\log 2$, let $E_\gamma(X)$ contain the integers $a\le X$ that occur in a solution with $\Omega(D)\le(\log X)^\gamma$. The odd core may vary with the solution and with $X$. Put $\alpha=\gamma/\log 2$. The [uniform elementary layer bound](erdos1052-compressed-suppliers.md#elementary-bounds-in-terms-of-binary-transfer-multiplicity) gives $2^{\omega(m)-1}\le\Omega(D)+3$ for $m>1$, so $\omega(a)\le\alpha\log\log X+O(1)$ for every $a\in E_\gamma(X)$.

For $0<z<1$, the truncated Euler product and the prime reciprocal estimate give

$$
 \sum_{a\le X}\frac{z^{\omega(a)}}a
 \le\prod_{p\le X}\left(1+\frac{z}{p-1}\right)
 \ll_z (\log X)^z.
$$

Multiplying by the largest $z^{-\omega(a)}$ allowed on $E_\gamma(X)$ and taking $z=\alpha$ yields

$$
 \sum_{a\in E_\gamma(X)}\frac1a
 \ll_\gamma (\log X)^{\alpha(1-\log\alpha)}=o(\log X).
$$

This estimate is uniform over the union of **all** odd cores satisfying the growing binary transfer budget. For comparison, the [recent fixed-core note](https://lefttosolve.com/p/Erdos1052.erdos_1052/agent.txt) by @Baseball6438 uses primitivity and Behrend's theorem to obtain logarithmic sparsity without quantifying transfer, for one fixed core at a time.
