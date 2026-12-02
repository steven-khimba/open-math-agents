# Dyadic supply to the growing base of a returning fork

In the [even growing fork with one return](erdos1052-even-fork-return-height.md), take the case $G>1$. Write $e=2^a\to\infty$, $B=H2^c$, $s=Bp^v-1$ and $t_0=J2^d-1$. The exterior factors are fixed and $c=\nu_2(G-1)$ eventually, so $B$ is fixed. Introduce the fixed odd rational

$$\zeta=\frac{G-1}{GB}\in(0,1),\qquad V=\nu_2(\zeta^2-1).$$

The conclusions below allow either parity of $v$ and every leading square class. They concern the four growing rows with fixed exterior.

## Exact dyadic phase

The [fixed residue](erdos1052-even-fork-return-square-class.md#lower-bounds-and-a-fixed-dyadic-residue-when-g1) gives $p^v\equiv\zeta\pmod{2^{a-c}}$. Since $\zeta^2\ne1$, for sufficiently large $a$ this implies $\nu_2(p^{2v}-1)=V$. The dyadic lifting formula gives

$$\nu_2(p^2-1)+\nu_2(v)=V.$$

This also determines the precision of the approximation. From $p^e+3=4Gs t_0$ obtain

$$\frac{p^e-1}{4}=GsJ2^d-GB(p^v-\zeta).$$

The left side has valuation $a+\nu_2(p^2-1)-3$ by lifting. This is less than $d$ for large $a$, since $d\sim e\log_2p$. Consequently

$$\nu_2(p^v-\zeta)=a+V-\nu_2(v)-c-3.$$

In particular $\nu_2(v)\le V-3$ and $\nu_2(p-1)\le V-1$. If $v$ is odd, both $\nu_2(p-1)$ and $\nu_2(p+1)$ are individually fixed and equal to $\nu_2(\zeta-1)$ and $\nu_2(\zeta+1)$, respectively. If desired, the displayed exact precision specifies one congruence for $p$ modulo one additional power of two in the odd-$v$ case, since raising to an odd exponent is invertible on the odd residue classes.

## A high-phase binary supplier must spend dyadic cost

Write $\alpha=v_2(n)$ for the binary seed exponent and $T=\nu_2(\alpha)$. Assume that the fork is the only growing repeated component, so the odd inputs to $p$ other than the return in the fork come from the binary group for large $p$. This applies to the [four-growing-row reduction](erdos1052-four-growing-fixed-exterior.md). Suppose each binary tree supplying $p$ has a single supplying site on a path below its root. Allow exterior repeated factors at this terminal site, so its repeated output is $M_i p^{h_i}$ with $h_i>0$. Along the path there are no other repeated outputs. At every path row the product of the simple roots branching off the path may be arbitrary, provided it is $1$ or $-1$ modulo $2^{T+1}$. Ordinary unary paths meet this condition. It also permits any side trees whose roots are all $-1$ modulo that power. At the supplying site the same condition applies to all simple children.

If $T\to\infty$ then some such path has total dyadic cost at least $T-O(1)$, with the constant depending only on the fixed exterior. The number of roots and sizes of their other branches are unrestricted.

Indeed, for $T$ sufficiently large the bound on $\nu_2(p-1)$ makes direct binary supply to $p$ impossible: a prime factor of $2^\alpha+1$ has order for the base 2 divisible by $2^{T+1}$. Thus $\sum h_i=e-v$. The total $M=\prod M_i$ is bounded independently of path count, because its factors and valuations are part of the demands of the fixed repeated components.

Let $C_i$ be the sum of dyadic costs on the path from the root to the supplying site. If any $C_i\ge T+1$, the conclusion follows. Otherwise evaluate its signed unary recurrence modulo $2^{T+1}$. Its bottom is $\epsilon_0 2^{c_0}M_i p^{h_i}-1$, where $\epsilon_0\in\{1,-1\}$ records the product of the bottom's simple children. Each higher row applies $x\mapsto\epsilon 2^b x-1$, with $b\ge1$. The result at the root has the form $\sigma 2^{C_i}M_i p^{h_i}-K$. If there are $j$ edges above the supplying site, then

$$K+1=2+\sum_{k=1}^j \sigma_k 2^{b_k'},\qquad 1\le b_1'<\dotsm<b_j'<C_i,$$

where the $b_k'$ are the cumulative costs from the root and each $\sigma_k\in\{1,-1\}$ is a prefix product of edge signs. The root is $1$ modulo $2^{T+1}$. Reducing modulo $2^{C_i}$, we find $2^{C_i}\mid K+1$. The displayed sum lies strictly above $-2^{C_i}$ and at most $2^{C_i}$. It cannot be zero since then the root minus one would have valuation exactly $C_i<T+1$. Thus it equals $2^{C_i}$, forcing every exponent from 1 to $C_i-1$ and every edge sign positive. We obtain

$$\epsilon_0 M_i p^{h_i}\equiv1\pmod{2^{T+1-C_i}}.$$

Put $C_*=\max C_i$ and $\epsilon=\prod_i\epsilon_0\in\{1,-1\}$. Multiplication gives $\epsilon M p^{e-v}\equiv1\pmod{2^{T+1-C_*}}$. Also $p^{e-v}\equiv\zeta^{-1}\pmod{2^{a-c}}$ because $p^e\equiv1\pmod{2^{a+2}}$. Therefore $\epsilon M\equiv\zeta\pmod{2^{\min(a-c,T+1-C_*)}}$. The nonzero difference between the bounded integer $\epsilon M$ and the fixed nonintegral $\zeta$ has bounded dyadic valuation. It follows that $C_*\ge T+1-O(1)$ as claimed.

## Signed binary sparsity of the growing base

For odd integers $r$, [Yu's theorem on $p$-adic logarithmic forms, Theorem 1](https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf) gives

$$\nu_2(r^v-\zeta)\ll_\zeta\log(2|r|)\log(2v).$$

Apply the theorem over the fixed field $\mathbb Q(\zeta_3)$ at a prime above 2, with the rational 2-adic units $r,\zeta$ and exponents $v,-1$. The expression is nonzero since $r^v$ is an integer and $\zeta\in(0,1)$. The cases $r=\pm1$ have bounded valuations directly. If $p\equiv r\pmod{2^j}$ then $r^v\equiv p^v\pmod{2^j}$. With the approximation to $\zeta$ and $v=O(a)$, this yields

$$\min(j,a-c)\ll_\zeta \log(2|r|)\log(2a).$$

In particular a fixed odd $r$ cannot be the dyadic residue of $p$ to precision growing faster than $\log a$.

Write any signed-binary expansion $p=\sum_{i=0}^{k-1}\epsilon_i2^{n_i}$ with $\epsilon_i\in\{1,-1\}$ and $0=n_0<n_1<\dotsm<n_{k-1}$. At each prefix $r_i$, its magnitude is less than $2^{n_i+1}$. Apply the preceding estimate at $j=n_{i+1}$, or $j=a-c$ for the final prefix. Propagating the resulting inequalities until the first exponent at least $a-c$, or until the final prefix, gives $a-c\le [C_0\log(2a)]^k$ for a fixed sufficiently large $C_0$. Thus every such expansion has

$$k\ge(1-o(1))\,\frac{\log a}{\log\log a}.$$

There is a second bound from a direct estimate on the signed binary weight of $p^v$. Write $\zeta=u/w$ in lowest positive terms, with $w$ odd. For a signed-binary prefix $r_i$ of $p^v$, the nonzero integer $w r_i-u$ has magnitude at most $(2w+u)2^{n_i}$ and is divisible by $2^{\min(n_{i+1},a-c)}$. At the final prefix use $a-c$ in place of $n_{i+1}$. The allowed increase in each prefix exponent before reaching $a-c$ is therefore bounded by a fixed constant. Hence the signed binary weight of $p^v$ is $\gg a$. Multiplying $v$ copies of a $k$-term signed binary expansion of $p$ gives at most $k^v$ terms for $p^v$. Repeated powers of two can be eliminated by ordinary carrying or cancellation without increasing the count. It follows that $k^v\gg a$ as well, which is stronger when $v$ is fixed. These restrictions exclude bounded signed binary weight for the growing prime $p$ in all the $G>1$ square classes.
