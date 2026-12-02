# Large exterior primes in the first generation below the binary seed

Let $n$ be unitary perfect, $a=v_2(n)$, and $D$ the total transfer from its binary group to repeated odd bases. Level zero consists of the simple prime roots dividing $2^a+1$. Level one consists of their immediate simple children. Each child has a unique supplier, so the level-one primes lie outside the binary seed. Write $M(B)$ for the number of Mersenne primes at most $B$, and put
$$
 K_D(B)=B^{M(B)}\prod_{q\mid D}\max(B,q)^{v_q(D)}
 \qquad(B\ge3).
$$

For $j\ge0$, let $Q_{j,>B}$ be the product of the primes above $B$ at level $j$, with empty product one. Write $C_{<j}$ for the dyadic cost of all simple rows at levels strictly below the index $j$, meaning levels $0,\ldots,j-1$ starting at the seed roots. Then
$$
 2^a+1\le 2^{C_{<j}}K_D(B)Q_{j,>B}.
 \tag{1}
$$

To see this, expand $2^a+1$ into its direct repeated part and its simple roots. At each level before $j$ replace each simple prime $p$ by $p+1$, which factors as a dyadic part, a repeated part, and its simple children. This gives an upper bound even at a terminal whose child product is one. The primes at level $j$ form an antichain. To each such prime at most $B$ assign a terminal in its subtree. The assigned terminals are distinct. At most $M(B)$ are Mersenne terminals. Each other assigned terminal consumes a unit of a repeated valuation from $D$. This allocation is disjoint from both the direct repeated factors of the binary seed and the repeated outputs at levels before $j$. A unit at $q$ thus pays a factor of at most $\max(B,q)$. This proves (1).

## Why mass persists for one full generation

Every prime divisor $p$ of $2^a+1$ has even multiplicative order for 2. If $p\equiv7\pmod8$, the quadratic character of 2 is positive and its order divides the odd integer $(p-1)/2$. Thus $v_2(p+1)\le2$ at every simple root. When $a$ is even the order is a multiple of four, so all these roots are $1\pmod4$ and have cost exactly one.

Let $T$ be the number of terminals in the entire binary simple forest. The number of charged terminals is at most $\Omega(D)$. Its uncharged terminals have distinct Mersenne exponents. These exponents are distinct primes with total at most $a+1$, since each is the dyadic cost of a physical row. The elementary prime-counting bound in the [size-cut note](erdos1052-unrestricted-width-cut.md) gives $p_k\gg k\log(k+1)$ for the $k$th prime. Summing yields
$$
 T\le \Omega(D)+O\!\left(\sqrt{(a+1)/\log(2+a)}\right).
$$
Every level contains at most $T$ primes by the disjoint terminal assignment. In particular $C_{<1}\le2T$, and $C_{<1}\le T$ for even $a$.

Consequently, at bounded $D$, if $B=2^L$ with $L=o(\sqrt{a\log a})$ growing, the level-one primes above $B$ have total base-two logarithm at least $a-o(a)$ by (1). In particular there is an **exterior simple prime**, the child of a seed root, greater than $2^{c\sqrt{a\log a}}$ for a sufficiently small absolute $c>0$ and all sufficiently large $a$. The [smooth seed bound](erdos1052-unrestricted-width-cut.md) already gives a prime of this size in the seed itself. The first generation argument places another one outside it.

At a fixed deeper level $j$, (1) gives a different alternative. At bounded $D$, if all rows at levels $0,\ldots,j-1$ have dyadic cost $o(\sqrt{a\log a})$, then $C_{<j}=o(a)$ and the same large-prime conclusion holds at level $j$. Quantitatively, if $K_D(B)Q_{j,>B}\le2^{(1-\eta)a}$ for $\eta>0$, there is a row at one of the first $j$ levels of cost greater than $\eta a/(jT)$. The seed itself guarantees a small row cost only at level zero.

## A phase restriction if the second level loses mass

Put $t=v_2(a)\ge2$. Each simple seed root $p$ has $p\equiv1\pmod{2^{t+2}}$. Indeed, the order has dyadic valuation $t+1$, putting $p\equiv1\pmod8$; the quadratic character of 2 then places the order in $(p-1)/2$. Thus the odd part $(p+1)/2$ is $1\pmod{2^{t+1}}$.

Fix $2\le k\le t+1$. Take the level-one children of a single root having dyadic cost at least $k$. Their values are all $-1\pmod{2^k}$. Let $H$ be their number and $U$ the product of the other children and the repeated output at that root. Then $U\equiv(-1)^H\pmod{2^k}$. If $H$ is odd, $U\ge2^k-1$. If $H$ is even, either $U=1$ or $U\ge2^k+1$. This restriction also holds on multiplying over any collection of roots. In particular a single child with high dyadic cost cannot receive the entire odd output of a root whose repeated output is one. An even number of high-cost children can still do so.

## Finite cutoff check

Take $a=65536$, $\Omega(D)\le5$, and suppose every prime in $D$ is at most $2^{2977}$. The [integer compositeness replay](erdos1052-unrestricted-width-cut.md#exact-cutoff-experiment) leaves at most 17 possible Mersenne exponents through 2978, with sum 7372. If there are $m\ge17$ uncharged terminals, their total cost is at least $7372+(m-17)2979$. This lower bound remains valid if any listed exponents are absent: replacing a listed exponent by any later exponent increases the sum. Since $7372+20\cdot2979=66952>65537$, there are at most 36 uncharged terminals. This gives $C_{<1}\le T\le41$ since $a$ is even.

With $B=2^{2977}$, (1) now gives
$$
 \log_2 Q_{1,>B} \ge \log_2(2^{65536}+1)-41-22\cdot2977>0.
$$
Hence a simple exterior child exceeds $2^{2977}$. This bracket is within one bit of the $2^{2978}$ seed threshold from the earlier size cut. The test is conditional on the displayed input parameters. Large roots with large exterior children remain possible, so the full exponent bound stays open.

## Why abundance convergence alone cannot exclude two tails

There are two integer chains with the pure successor recurrence whose limiting abundances multiply to the rational target $7/4$ associated with $D=7$. Put
$$
\theta=\sqrt2/10,\qquad \eta=5-\frac{96}{7(3-\theta)}.
$$
Both are irrational and in $(0,1)$. Write each as a binary expansion, and let the positions of its 1 bits be $b_1<b_2<\cdots$. The gaps $b_i-b_{i-1}$, with $b_0=0$, give positive integer exponents for the recurrence $x_i=2^{b_i-b_{i-1}}x_{i-1}-1$. Start the $\theta$ chain at 3 and the $\eta$ chain at 5. On either chain, $x_i/2^{b_i}=x_0-\sum_{j\le i}2^{-b_j}$. Telescoping the product of $(x_i+1)/x_i$ therefore gives limiting abundances $4/(3-\theta)$ and $6/(5-\eta)$. Their product is $7/4$ exactly.

This model satisfies the recurrence and limiting abundance equation. It makes no claim that the chain entries are prime or that the two chains occur in a unitary perfect number. It isolates the need for arithmetic beyond recurrence and convergence in the [two-tail alternative](erdos1052-fixed-transfer-dichotomy.md#the-escape-dichotomy).
