# Controlling phase collisions in pure binary trees

Select any nonempty collection of pure binary-forest components in a unitary perfect number. Suppose each selected component has a nonterminal root, every internal row costs one and has at least two children, and each internal row has an even number of terminal children. Purity means no repeated odd output anywhere in a selected component. The terminal primes are then distinct Mersenne primes $2^{c_i}-1$. Write $d_i$ for their depths from their own roots, $\tau=\min_i c_i\ge5$, and $\ell$ for the depth of the terminal with exponent $\tau$. There is no bound on the depths of the other terminals. Put
\[
 B=\max(\ell,2\ell-2),\qquad P=\prod_{\text{selected roots}}p.
\]
If $B\le\tau+2$, then
\[
 v_2(P-1)\le\tau+B.
 \tag{1}
\]
This estimate permits ties at the least weighted terminal exponent $c_i+d_i$. It uses that the terminal exponents are distinct and odd, which is essential to the carry count.

## The carry estimate

Set $e_i=c_i+d_i$, $e=\min_i e_i$, $S=\sum_i 2^{e_i}$ and $s=v_2(S)$. If $s=e$, then $s\le\tau+\ell$. If $s>e$, take a summand of exponent $e$ and perform binary carries until the sum is in standard binary form. The marked summand is carried at least $s-e$ times, since no final bit lies below position $s$. At each carry before position $s$ it meets a disjoint group containing at least one original summand with exponent below $s$. Thus there were at least $s-e+1$ summands below $s$. Every such summand has $c_i\le s-2$, as $d_i\ge1$. The odd exponents $c_i$ are distinct, so there are at most $\lfloor(s-\tau)/2\rfloor$ of them. Therefore
\[
 s-e+1\le\left\lfloor\frac{s-\tau}{2}\right\rfloor,
 \qquad s\le2e-\tau-2\le\tau+2\ell-2.
\]
Both cases give $s\le\tau+B$.

To pass from this sum to the seed product, substitute each terminal as $-1+2^{c_i}$ in its tree. At each internal row the product equation is $p=2\prod_{w}p_w-1$. Setting all terminal markers to zero gives value one at every internal row, since the negative signs from its immediate terminals occur in pairs. A singleton terminal marker acquires a negative sign and a factor $2$ for every ancestor, giving the linear term $-2^{e_i}$. Any monomial with at least two terminal markers has valuation at least $2\tau+3$: the two smallest terminal exponents sum to at least $2\tau+2$, and a marked terminal always has an internal ancestor supplying a factor $2$. This holds after multiplying over the selected roots as well. Hence
\[
 P-1\equiv-S\pmod{2^{2\tau+3}}.
\]
The hypothesis $B\le\tau+2$ ensures $s<2\tau+3$, so $v_2(P-1)=s$ and (1) follows.

## Excluding Proth factors with a colliding minimum

A positive odd integer $Z>1$ of exact phase $N=v_2(Z-1)$ is a Proth number if $Z=1+j2^N$ for odd $j<2^N$. In particular it must satisfy $Z<1+2^{2N}$.

For a single selected root, let $C$ be its total component cost. The path to the terminal of exponent $\tau$ has $\ell$ internal rows. At the bottom it reaches two or more terminals. At each earlier row it leaves at least two terminals off the path: either there are at least two terminal children, or an off-path internal child has an even positive number of terminals below it. The off-path sets are disjoint, so the component has at least $2\ell$ terminals and
\[
 C\ge 2\ell\tau+4\ell^2-\ell.
\]
This is at least $2(\tau+B)+1$ for every $\ell\ge1$. Since the component abundance is strictly below two, $P>2^{C-1}$. With (1) this excludes a Proth root whenever $B\le\tau+2$, regardless of the depth of any other leaf.

For a selected collection, write $a=v_2(n)$, $C$ for its total cost, $b=a-C$, and $Q=(2^a+1)/P$. Assume the binary transfer is greater than one. The same [complementary-factor bound](erdos1052-high-phase-neutral-trees.md#a-bound-for-the-complementary-seed-factor) gives $b\ge3\tau-1$ and $Q>2^b$. Since $1<P<2^C$ and $a\ge C$, we have $a>v_2(P-1)$. The exact seed identity $PQ=2^a+1$ then gives $v_2(Q-1)=v_2(P-1)$. If $\tau\ge2B+2$, then $b\ge2(\tau+B)+1$ and (1) applies, so $Q$ cannot be a Proth number. This condition includes $\ell=3$ and $\tau\ge11$, where the minimum can be shared by exponents $\tau$ at depth three and $\tau+2$ at depth one.

In particular, suppose the direct repeated seed part is one, precisely one root is charged, and all other roots meet the pure-tree shape above. If there is at least one pure root, apply the complementary test to all pure roots and the individual test to each pure root. A proper Proth prime factor of the seed excludes this configuration if each pure tree has $B\le\tau+2$ for its individual parameters, and the collection has $\tau\ge2B+2$. These are depth conditions at the smallest terminal exponents. The other depths, number of uncharged roots and total width can vary.

## The cost of reaching a larger exact phase

The carry count and polynomial congruence still hold at $\tau=3$, where the terminal exponents are again distinct and odd. For one selected root, put $N=v_2(P-1)$. The congruence implies $2^{\min(N,2\tau+3)}\mid S$, so the bound for $v_2(S)$ gives
\[
 \max(\ell,2\ell-2)\ge\min(N-\tau,\tau+3).
 \tag{2}
\]
By the binary order restriction, if $t=v_2(a)\ge2$, then $N\ge t+2$. Equation (2) therefore bounds the depth of the least terminal in terms of just $t$ and $\tau$. The corresponding costs $2\ell\tau+4\ell^2-\ell$ sum across distinct roots against the same binary budget $a-\lfloor\log_2 D\rfloor$ at binary transfer $D>1$.

If $P$ is Proth, we must have $N\ge2\tau+3$. Indeed otherwise $N=v_2(S)\le\tau+B$, so $C\ge2N+1$. The component abundance is strictly below two, giving $P>2^{C-1}\ge2^{2N}$, which a Proth number cannot satisfy. Now (2) gives $\ell\ge(\tau+5)/2$. The Proth condition and the same abundance inequality imply $C\le2N$. Combining these bounds gives the necessary condition
\[
 N\ge \left\lceil\frac{(\tau+5)(4\tau+9)}{4}\right\rceil.
 \tag{3}
\]
At $\tau\ge3$, the bound $\ell\ge(\tau+5)/2$ requires at least eight terminals. The eight smallest eligible exponents are $3,5,7,13,17,19,31,61$, of sum $156$. Thus $C\ge156+4=160$ and $N\ge80$. At $\tau\ge5$, the ten smallest eligible exponents are $5,7,13,17,19,31,61,89,107,127$, of sum $476$. Thus $C\ge476+5=481$ and $N\ge241$. The [Mersenne compositeness replay](erdos1052-unrestricted-width-cut.md#exact-cutoff-experiment) certifies these lower bounds using only Fermat witnesses against omitted prime exponents. These phase exclusions impose no depth condition.

At $t\ge2$ with direct repeated seed part one, every selected component omits the terminal $3$, so the threshold $\tau\ge3$ is automatic. If $3$ is simple, the seed product is $2\bmod3$, and one seed root is $2\bmod3$. It must be the unique supplier of $3$. Thus if a selected component contains $3$, it is an immediate child of its root. The singleton at $3$ gives weighted exponent $2+1=3$. Every other singleton has exponent at least four, and all terms of degree at least two have valuation at least six. This forces root phase three, whereas the seed order gives phase at least $t+2\ge4$. If $3$ is repeated, it is absent from every pure component by definition.
