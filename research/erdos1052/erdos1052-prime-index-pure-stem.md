# A forced interruption below a prime top layer

Let $a=k\ell$ be the binary exponent of a unitary perfect number, with $k\ge4$ a power of two and $\ell\ge11$ an odd prime. Write $X=2^k$, $E=X+1$, and
\[
 P_j=\frac{X^j+1}{E}\quad(j\text{ odd}),\qquad
 W_j=\frac{X^{j-1}-1}{E}.
\]
Suppose the top layer $P_\ell$ is a simple prime. A pure unary row here means one whose entire odd successor consists of a single simple child. A descent from $P_\ell$ must encounter a fork or a row supplying repeated odd transfer. The total dyadic cost strictly above that row is less than $4k$, and is less than $2k$ when $\ell-2$ is composite. This does not impose a width or depth limit on its other descendants.

## The exact cycle

Start at a prime $P_j$ with odd $j\ge5$. Since $P_j=1+XW_j$ and $W_j$ is odd, its descendants along a pure unary run are forced to start with
\[
 p_i=1+2^{k-i}W_j,
 \qquad 0\le i\le k-1.
 \tag{1}
\]
For $0\le i<k-1$, the successor has dyadic cost one and odd factor $p_{i+1}$. The final successor in this block is
\[
 p_{k-1}+1=2(1+W_j)=2^{k+1}P_{j-2}.
 \tag{2}
\]
Thus a full pure cycle has $k-1$ rows of cost one and one row of cost $k+1$, and ends at $P_{j-2}$. If $j-2$ is composite, choose any proper divisor $d>1$ of $j-2$. Then
\[
 P_{j-2}=\frac{X^d+1}{X+1}\cdot\frac{X^{j-2}+1}{X^d+1}
\]
has two integer factors greater than one. It cannot be the child at the end of a pure cycle. Among $\ell,\ell-2,\ell-4$ at least one is divisible by three, and all exceed three. Since $\ell$ is prime, one of the first two pure cycles cannot finish. All the rows in (1) for $j=\ell$ or $j=\ell-2$ exceed $2^{k(\ell-4)}$: their smallest possible value is $1+2W_j=2X P_{j-2}-1>X^{j-2}$. In particular the interrupting row is still large.

## When the interruption must be a fork

For any odd prime $q\mid W_j$, every row in (1) has $p_i+1\equiv2\pmod q$. If every prime dividing the binary transfer $D$ divides $W_j$ throughout the one or two cycles under consideration, none of their rows can supply repeated output. The first interruption must then be a fork into at least two simple children. For example, this holds whenever
\[
 \operatorname{ord}_q(2)\mid k\qquad\text{for every }q\mid D,
\]
since then $X\equiv1\pmod q$, $q\nmid E$, and $q\mid W_j$ for every odd $j$. This includes every power-of-three transfer when $k\ge4$, as well as a fixed transfer supported on primes with power-of-two orders once $k$ exceeds their orders.

There is a size version when $\ell-2$ is composite. Take $B\ge3$ containing the repeated support of $D$, and assume every odd prime $q\le B$ divides $W_\ell$. The first cycle cannot finish, and its intermediate rows supply no odd prime at most $B$, so its first interruption is a fork into at least two simple children above $B$. If the top layer is composite, $\ell>D$ and $2a\ge B$, it gives two incomparable seed roots directly. The only possible imprimitive factor is $\ell$, which would divide $E$ and therefore occur at least twice in $2^a+1$, forcing $\ell\mid D$. All the top-layer factors thus have order $2a$, exceed $D$, and are distinct simple seed roots.

One sufficient condition for the first-cycle hypothesis is
\[
 \ell\equiv1\pmod{\operatorname{lcm}_{3\le q\le B,\ q\ \mathrm{prime}} q(q-1)}.
 \tag{3}
\]
For $q\nmid E$, Fermat's congruence gives $q\mid X^{\ell-1}-1$ and hence $q\mid W_\ell$. For $q\mid E$, put $h=(\ell-1)/2$. Since $X^2\equiv1\pmod q$ and $q\mid h$, the quotient $(X^{2h}-1)/(X^2-1)$ is $h\equiv0\pmod q$. As $(X^2-1)/E=X-1$, this again gives $q\mid W_\ell$. The conditions in (3) and that $\ell-2$ be composite are compatible: one may require $\ell\equiv2\pmod s$ at a prime $s>B$ and take $\ell>s+2$. Both congruences are coprime to their moduli.

The uniform forced interruption only controls the parent scale and the position of the fork. Without the small-prime condition, one child can be small, and a repeated output can interrupt the pure cycle if the transfer support is not excluded by the congruence.

## The number of incomparable primes at a large dyadic phase

Fix $D$. Write any binary exponent as $a=km$ with $k$ a power of two and $m$ odd. For all sufficiently large $k$, the binary forest contains at least $\tau(m)+1$ pairwise incomparable simple primes at least $2\sqrt{k-5}+1$, where $\tau(m)$ is the number of divisors of $m$.

First the initial layer $2^k+1$ always supplies two incomparable primes of that size. If it is composite, every prime factor has order $2k$ and exceeds $D$ for large $k$, so there are two distinct simple roots. If the initial layer is prime, its odd successor is $2^{k-1}+1$. At an odd composite index $j\ge k-5$, distinct primitive factors in the layers indexed by $j$ and $j/\ell_0$, where $\ell_0$ is its least prime factor, are at least $2\sqrt j+1$ by the [binary primitive-layer argument](erdos1052-incomparable-large-binary-primes.md#polynomial-cutoffs-in-the-split-layer-cases). These factors exceed $D$ for sufficiently large $k$ and hence are simple. For odd prime $j\ge k-5$, the same argument gives two distinct simple factors if $(2^j+1)/3$ is composite. If that quotient is prime, it is the large child $p=(2^j+1)/3$, whose odd successor is $(2^{j-2}+1)/3$. This allows the local descent to continue at $j-2$. Omitting the factor three never affects the two large children in a split or composite case. One of $k-1,k-3,k-5$ is composite for large $k$, so the descent supplies the required incomparable pair inside the initial component.

For every other divisor $d\mid m$, a primitive prime in layer $d$ has order $2kd$ and is at least $2kd+1$. It exceeds $D$ and is simple. These roots are distinct from each other and lie outside the initial layer by their orders. Together with the two incomparable primes inside the initial layer, they give the stated count.

As a local check of the pure-stem arithmetic, for $k=4$ and $\ell=23$ the prime $P_\ell=291280009243618888211558641$ has successor $2\cdot11\cdot97591777\cdot135667172247150443$. All four displayed odd values are certified prime by PARI. This example certifies an exact fork at the top row, without imposing the rest of the unitary-perfect balance.
