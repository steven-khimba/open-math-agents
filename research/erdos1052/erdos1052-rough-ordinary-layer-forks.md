# Large forks in rough binary layers at general dyadic phase

Let $a=km$ for a unitary perfect number, where $k\ge4$ is a power of two and $m$ is odd, and let $D$ be its binary transfer. Choose an odd divisor $d=st\mid m$ with $\gcd(s,t)=1$, $t$ squarefree and $\mu(t)=-1$. Write $p$ for the least prime divisor of $t$, and put
\[
 F_{k,d}=\Phi_{2kd}(2),\qquad E=F_{k,s}.
\]
Suppose $F_{k,d}$ is prime, with $p>\max(s,D)$. Choose a prime $r\mid E$ above both a cutoff $B\ge3$ and every prime divisor of $D$. If the simple primes above $B$ in the tree of $F_{k,d}$ are nonempty and all comparable, then
\[
 p<4srU,\qquad U\le D B^{M(B)+\Omega(D)},
 \tag{1}
\]
where $U$ is the product of repeated output and simple boundary primes of the retained path, and $M(B)$ counts Mersenne primes at most $B$. Here no restriction on the support of $D$, the number of terminals or the number of branches below $B$ is imposed.

## The mixed-layer residual

The ordinary cyclotomic formula is
\[
 F_{k,d}=\prod_{v\mid d}(1+2^{kv})^{\mu(d/v)}.
\]
Since $\mu(t)=-1$, the subproduct over $v\mid s$ is exactly $E^{-1}$. Every other factor and its inverse are one modulo $2^{kp}$, since $v\ge p$. Hence
\[
 EF_{k,d}\equiv1\pmod {2^{kp}}.
\]
For the prime root $P=F_{k,d}$ this gives $P=2^A Y/E+1/E$ with $A\ge kp$, $Y$ positive odd and $\gcd(E,Y)=1$.

All prime factors of $F_{k,d}$ have order $2kd$ when $p>\max(s,D)$. Indeed an imprimitive factor must be the largest prime divisor of $d$, and occurs also in an earlier seed layer. It would then be repeated and divide $D$, which contradicts the condition on $p$. Primitive factors also exceed $D$ and are simple. In particular a composite $F_{k,d}$ immediately gives two incomparable roots of size at least $2kd+1$.

Likewise $r\mid E$ with $r\nmid D$ must be a simple root in layer $s$, and has order $2ks$. Its occurrence there is unique, so it is absent from every simple subtree of layer $d$. Because $E\mid 2^{ks}+1$, the order of two modulo $E$ is exactly $2ks$, and $v_r(E)=v_r(2^{2ks}-1)$.

## The cost of the retained path

If the primes above $B$ are all comparable, they form a path starting at $P$, since simple ancestors are larger. For a retained row with a retained child, write $p_i+1=2^{c_i}u_i p_{i+1}$. Here $u_i$ contains all repeated output and all boundary children at this row. Those boundary vertices are distinct, at most $B$, and form an antichain. Assigning them distinct terminal descendants gives the bound on $U$ in (1). All prime divisors of $U$ are smaller than $r$.

Let $C_i,U_i$ be the cumulative dyadic cost and odd multiplier product above row $p_i$. Starting at $P$, the exact error is
\[
 e_i=p_i-\frac{2^{A-C_i}Y}{EU_i},\qquad
 e_{i+1}=\frac{e_i+1}{2^{c_i}u_i},\qquad e_0=1/E.
\]
As long as $C_i<A$, the error lies in $(0,1)$, with odd reduced denominator $d_i$ divisible by $E$ and dividing $EU_i$. On a pure block this denominator is constant. The backwards doubling cycle on its odd numerators takes $L=\operatorname{ord}_{d_i}(2)$ dyadic bits, and acts on actual rows by $2^L p'=p+(2^L-1)e_i$.

The order $L$ is at most $2ksU_i$. At each prime $q$ of $E$, lifting bounds the order at $q^{v_q(E)+v_q(U_i)}$ by a divisor of $2ks\,q^{v_q(U_i)}$. Each prime power $q^v$ of $U_i$ outside $E$ contributes an order dividing $q^{v-1}(q-1)$. Their least common multiple is bounded by the stated product, and is coprime to $r$, because $r>2ks$ and every prime dividing $U_i$ is below $r$. Therefore $v_r(2^L-1)=v_r(E)=v_r(d_i)$ and the cycle is a nontrivial translation modulo $r$. Within $r$ such cycles one row would be divisible by the reserved simple prime $r$, impossible. Each pure block spends less than $2ksrU_i$ bits. Between pure blocks $U_i$ increases by at least three, so the total pure cost is less than $3ksrU$.

Put $z=\log_2U$, $K=EU$, $L_0=\lceil\log_2(2K)\rceil$, and $G=L_0+\lceil\log_2(KU)\rceil+1$. At a row with $A-C_i\ge G$, the numerator of $p_i+1$ over $EU_i$ is $2^{A-C_i}Y+EU_i(e_i+1)$, with the second term positive and at most $2K$. Hence $c_i\le L_0$, and the odd successor exceeds $U$. It cannot be made up solely of boundary factors and repeated output. The path must therefore continue at such a row. At the first exit from this margin, the last edge costs at most $L_0$ and its child still has $C_i<A$. The translation proof covers all pure blocks through that edge. Since at most $\Omega(U)$ edges are charged, it follows that
\[
 kp\le A<3ksrU+\Omega(U)L_0+G.
\]
If the margin fails already at the root, the last inequality holds directly. Since $\log_2 E\le ks+1$, one has $L_0\le ks+z+3$ and $G\le2ks+3z+6$. Using $z\le U$, $z^2\le2U$, $k\ge4$ and $r\ge2ks+1$, the remaining terms divided by $k$ are at most $srU$. This proves (1).

## A terminal bound at fixed dyadic part

At fixed $k,s,D$, no lower prime larger than the transfer support is needed for a terminal bound. Suppose every prime $q$ of $E$ has $v_q(E)\ge v_q(2^{\operatorname{ord}_q(2)}-1)$. This holds in particular at $s=1$, and whenever $\gcd(s,D)=1$: in the latter case an imprimitive prime of $E$ would divide $s$ and would repeat in the seed, which forces it to divide $D$. For $p$ sufficiently large, a layer $st$ with just one simple terminal must spend a unit of transfer at a Wieferich prime in its own tree.

Indeed its entire simple tree is a single path if the layer is prime, with only repeated odd multipliers and $U\le D$. In a pure block take the largest prime $q$ of the denominator $d_i$. Its order cycle is again a nontrivial translation whenever $v_q(d_i)\ge v_q(2^{\operatorname{ord}_q(2)}-1)$, now using that the orders at the smaller prime powers cannot add a factor $q$. Every prime of $E$ remains in $d_i$ with its full valuation. Therefore, unless the layer spends a Wieferich unit, all pure blocks have cost below $(ED)^2$, by the [fractional-residual argument](erdos1052-twice-prime-five-terminals.md#an-early-fork-from-a-fractional-residual). With at most $\Omega(D)$ charged edges the total cost before exiting the margin is bounded in terms of $k,s,D$. The initial margin $kp$ grows without bound, so the path cannot exit or terminate there. Composite layers already have two simple roots. This argument also applies at $k=1,2$ whenever the same protection condition holds.

In particular, at fixed $k\ge4$ and $D$, take $r_0\ge1$ sufficiently large distinct prime divisors of $m$ and the squarefree divisor layers they generate. The $2^{r_0-1}$ odd-cardinality layers use $s=1$ above. The $2^{r_0-1}-1$ noninitial even-cardinality layers each have at least one simple terminal by primitivity at orders exceeding $D$. Thus the noninitial layers in this collection alone have at least $3\cdot2^{r_0-1}-1-\min(2^{r_0-1},w(D))$ terminals, where $w(D)$ counts Wieferich factors of the transfer with multiplicity. Each deficient layer needs its own valuation unit, by disjoint simple supply.

## A window for many incomparable primes

Fix $D$, an odd integer $s\ge1$, and $c_0,\eta>0$ with $\eta<1$. Suppose $m$ is divisible by $s$ and by $r_0\ge1$ distinct primes outside $s$, with smallest one $p_0$, and assume
\[
 c_0\log_2 p_0\le k\le\frac{1-\eta}{\varphi(s)}\log_2 p_0.
\]
For all sufficiently large $p_0$ there are at least $3\cdot2^{r_0-1}\tau(s)$ pairwise incomparable simple primes above $B=2^{c\sqrt{\log p_0\log\log p_0}}$ for a sufficiently small fixed $c>0$.

Indeed for each $s'\mid s$, the layer $E'=F_{k,s'}$ has $\log_2 E'=k\varphi(s')+O(1)$ by the Möbius formula, with a uniform error from summing $\log(1+2^{-kv})$. Its prime roots are simple for large $k$ because even an imprimitive factor has base-two order with the full dyadic part and therefore exceeds $2k$. If all its roots were at most $B$, their product would be bounded by $B^{M(B)+\Omega(D)}$, using their disjoint terminal descendants. This is less than $E'$ for sufficiently small $c$, so there is a lower-layer root $r>B$. Also $r\le E'=O(p_0^{1-\eta})$ and $D B^{M(B)+\Omega(D)}\le p_0^{\eta/2}$ when $c$ is small enough.

For each fixed $s'\mid s$, take all squarefree products $t$ of the $r_0$ rough primes. The empty product supplies at least the one lower-layer prime just found. A nonempty even-cardinality product supplies at least one primitive seed root above $B$. For an odd-cardinality product, a composite layer supplies two roots above $B$, while a prime layer cannot have all its large primes on one path by (1), since $s'rU=o(p_0)$. Thus it supplies two incomparable primes of that size. The selected layers are distinct and descend from distinct simple seed roots. Summing one per even-cardinality product and two per odd-cardinality product proves the count. This gives a size and branching restriction in the stated dyadic growth window. It does not bound the number of branches available at unrestricted width.
