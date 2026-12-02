# Root counts from cyclotomic divisors of the binary seed

Fix odd $D\ge1$ and $k$ fixed odd prime anchors. Let each $P_i$ be the endpoint of a pure prime path from its anchor, with integer steps $u\mapsto2^c u-1$, $c\ge1$. Suppose
\[
D\prod_{i=1}^{k}P_i=2^{bm}+1,
\qquad b\text{ a power of two},\quad m\text{ odd}.
\]
Root copies may repeat. The estimates below impose no bound on path length. They strengthen the [count from a chain of divisors](erdos1052-three-moving-pure-roots.md#factoring-the-exponent) by counting the individual factors of the cyclotomic decomposition.

- Along an unbounded family with $b\to\infty$, eventually $k\ge 2\tau(m)+2$.
- Along a subsequence with $b$ fixed, write $m=m_0\prod_{i=1}^{t}\ell_i^{h_i}$, where $m_0$ and all $h_i\ge1$ are fixed, $t\ge1$, and the distinct primes $\ell_i$ all grow. Set $N=\prod_i(h_i+1)$ and let $B$ be the number of divisors $d_0$ of $m_0$ for which $\Phi_{2d_0}(2^b)$ is prime. Then $D\mid 2^{bm_0}+1$, and
\[
 k\ge \Omega\!\left(\frac{2^{bm_0}+1}{D}\right)
    + 2\tau(m_0)(N-1)- B(2^{t-1}-1)+2t. \tag{1}
\]

In particular any unbounded family with at most eight roots has at most one growing prime in the odd binary index. A product of two distinct growing index primes already requires at least nine roots. For six through eight roots, a prime square with growing prime remains possible, as does a growing prime times a fixed odd part when it meets (1).

## The only rational single-root limits

For a fixed anchor $x$, let $P$ be the endpoint and $S$ the sum of costs of its path. Along any sequence with $P$ growing, $P/2^S$ is between $x-1$ and $x$. If it tends to a rational number, that rational has the form $p/2^s$ for a prime $p$ reached at some fixed path prefix of cost $s$, allowing $p=x,s=0$.

Indeed, pass to a subsequence on which the next cost either grows or equals a fixed value. In the first case, a fixed prefix with endpoint $p$ and cost $s$ gives limit $p/2^s$, because the sum of later dyadic subtractions tends to zero after normalising. In the second case repeat with the extended fixed prefix. If this continues indefinitely, the increasing positions of the forward marker bits give the binary expansion of $x-\lim P/2^S$. A rational binary expansion is eventually periodic. As there are infinitely many markers it gives an eventually periodic word of positive costs, including the case of an eventual string of ones. One period acts by an affine map of slope a power of two. Modulo a prime vertex on this periodic part the map is a permutation, so some positive number of periods yields a strictly larger multiple of that vertex. This contradicts primality. The argument is the forward-prefix version of the [single-root limit obstruction](erdos1052-three-moving-pure-roots.md#a-pure-endpoint-cannot-approach-an-odd-scaled-power-of-two).

Consequently, if $P/2^j$ tends to a positive rational at any integer scaling $j$, the odd numerator of that limit must be a prime and its denominator a power of two. In fact $j-S$ is bounded and can be fixed on a subsequence. The odd numerator can be required to lie on a pure prime path from the given anchor.

## Counting the factors

Put $F_d=\Phi_{2d}(2^b)$ for $d\mid m$. Then $2^{bm}+1=\prod_{d\mid m}F_d$, and
\[
\frac{F_d}{2^{b\varphi(d)}}
  =\prod_{c\mid d}(1+2^{-bc})^{\mu(d/c)}. \tag{2}
\]
Allocate the prime copies of $D$ and the endpoints among these integer factors, counting multiplicity. Each $F_d$ is odd and greater than one: in the cyclotomic product every factor $|2^b-\zeta|$ exceeds one, since the primitive root $\zeta$ differs from one. The earlier chain-of-divisors argument bounds $\Omega(m)$ in an unbounded family, so after passing to a subsequence the index primes and their multiplicities can be labelled as in the statement whenever $b$ is fixed. With $b$ fixed and $bm\to\infty$, at least one index prime grows.

If $b\to\infty$, the absolute logarithm of (2) is at most $\sum_{c\ge1}2^{-bc}$, uniformly in $d$. Every factor therefore grows and is asymptotic to the indicated power of two. It cannot consume just one root copy, since then its quotient by a fixed divisor $E$ of $D$ would have normalised limit $1/E$, which fails the single-root criterion. The initial factor $F_1=2^b+1$ consumes at least four copies by [finiteness with at most three pure roots](erdos1052-three-moving-pure-roots.md) at every fixed odd seed. This yields $4+2(\tau(m)-1)$.

Keep $b,m_0$ fixed and consider a moving-index layer $d=d_0\prod_i\ell_i^{u_i}$, with $d_0\mid m_0$, $0\le u_i\le h_i$, and some $u_i>0$. No fixed prime $q$ divides $F_d$ eventually. To see this, for an odd $q$ take every growing $\ell_i$ greater than $q$. For each $c=c_0\prod_i\ell_i^{w_i}$ that divides $d$, the order of $2^b$ modulo $q$ has no factor among these $\ell_i$. Thus $q\mid 2^{bc}+1$ exactly when $q\mid 2^{bc_0}+1$, in which case odd lifting gives identical valuations because $q\nmid c/c_0$. These valuations cancel when weighted by $\mu(d/c)$, as the sum over the exponent of any moving prime with $u_i>0$ is zero. In particular every prime copy of $D$, and every bounded endpoint, belongs to the fixed factors whose product is $2^{bm_0}+1$. They account for the first term of (1). Every other factor grows because $\varphi(d)\to\infty$ while the absolute logarithm in (2) remains uniformly bounded.

In (2), only divisors $c$ of $d_0$ can have a nontrivial limiting factor. Thus if some $u_i\ge2$ then the limit is one, since all their Möbius coefficients vanish. If all $u_i$ are zero or one and $j$ of them are one, the limit is
\[
\left(\frac{F_{d_0}}{2^{b\varphi(d_0)}}\right)^{(-1)^j}.
\]
When $j$ is odd this limit has odd denominator greater than one. When $j$ is even it passes the single-root criterion only if $F_{d_0}$ is prime. Therefore each of the $\tau(m_0)(N-1)$ moving-index factors uses at least two endpoints, apart from at most $B(2^{t-1}-1)$ possibilities that might use just one. Finally each layer $F_{\ell_i}$ requires four moving endpoints, since together with the fixed $F_1$ it is the entire seed $2^{b\ell_i}+1$ and the three-root theorem applies. These $t$ layers were counted as requiring two each, giving the last $2t$ in (1).

If $t\ge2$, then $N\ge2^t$, $B\le\tau(m_0)$ and the moving-root bound is at least $3\cdot2^{t-1}-1+2t\ge9$. If $b$ grows and $m$ has two distinct prime divisors, $\tau(m)\ge4$ gives at least ten roots. The proof leaves the prime-index case and several cases with one growing index prime open.

If all growing primes have multiplicity one, the fixed-$b$ result also applies to arbitrary fixed positive odd anchors. Replace $B$ by the number of $d_0$ for which $F_{d_0}$ is prime or equals one of the anchors. In the single-root limit argument, the odd numerator may then be the original anchor when the first cost grows. All the moving layers still have odd numerator or denominator greater than one, and the three-root finiteness theorem already allows arbitrary positive odd anchors. In that case the conclusion on two distinct growing index primes still holds.

## The extra restriction for physical paths

Suppose the seed equation represents all the simple binary roots of a unitary perfect number, $D$ is the direct repeated portion of the seed, and the paths are physical simple paths from the fixed prime anchors, including the anchors themselves as physical rows. Then one may put $B=0$ in (1). Indeed a putative singleton with nonzero even $j$ would require the prime $F_{d_0}$ at a fixed prefix, by the rational-limit argument. But $F_{d_0}$ divides the fixed seed $2^{bm_0}+1$. If repeated, this prime cannot be a simple row. If simple, the binary origin has already supplied it, whereas the next row of its path would also supply it. The next row exists because the singleton endpoint grows. Both alternatives contradict the unique supply of simple rows. In this physical setting, two distinct growing primes in $m$ require at least ten simple binary roots.
