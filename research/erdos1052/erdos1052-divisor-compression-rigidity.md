# Rigidity of divisor cuts at fixed binary transfer

Let $a=v_2(n)$ and let $D$ be the odd transfer from the binary origin and its simple descendants to the repeated odd bases of a unitary perfect number. If another unitary perfect number has the same transfer at exponent $b<a$, with $b\mid a$ and $a/b$ odd, the two numbers are necessarily $87360$ and $60$, respectively. Both have $D=1$. The argument imposes no bound on forest width, forest depth or the repeated support. In particular at fixed $D>1$ and fixed dyadic part $k=2^{v_2(a)}$, the admissible odd parts of $a$ form a divisibility antichain.

This compares exact cut abundances. It uses the denominator-separation principle from the [sphere-chain proof](https://isitsolved.com/journal/2611.00404/a-uniform-bound-on-chains-of-primitive-sphere-radius) in two forms: a fixed odd numerator puts the abundance into a discrete dyadic family, and comparing only disjoint odd supports forces the reduced denominator to be dyadic.

## The least divisor that retains every transfer

For $b\mid a$ with $a/b$ odd, the seed $2^b+1$ divides $2^a+1$. In the original binary simple forest retain the roots dividing $2^b+1$ and all their descendants. Let $X_b$ be these simple primes, $c_b$ their dyadic cost and $T_b$ their transfer, including the direct repeated portion of $2^b+1$. Their abundance with the new binary row is exactly
\[
 B_b=(1+2^{-b})\prod_{p\in X_b}(1+1/p)=2^{c_b-b}T_b. \tag{1}
\]
Indeed every retained row keeps all of its simple children, so cancellation of their prime powers gives (1). Here $T_b\mid D$ and both $X_b$ and each receiving valuation of $T_b$ increase along divisibility in $b$.

If $T_b=D$, then $B_b$ and the original $B_a$ have the same odd numerator and their ratio is a power of two. Since $X_b\subseteq X_a$,
\[
 1<B_b\le\frac{1+2^{-b}}{1+2^{-a}}B_a<2B_a.
\]
Also $B_a\le2$, so $B_b$ cannot be at most $B_a/2$. Therefore $B_b=B_a$. Replacing the binary group by this cut makes a genuine unitary perfect number with exponent $b$, leaving the residual prime-power rows unchanged.

Conversely, if a second unitary perfect number has exponent $b$ and transfer $D$, its binary forest must be exactly $X_b$. At every reached seed or successor prime $q$, its role is determined by $q\mid D$: an odd factor supplied from a binary row is repeated exactly when it divides $D$. Starting from the common seed for exponent $b$, this identifies the simple descendants and every transfer multiplicity recursively. Thus a divisor $b$ of the indicated phase admits transfer $D$ if and only if $T_b=D$.

This condition is a principal divisibility filter. For each original simple seed root $z$ whose tree sends a nontrivial transfer, put $d_z=\operatorname{ord}_z(2)/2$. Its tree is retained exactly when $d_z\mid b$. For each repeated odd prime $q$ dividing the original seed, put $d_q=\operatorname{ord}_q(2)/2$. Odd-prime lifting gives
\[
 v_q(2^b+1)=v_q(2^{d_q}+1)+v_q(b/d_q)\qquad(d_q\mid b),
\]
and the valuation is zero otherwise for the divisors under consideration. Since $q\nmid d_q$, the original direct valuation is retained exactly when $d_q q^{v_q(a)}\mid b$. No transfer valuation can increase by taking the cut, so all of these conditions are necessary and sufficient for $T_b=D$. The least such divisor is
\[
 g=\operatorname{lcm}\bigl(2^{v_2(a)},\; d_z\text{ for charged seed trees},\;
                 d_q q^{v_q(a)}\text{ for direct repeated seed primes}\bigr). \tag{2}
\]
In particular any number of equal-transfer divisor cuts of a realised $a$ can be intersected by taking their greatest common divisor.

## The only proper reduction is from six to two

Write $a=km$ and $b=km'$ with $m,m'$ odd and $m'\mid m$. For each $d\mid m$, let $D_d$ be the transfer of the layer $\Phi_{2d}(2^k)$, counting all descendant contributions and the multiplicities of its repeated seed factors. A simple seed prime divides only one layer, so its whole descendant tree belongs to that layer. Direct repeated valuations are counted additively across factors. Thus $T_b=\prod_{d\mid m'} D_d$, and if $T_b=D$ then every omitted layer is pure.

If $m'<m$, choose a prime power $\ell^j\mid m$ omitted by $m'$. At $k=1$ the [noninitial-layer obstruction](erdos1052-pure-prime-square.md#every-noninitial-layer-at-k1-spends-transfer) excludes its purity. At $k\ge4$ the same conclusion follows from the [prime-power layer obstruction](erdos1052-pure-prime-square.md#consequences-for-transfer-and-the-k2-branch). At $k=2$ the [signed factor obstruction](erdos1052-pure-prime-square.md#the-split-seed-excludes-all-other-pure-negative-layers-at-k2), including the preceding squarefree case, says that the only pure negative layer can be index $3$. Each prime-power layer is negative, so $3\mid m$, $3\nmid m'$ and $9\nmid m$. If any other prime $\ell$ divides $m$, indices $3$ and $3\ell$ would both be omitted and pure. The [exact pairing identity](erdos1052-semiprime-shapes.md#exact-pairing-for-arbitrary-transfer) at the negative base $3$ gives combined abundance strictly greater than two. This contradiction proves $m=3$ and $m'=1$.

The omitted factor $\Phi_{6}(4)=13$ is pure, so its simple descendants are exactly $13\to7$, where $7+1=8$. Here $a=6$ and $b=2$. To identify the smaller solution, its binary row is $4$, so the odd abundance is $8/5$ and the odd cost is three. The base $5$ is compulsory. If its exponent is at least two, the abundance is at most
\[
 (26/25)(4/3)(8/7)=832/525<8/5,
\]
since the other at most two rows have distinct bases outside $5$ and are at least $3$ and $7$ in increasing order. If $5$ is simple, it supplies $3$. Simple $3$ then completes the cost and abundance and gives $60$. If $3$ has exponent $e\ge2$, the two rows alone have insufficient abundance. There can be only one further row $r$ by the cost bound, and its required value is $r=3+12/(3^e-3)$. For $e=2$ it equals the occupied $5$, and for $e\ge3$ it is strictly between $3$ and $4$. Thus $60$ is the only solution at $b=2$. Reintroducing $7,13$ and replacing $4$ by $64$ gives $87360$.

## Separation between arbitrary forests

For any two binary groups of equal transfer $D$, not necessarily at comparable exponents, take the intersection $X$ of their simple prime sets. This intersection is descendant-closed, since both groups distinguish simple from repeated successors by the same set of primes dividing $D$. After cancelling $X$, the two remaining groups have identical abundance
\[
 R=\frac{B_a}{\prod_{q\in X}(1+1/q)}.
\]
Their remaining odd denominators are disjoint, so $R$ has a dyadic denominator. More generally the same holds after removing the common intersection across any finite collection: every odd denominator prime is absent from at least one representation of $R$. This is the denominator-separation step without any bound on the number of rows.

There is an exact odd numerator. Let $P$ be the product of the roots of $X$ as a forest in its own right, and $U$ its repeated output. Then $\prod_{q\in X}(1+1/q)=2^{c_X}U/P$, so the odd numerator of $R$ is $DP/U$. Since $1<R\le2$, its dyadic denominator is at most that numerator, and
\[
 \log R\ge (R-1)/2\ge \frac{U}{2DP}. \tag{3}
\]

If the simple rows outside $X$ in the reference group of exponent $a$ are all larger than $Y\ge3$, the [terminal path estimate](erdos1052-fixed-transfer-dichotomy.md#uniform-terminal-path-tail) also gives
\[
 \log R\le 2^{-a}
       +\frac{2(\Omega(D)+\lfloor\log_2(Y+1)\rfloor)}{Y-1}
       +\frac{4\Omega(D)+8}{Y+1}. \tag{4}
\]
Indeed at most $\Omega(D)+\lfloor\log_2(Y+1)\rfloor$ paths are assigned to terminals at most $Y$, and on each the rows above $Y$ contribute at most $2/(Y-1)$. The other terminals use the displayed tail bound. Thus when $D$ is fixed, large $a$ and large $Y$ force the common frontier product $P$ to grow. If $2^a\ge Y$, they force $P/U\gg_D Y/\log(2Y)$. This holds even when the number of differing rows grows without bound. Also every differing physical row in each of the other groups has its own log abundance at most $\log R$, so a small right side of (4) forces their differing rows to grow as well.

This does not compare the phase of two arbitrary incomparable exponents. In particular arbitrarily large prime odd parts at fixed $D$ still meet the antichain restriction.
