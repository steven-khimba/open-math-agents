# Transfer costs of nonsquarefree signed layers at dyadic part two

Let $a=v_2(n)=2m$ with $m$ odd in a unitary perfect number, and let $D$ be its binary transfer. For a divisor $d\mid m$, put $t(d)=d/\operatorname{rad}(d)$. If $t(d)\ge73$, one signed half of layer $d$ must spend transfer. The other half also spends transfer unless it contains the simple terminal
$$
2^{b(t(d))}-1,\qquad
b(t)=\text{the odd integer among }(t-1)/2,\ (t+1)/2.
$$
For each fixed value of $t(d)$, at most one such half can be pure. If $t(d)\equiv5,7,17,19\pmod{24}$, both halves must spend transfer.

## The first surviving term fixes the signs

Use the [signed factors and the disjoint transfer budgets](erdos1052-signed-layer-transfer-lower-bound.md#signed-factors-and-their-input-budgets). For odd $c$, set $S_c^\sigma=2^c+\sigma2^{(c+1)/2}+1$, where $\sigma$ is $+1$ or $-1$, and set $\chi_8(j)=1$ for $j\equiv1,7\pmod8$ and $-1$ otherwise. Then
$$
G_d^\sigma=\prod_{c\mid d}(S_c^{\sigma\chi_8(d/c)})^{\mu(d/c)},
\qquad
R_\sigma=\log\frac{G_d^\sigma}{2^{\varphi(d)}}
=\sum_{c\mid d}\mu(d/c)\log(1+\sigma\chi_8(d/c)\alpha_c+\alpha_c^2/2),
$$
where $\alpha_c=2^{(1-c)/2}$. The terms with $\mu(d/c)\ne0$ have $c=t(d)j$ for a divisor $j$ of $\operatorname{rad}(d)$. Hence the first term is at $c=t=t(d)>1$, and every other term has $c\ge3t$.

Write $B=(t-1)/2$ and $X=2^B\ge2^{36}$. For $0\le u\le1/4$ and $s\in\{-1,1\}$, the derivative of $\log(1+su+u^2/2)-su$ is $-su^2/(2(1+su+u^2/2))$. The denominator is at least $3/2$, so integration gives $\lvert\log(1+su+u^2/2)-su\rvert\le u^2$. The first term therefore has signed linear part $\sigma\mu(d/t)\chi_8(d/t)/X$. Bound the remaining terms by summing over all odd $c=t+2j\ge3t$. This gives
$$
\left|R_\sigma-\frac{\sigma\mu(d/t)\chi_8(d/t)}{X}\right|
\le \frac1{X^2}+\frac{1+X^{-1}}X\sum_{j\ge t}2^{-j}
=\frac1{X^2}+\frac{1+X^{-1}}{X^3}
<\frac1{4X}.
$$
The two normalized logs therefore have opposite signs, and each has absolute value between $3/(4X)$ and $5/(4X)$.

## The only possible pure half needs a specified terminal

A pure half of dyadic cost $C$ has simple abundance $2^{C-\varphi(d)}e^{-R_\sigma}$ in $[1,2)$. For $R_\sigma>0$, this must be $2e^{-R_\sigma}$, whose deficit below 2 is less than $5/(2X)\le5/2^{37}<1/20000000000$. The [global gap below 2 for pure forests](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests) rules it out.

For $R_\sigma<0$, a pure half has abundance $A=e^{-R_\sigma}$, so $3/4<X\log A<5/4$. A terminal prime $P$ with $P+1\le X/2$ is impossible because $\log(1+1/P)>1/(P+1)\ge2/X$. Every pure terminal is a Mersenne prime, so each terminal exponent is odd and at least $B$.

Assign each vertex to a terminal descendant. Those assigned to one terminal are on its ancestry chain, whose successive rows are at least $2^j(P-1)+1$. Their total log abundance is less than $2/(P-1)$. If the first eligible terminal $2^{b(t)}-1$ is absent, the other exponents start at $B+2$ for odd $B$, or at $B+3$ for even $B$, and increase in steps of two. In the first case $X\log A\le2X/(3(X-1))$, and in the second $X\log A\le X/(3(X-1))$. These follow by summing $2X/(2^{B+j}-2)\le2X\cdot2^{-j}/(X-1)$. Both bounds are below $3/4$, a contradiction.

Distinct halves have disjoint simple forests, so they cannot share the required terminal. For $t\equiv5,7,17,19\pmod{24}$, the odd exponent $b(t)$ is a multiple of three greater than three, so the required terminal is composite.

## Combined budget

Let $\mathcal E=\{d\mid m:t(d)\ge73\}$, let $r$ count prime divisors $\ell\ge7$ of $m$, and let $s$ count the distinct values $t(d)$ for $d\in\mathcal E$ for which $2^{b(t(d))}-1$ is prime. The two-unit bound for each [prime-index layer](erdos1052-signed-layer-transfer-lower-bound.md#every-prime-index-layer-at-least-seven-spends-both-units) uses disjoint valuation units from the nonsquarefree layers. Thus
$$
\Omega(D)\ge 2r+2|\mathcal E|-s .
$$
In particular, write $e_\ell=v_\ell(m)$. The reduced indices $t(\ell^h)=\ell^{h-1}$, for $\ell\ge73$ and $2\le h\le e_\ell$, are distinct over these prime-power layers. Each costs at least one unit. If $h$ is even and $\ell\equiv5,7,17,19\pmod{24}$, then $\ell^{h-1}\equiv\ell\pmod{24}$, so it costs two. Consequently
$$
\Omega(D)\ge 2r+\sum_{\substack{\ell\mid m\\\ell\ge73}}
\left(e_\ell-1+
\mathbf 1_{\ell\equiv5,7,17,19\; (\mathrm{mod}\;24)}
\left\lfloor\frac{e_\ell}{2}\right\rfloor\right).
$$
This bounds the multiplicity of every large odd index prime at fixed transfer without a terminal cap or a restriction on Wieferich primes.
