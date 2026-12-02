# An initial-layer prime forces a large fork in the top layer

Let $a=k\ell$ be the binary exponent of a unitary perfect number, with $k\ge4$ a power of two and $\ell$ an odd prime. Write $D>1$ for the binary transfer, $E=2^k+1$, and $P=(2^{k\ell}+1)/E$. Suppose $P$ is a simple prime. Choose an odd prime $r\mid E$ and a cutoff $B\ge3$ such that $r>B$ and $r$ exceeds every prime divisor of $D$. Suppose the primes above $B$ in the subtree of $P$ are nonempty and all comparable. Let $U$ be the product of the repeated output of that retained path and its simple boundary primes. Then
\[
 \ell<4rU,\qquad U\le D B^{M(B)+\Omega(D)},
 \tag{1}
\]
where $M(B)$ is the number of Mersenne primes at most $B$. The same initial-layer prime controls every pure block, even after odd multipliers have changed the path denominator. No Wieferich condition is needed at the boundary primes.

## The denominator and its persistent prime

List the retained path from top to bottom as $p_0=P,\ldots,p_N$. Write $p_i+1=2^{b_i}u_i p_{i+1}$, with the convention $p_{N+1}=1$. The odd factor $u_i$ contains every repeated output and all simple boundary children at this row. The total product is $U=\prod_{i=0}^N u_i$, and its prime factors are all smaller than $r$. The simple boundary primes form an antichain, and each can be assigned a distinct terminal of size at most $B$. At most $M(B)$ of these are Mersenne primes, and each other terminal spends a valuation from $D$. This proves the second inequality in (1).

For $0\le i\le N+1$, put $C_i=\sum_{h<i}b_h$, $U_i=\prod_{h<i}u_h$, $d_i=EU_i$ and
\[
 e_i=p_i-\frac{2^{a-C_i}}{d_i}.
\]
Then $e_0=1/E$ and $e_{i+1}=(e_i+1)/(2^{b_i}u_i)$, so every $e_i$ lies strictly between zero and one. The total binary simple cost is at most $a-1$ at $D>1$, so $a>C_i$ and the reduced denominator is exactly $d_i$. At the final anchor $p_{N+1}=1$, positivity gives
\[
 a<C_{N+1}+\log_2(EU).
 \tag{2}
\]

On a pure block, where $u_i=1$ throughout, the denominator $d=EU_i$ is fixed. The odd reduced numerators run backwards through the odd representatives in a multiplication-by-two cycle modulo $d$. A whole cycle takes $L=\operatorname{ord}_d(2)$ dyadic bits, and acts on the actual rows by
\[
 2^L p'=p+(2^L-1)e_i.
 \tag{3}
\]
This is the [pure-path cycle](erdos1052-incomparable-large-binary-primes.md#a-bound-using-only-the-number-of-odd-multipliers) read in the descending direction. As $2^k\equiv-1\pmod E$ and $k$ is a power of two, $\operatorname{ord}_E(2)=2k$, as is $\operatorname{ord}_r(2)$. The seed supplies $r$ in the initial layer, so unique supply at this simple prime excludes it from the top path. Simplicity follows from $r\nmid D$.

The order $L$ is at most $2kU_i$ even if $E$ and $U_i$ have common factors. For $q\mid E$ and $v=v_q(U_i)$, lifting shows that the order at $q^{v_q(E)+v}$ divides $2kq^v$. Together the prime powers supported on $E$ therefore give an order dividing $2k\prod_{q\mid E}q^{v_q(U_i)}$. Each prime power $q^v\parallel U_i$ with $q\nmid E$ contributes order at most $q^{v-1}(q-1)<q^v$. Taking the least common multiple gives $L\le2kU_i$. It also gives $r\nmid L$, because every prime factor of $U_i$ and of each $q-1$ is below $r$, and $2k$ is a power of two. Lifting now gives $v_r(2^L-1)=v_r(E)=v_r(d)$. Equation (3) is therefore a nontrivial translation modulo $r$. Within $r$ cycles a row would be divisible by $r$. This is impossible for a retained simple prime, and the final anchor one is also nonzero modulo $r$. The pure block spends less than $2krU_i$ dyadic bits.

## The total path cost

The cumulative $U_i$ multiplies by at least three between consecutive pure blocks. The sum of their values is at most $3U/2$, so the total pure cost is less than $3krU$. At any remaining edge, $e_{i+1}\ge1/(EU_i u_i)$ and $e_i+1<2$ show that $2^{b_i}<2EU_i$, hence $b_i<\log_2(2EU)$. There are at most $\Omega(U)$ such edges. By (2),
\[
 \ell < 3rU+\frac{\Omega(U)\log_2(2EU)+\log_2(EU)}{k}<4rU.
\]
For the last inequality, $r\ge2k+1$ and $\log_2 E\le k+1$. The extra term after $3rU$ is at most $\Omega(U)+1+((\Omega(U)+1)\log_2U+2\Omega(U)+1)/k$, which is at most $4U$ by $k\ge4$, $\Omega(U)\le\log_2U$, $\log_2 U\le U$ and $(\log_2 U)^2\le2U$.

If the whole top subtree has no fork, apply the cost calculation to the entire path regardless of row size. It has no simple boundary and $U\mid D$, so $\ell<4rD$. If $\ell\ge4rD$, there is therefore a first fork. The same cost estimates before that row give $C_i<3krD+\Omega(D)\log_2(2ED)$, since the non-unary odd multipliers before the fork come entirely from $D$. The fork row has value greater than $2^{a-C_i}/(ED)$. This bound permits repeated output at any number of rows allowed by $D$ before the first fork.

More generally, under one-path concentration at $B$, the product of the simple boundary primes exceeds $\ell/(4rD)$. Their rows are pairwise incomparable, so if $\ell>4rD$ there are more than $\log_B(\ell/(4rD))$ of them. The size of an individual boundary prime can still be small.

## Three incomparable primes in a logarithmic phase window

Fix $D$, $c_0>0$ and $0<\eta<1$. Suppose
\[
 c_0\log_2\ell\le k\le(1-\eta)\log_2\ell.
\]
For all sufficiently large $\ell$, there are at least three pairwise incomparable simple primes above $B=2^{c\sqrt{\log\ell\log\log\ell}}$ for a sufficiently small $c>0$ depending on this window. First, the initial layer has some prime factor $r>B$. Otherwise its prime factors, which are all simple for large $k$, form a small antichain and their product is at most $B^{M(B)+\Omega(D)}$, less than $2^k+1$ for small $c$. Here $M(B)=O(\log B/\log\log B)$ as in the [smooth-seed estimate](erdos1052-unrestricted-width-cut.md#consequence-for-growing-binary-exponents).

Also $r\le E\le 2\ell^{1-\eta}$ and $D B^{M(B)+\Omega(D)}\le\ell^{\eta/2}$ when $c$ is small enough. If the top layer is prime, having all its primes above $B$ on a single path would contradict (1). Thus its subtree contains two incomparable primes above $B$. If the top layer is composite, it already supplies two distinct simple roots exceeding $2a$ for $\ell>D$, by the [primitive-factor argument](erdos1052-prime-index-pure-stem.md#when-the-interruption-must-be-a-fork). In both cases the initial-layer root $r$ lies outside the two top-layer branches.
