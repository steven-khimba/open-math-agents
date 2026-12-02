# Incomparable large primes in the binary forest

Fix binary transfer $D>1$ and write $a=v_2(n)$. Let $\log_2^* x$ be the number of iterations of $\log_2$ needed to reach at most one. For sufficiently large $a$, two incomparable simple primes in the binary forest exceed
\[
 2^{c\,\log_2^* a\,\log_2(2+\log_2^* a)}
\]
for some absolute $c>0$. Incomparable means that neither is a descendant of the other, so they lie in different seed components or on different branches. The unconditional cutoff grows slowly. At the larger cutoff $B=2^{c'\sqrt{\log a\log\log a}}$, concentration on one path instead forces a specific Wieferich boundary condition.

## The one-path reduction

Suppose all simple binary primes above a cutoff $B\ge3$ are comparable. If there are none, the [smooth-seed bound](erdos1052-unrestricted-width-cut.md#smooth-part-of-the-seed) gives $a<\log_2 D+(M(B)+\Omega(D))\log_2 B$, where $M(B)$ counts Mersenne primes at most $B$. Otherwise the retained rows form one path, since every simple ancestor of a vertex above $B$ is also above $B$.

List this path from bottom to top as $p_0,\ldots,p_N$. Write
\[
 p_0+1=2^{b_0}u_0,\quad p_i+1=2^{b_i}u_i p_{i-1}\ (i\ge1),\quad
 E p_N=2^a+1,
\]
folding every off-path child and repeated output into the odd multipliers $u_i$. The odd integer $E$ consists of the direct repeated seed part and all other simple seed roots. Set $T=E\prod_i u_i$. The simple factors in $T$ are exactly the boundary of the retained path and are squarefree by unique simple supply. They form an antichain of primes at most $B$. Assigning distinct terminal descendants gives
\[
 T\le D B^{M(B)+\Omega(D)},\qquad
 \Omega(T)\le M(B)+2\Omega(D).
 \tag{1}
\]
The repeated-supported part of $T$ divides $D$. No prime divisor of $T$ is on the retained path.

Write $C_i=\sum_{h=0}^i b_h$, $C=C_N$, and $j=a-C$. At $D>1$ the binary simple cost is $a-\lfloor\log_2D\rfloor$, so $j\ge1$. The path abundance is $2^C T/(2^a+1)$ and lies strictly between one and two. It follows that $2^j<T<2^{j+1}$: the upper bound follows because $T\ge2^{j+1}+1$ would give $2^C T\ge2^{a+1}+2^C\ge2(2^a+1)$. Thus $j=\lfloor\log_2 T\rfloor$ and $T\ge3$.

## A bound using only the number of odd multipliers

As in the [one-terminal calculation](erdos1052-one-terminal-chain.md#an-explicit-one-terminal-bound-uniform-in-the-transfer), set
\[
 d_i=\frac{T}{\prod_{h=0}^i u_h},\qquad
 e_i=p_i-\frac{2^{j+C_i}}{d_i}.
\]
Then $e_N=1/E$ and $e_{i+1}=2^{b_{i+1}}u_{i+1}e_i-1$. Reading backwards gives $0<e_i\le1$ and the reduced denominator is $d_i$. A step with $u_{i+1}>1$ costs at most $\log_2(2T)$, since $e_i\ge1/T$ and $e_{i+1}+1\le2$. There are at most $\Omega(T)$ such steps.

At $a\ge4$ there is no edge with $d_i=1$: in this case $e_i=1$, and all later edges would have multiplier two. If there is a later edge, then $E=1$ and the seed is prime, so $a$ is a power of two. The last edge would have child $2^{a-1}+1$, composite since $a-1$ is odd and at least three.

On a stretch with all $u_{i+1}=1$, the denominator $d=d_i>1$ stays fixed. If $e_i=n/d$ in lowest terms, each cost is the first $b$ with $2^b n>d$ and the next numerator is $2^bn-d$. These are the odd residues met on the multiplication-by-two cycle modulo $d$. A full cycle takes $\ell=\operatorname{ord}_d(2)$ dyadic bits and acts on the actual primes by
\[
 p\longmapsto 2^\ell p-e_i(2^\ell-1).
\]
The map is an affine permutation modulo the starting prime $p_i$. Within at most $p_i$ cycles it would revisit residue zero. All later vertices are strictly larger primes, so the stretch spends fewer than $p_i\ell\le T^2 2^{C_i}$ bits. Here $p_i<2^{C_i}\prod_{h\le i}u_h\le2^{C_i}T$.

If $2^a\ge2T$, the path abundance is at least $(1+1/T)/(1+1/(2T))=1+1/(2T+1)$. The path growth $p_i-1\ge2^i(p_0-1)$ gives an abundance at most $1+2/(p_0-1)$ by telescoping. Thus $p_0\le4T+3$ and $b_0\le\log_2(4T+4)$. If $2^a<2T$, the bound below holds directly.

Group the remaining path into at most $\Omega(T)+1$ pure stretches each followed by one charged edge when present. Put $Y=C_i+4T^2$ at the start of each group. The bounds above give
\[
 Y_{\rm next}\le C_i+T^2 2^{C_i}+\log_2(2T)+4T^2\le 2^Y.
\]
The initial $Y$ is at most $5T^2$ and the final $Y$ bounds $a=C+j$. Consequently, for $a\ge4$,
\[
 \log_2^* a\le \Omega(T)+1+\log_2^*(5T^2).
 \tag{2}
\]
At fixed $D$, equations (1) and (2) give $\log_2^*a=O_D(\log B/\log\log B)$ under one-path concentration, using the [Mersenne count bound](erdos1052-unrestricted-width-cut.md#consequence-for-growing-binary-exponents). More precisely, the term $M(B)$ has an absolute implied constant, the added $2\Omega(D)$ is fixed, and $\log_2^*(5T^2)=O_D(1)+O(\log_2^* B)$. Let $s=\log_2^*a$ and take $\log_2 B=c s\log_2(2+s)$ with sufficiently small absolute $c$. The right side of (2) is then less than $s$ for all sufficiently large $a$ at fixed $D$. This proves the unconditional incomparable-prime claim.

## A stronger cutoff and its Wieferich exception

For an odd prime $q$, put $\lambda(q)=v_q(2^{\operatorname{ord}_q(2)}-1)$. On a pure stretch of denominator $d>1$, take its largest prime divisor $q$. If $v_q(d)\ge\lambda(q)$, then $v_q(2^\ell-1)=v_q(d)$ for $\ell=\operatorname{ord}_d(2)$. Indeed orders at the powers of smaller primes have order coprime to $q$, while lifting at the $q$-part gives $v_q(\operatorname{ord}_{q^{v_q(d)}}(2))=v_q(d)-\lambda(q)$. The affine map above is then a nontrivial translation modulo $q$. Since $q$ is outside the retained path, primality limits the stretch to fewer than $q\ell\le d^2$ dyadic bits.

If every pure stretch has that property, the successive denominators decrease by factors of at least three, and the total pure cost is at most $(9/8)T^2$. Including the bottom, charged and seed costs gives $a<4T^2$. For fixed $D$ and $B=2^{c'\sqrt{\log a\log\log a}}$ with sufficiently small $c'>0$, equation (1) gives $4T^2<a$ for all sufficiently large $a$. Thus at this cutoff either there are two incomparable primes or some pure stretch has a largest denominator prime $q$ with
\[
 1\le v_q(d)<\lambda(q).
\]
Such a $q$ is Wieferich for base two. It is larger than every prime divisor of $E$. In fact $d$ is a multiple of $E$, and for each $q\mid E$, the valuation in $E$ is its full seed valuation. Since $2^a\equiv-1\pmod q$, that valuation is at least $\lambda(q)$ by lifting. In particular, if no prime of the fixed transfer is Wieferich, the deficient $q$ must be an off-path simple child of the retained path, with $q\le B$. The condition also cannot occur when all such off-path children are uncharged terminals and the transfer has no Wieferich prime, since a Mersenne prime $q$ satisfies $\lambda(q)=1$.

## Polynomial cutoffs in the split-layer cases

For comparison, write $a=km$ with $k$ a power of two and $m$ odd. If $m$ is composite, use the cyclotomic indices $m$ and $m/\ell$, with $\ell$ the least prime divisor of $m$. Both have primitive prime factors of orders $2km$ and $2km/\ell$ by the [binary primitive-layer argument](erdos1052-one-terminal-chain.md#a-uniform-bound-from-the-divisor-layers), apart from the isolated order-six exception at $a=9$. Since $m/\ell\ge\sqrt m$, each prime is at least $2\sqrt a+1$. The primes are distinct by their orders and must both be simple when $a$ is sufficiently large at fixed $D$. They are already disjoint seed roots.

For $m=1$, every seed prime has order $2a$, so a composite seed gives two disjoint simple roots at least $2a+1$ for large $a$. For prime $m=\ell>D$, an imprimitive prime of the top layer could only be $\ell$ with order $2k$, by the [imprimitive-factor criterion](erdos1052-layer-strata.md#removing-a-possible-imprimitive-factor). It would then occur also in the initial layer, making $\ell$ repeated and a divisor of $D$. Thus if the top layer is composite, it likewise has two distinct simple roots at least $2a+1$. When $k=2$ and $\ell>D$ is large, the elementary split
\[
 2^{2\ell}+1=(2^\ell+2^{(\ell+1)/2}+1)(2^\ell-2^{(\ell+1)/2}+1)
\]
gives two coprime factors exceeding five. The only possible nonprimitive seed prime is five, of seed valuation one for $\ell\ne5$. Each factor therefore supplies one of these large roots.

## Every large odd exponent and every large power of two

At fixed $D$, every sufficiently large odd $a$ has two incomparable simple primes at least $2\sqrt{a-4}+1$. The composite and split prime-index cases are already covered. If $a$ is prime and $P=(2^a+1)/3$ is prime, then $P$ is simple for sufficiently large $a$. The equality
\[
 P+1=4(2^{a-2}+1)/3
\]
shows that deleting $P$ and replacing the binary exponent by $a-2$ gives another unitary perfect number. Indeed the ratios of the old to new integer and of the old to new unitary-divisor sum both equal $4P$. The odd core stays fixed. The seed used to supply $3$ and $P$, and $P$ supplied the remaining factors of $2^{a-2}+1$ with multiplicities. Those factors and the original copy of $3$ now come directly from the new seed, so the binary transfer stays $D$. This operation promotes the simple children of $P$ to simple seed roots and preserves ancestry among every pair of surviving vertices.

If the exponent $a-2$ is again prime and its top factor prime, repeat the operation. For $a\ge11$, at least one of $a,a-2,a-4$ is composite, since one is divisible by three and each exceeds three. Thus within two reductions one reaches a split or composite case, and its incomparable pair persists in the original forest. The bound follows since the final exponent is at least $a-4$.

For $a$ a power of two, a composite Fermat seed gives two disjoint roots as above. If the seed $P=2^a+1$ is prime, it is simple for large $a$. The identity $P+1=2(2^{a-1}+1)$ lets one delete $P$ and replace $a$ by $a-1$, preserving unitary perfection, the transfer and ancestry among the remaining vertices. Applying the odd case proves the corresponding lower bound $2\sqrt{a-5}+1$. These reductions leave the prime-index case with $k\ge4$ and a prime top factor when the initial layer is too small to furnish another comparable-size root.
