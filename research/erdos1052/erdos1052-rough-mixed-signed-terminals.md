# Fractional residuals in rough mixed signed layers

Let $a=2m$ be the binary exponent of a unitary perfect number with fixed transfer $D>1$. Write $G_d^\sigma$ for the [coprime signed factors](erdos1052-signed-layer-transfer-lower-bound.md#signed-factors-and-their-input-budgets) of $\Phi_{4d}(2)$ at an odd divisor $d\mid m$, with $\sigma\in\{+1,-1\}$. Fix an odd divisor $s\mid m$. Let $d=st$ where $t\mid m/s$, $\gcd(s,t)=1$, and $t$ is squarefree with an odd number of prime factors. For each sign set
\[
 E=G_s^{\sigma\chi_8(t)},\qquad p=\min_{q\mid t}q.
\]
Call a prime $q$ of $E$ protected when $v_q(E)\ge\lambda(q)$, where $\lambda(q)=v_q(2^{\operatorname{ord}_q(2)}-1)$. If $E>1$ and all its primes are protected, then for sufficiently large $p$ in terms of $s,D$ either the signed factor $G_{st}^\sigma$ has at least two simple terminals, or its own forest spends a unit of transfer at a Wieferich prime. In particular every fixed odd prime $s\ge5$ protects both signs, and the conclusion holds for both signs of each such mixed layer.

## The exact initial residual

For odd $c$, put $S_c^\epsilon=2^c+\epsilon2^{(c+1)/2}+1$. The signed Möbius formula is
\[
 G_d^\sigma=\prod_{c\mid d}(S_c^{\sigma\chi_8(d/c)})^{\mu(d/c)}.
\]
Since $\mu(t)=-1$, the subproduct over $c\mid s$ is exactly $E^{-1}$. Every other $c$ is at least $p$, and its factor is one modulo $2^{(p+1)/2}$. These congruences apply also to inverse factors because all are odd. Consequently
\[
 E G_{st}^\sigma\equiv1\pmod {2^{(p+1)/2}}.
 \tag{1}
\]
If the signed factor is a single prime $P$, equation (1) gives $P=2^A Y/E+1/E$ with $A\ge(p+1)/2$ and $Y$ a positive odd integer coprime to $E$.

For large $p$, every prime in $G_{st}^\sigma$ has order $4st$. Indeed an imprimitive prime can only be the largest prime divisor of $st$. It would occur also at a previous layer and therefore occur at least twice in the seed, which forces it to divide $D$. This is impossible when $p>\max(s,D)$. A primitive prime exceeds $D$ and must be simple. Thus a composite sign already has at least two terminals. All prime factors of $E$ are also in the seed, in the layer $s$. They cannot occur on a simple path below the distinct layer $st$: repeated primes cannot occur in a simple path, and simple seed roots have their unique supply filled.

## Charging the exceptional denominator

If a prime sign has just one terminal, its simple tree is a chain. Along it write $p_i+1=2^{c_i}u_i p_{i+1}$, with odd repeated multiplier $u_i$, and let $C_i,U_i$ be the preceding sums of costs and products of multipliers. Then
\[
 e_i=p_i-\frac{2^{A-C_i}Y}{EU_i},\qquad
 e_0=1/E,\qquad e_{i+1}=\frac{e_i+1}{2^{c_i}u_i}.
\]
While $C_i<A$, the reduced denominator is $d_i=EU_i/\gcd(EU_i,Y)$. In particular $E\mid d_i$, and $d_i\le K=ED$. Every $e_i$ lies in $(0,1)$, so $d_i>1$.

On a pure block, let $q$ be the largest prime divisor of its denominator $d$. The [fractional-residual period argument](erdos1052-twice-prime-five-terminals.md#an-early-fork-from-a-fractional-residual) bounds the pure cost by $d^2$ whenever $v_q(d)\ge\lambda(q)$. The proof uses the same nontrivial translation: the orders at smaller primes have order coprime to $q$, so for $L=\operatorname{ord}_d(2)$ one has $v_q(2^L-1)=v_q(d)$. No vertex in this chain can equal $q$, which belongs to $E$ or to repeated output. If a block fails this translation condition, then $q$ is Wieferich. Since $E\mid d$ and all primes of $E$ are protected, $q$ cannot divide $E$. Hence this half has already spent a repeated valuation unit at $q$.

For completeness, put $L_0=\lceil\log_2(2K)\rceil$ and $G=L_0+\lceil\log_2(KD)\rceil+1$. At $A-C_i\ge G$, the numerator of $p_i+1$ with denominator $EU_i$ is $2^{A-C_i}Y+EU_i(e_i+1)$, with the latter term a positive integer at most $2K$. Thus $c_i\le L_0$, and the odd part exceeds $D$, so a nonbranching row must have a simple child. If no pure block fails the translation condition, the total cost before a fork or the first exit from this range is at most $(\Omega(D)+1)K^2+\Omega(D)L_0$. The last step into a first exit keeps $C_i<A$, so the denominator calculation applies there too. If
\[
 \frac{p+1}{2}\ge G+(\Omega(D)+1)K^2+\Omega(D)L_0,
\]
the cost budget cannot reach an exit. A finite chain cannot terminate inside the range either. Thus a one-terminal half must have spent a Wieferich unit, as claimed.

## Clean fixed layers and a terminal count

A primitive factor $q$ at order $4s$ occurs in $G_s^\pm$ with valuation $\lambda(q)$, by the coprime signed split and $2^{2s}\equiv-1\pmod q$. The only possible imprimitive factor is the largest prime of $s$, and lies in just one sign. Thus if $s$ is prime at least seven, both signs are protected. For $s=5$ the imprimitive factor five is non-Wieferich and both signs are also protected. At $s=1$ the sign $E=5$ is protected, and at $s=3$ the sign $E=13$ is protected.

Both $G_s^\pm$ exceed one for every odd $s\ge5$. At $s=5$ they are five and 41. For $s\ge7$, dividing each factor of the signed Möbius formula by its leading power of two gives
\[
 \log G_s^\sigma\ge \varphi(s)\log 2-\log(5/2)-2>0.
\]
Indeed the $c=1$ correction has absolute logarithm at most $\log(5/2)$. At odd $c\ge3$ its absolute logarithm is at most $2\cdot2^{-(c-1)/2}$ and this geometric sum is two. Also $\varphi(s)\ge6$ for odd $s\ge7$. If an imprimitive factor of a composite fixed $s$ is deficient, it affects only one sign and the other sign is still protected.

Now suppose a fixed prime $s\ge5$ divides $m$ and $m$ has $r\ge1$ distinct additional prime divisors above the threshold. Take all $2^{r-1}$ squarefree products $t$ of an odd number of those primes. The layers at $st$ and their signed halves have disjoint simple forests and disjoint transfer allocations. With $w(D)$ the number of Wieferich factors of $D$ counted with multiplicity, they contain in total at least
\[
 2^{r+1}-\min(2^r,w(D))
\]
simple terminals. For example, at $m=s\ell$ with fixed prime $s\ge5$ and growing prime $\ell$, combining the mixed layer with the [twice-prime signed terminal bound](erdos1052-twice-prime-five-terminals.md#the-wieferich-budget) for layer $\ell$ gives at least $8-\min(4,w(D))+\mathbf1_{5\nmid D}$ binary terminals, without counting any terminals from the fixed layer $s$. The argument imposes no upper bound on the number of terminals.

## Every mixed sign must charge, apart from simple three

For fixed prime $s\ge5$, there is also a transfer count from these same mixed layers, independent of the Wieferich support. Let $\varepsilon_3=0$ if three is repeated, absent, or already supplied as a simple prime by the initial seed layer, and let $\varepsilon_3=1$ otherwise. Then
\[
 \Omega(D)\ge 2^r-\varepsilon_3.
\]

To see this, divide each $S_c^\epsilon$ by $2^c$ in the signed Möbius product. Summing the exponents gives $\varphi(st)$. The contribution from $c\mid s$ is $-\log(E/2^{\varphi(s)})$. The absolute remainder is at most $4\cdot2^{-(p-1)/2}$ by summing $2\cdot2^{-(c-1)/2}$ over all odd $c\ge p$. Hence the abundance of a pure sign would approach the dyadic mantissa of the fixed $E$. In detail, its abundance is $2^C/G_{st}^\sigma$, for an integer $C$, and must lie in $(1,2)$. The limiting factor before choosing that power of two is odd $E>1$, so for large $p$ there is exactly one allowable scale.

Put $x=2^{(s-1)/2}$ and $T_s^\pm=1\pm x^{-1}+(2x^2)^{-1}$. When $s\ge7$, the mantissa of the divided lower factor is $(8/5)T_s^\pm\ge7/5$, and the mantissa of the undivided minus factor, when it occurs, is $2T_s^-\ge7/4$. Either target exceeds the [pure abundance cap of 1.319 without simple three](erdos1052-pure-prime-square.md#every-noninitial-layer-at-k1-spends-transfer). A pure sign approaching either can therefore occur only if it uses simple three, which at most one sign can do. For $s=5$, the mantissa of the divided lower factor is $5/4$, and the [no-three gap about $5/4$](erdos1052-single-moving-charge.md#both-signed-factors-need-transfer-at-twice-a-growing-prime) excludes this case.

The remaining mantissa, for an undivided plus factor, is $T_s^+$. The [pure gap at $T_s^+$](erdos1052-single-moving-charge.md#split-seed-factors-for-the-positive-mixed-layer) applies here with the same fixed $s$: for $s\equiv3\pmod8$, the first eligible Mersenne exponents and the terminal tail already give a strict gap. For $s\equiv5\pmod8$, the exact screen gives the strict gap, including the separate small values five and 13. Their omitted primes three and five cannot occur: three would give abundance at least $4/3$, five is repeated when $s=5$, and for $s\ge13$ the target abundance forces every vertex above $x$. Therefore a pure sign at this target is impossible. The $2^r$ signs across the mixed layers must all spend transfer, with the single possible exception measured by $\varepsilon_3$.
