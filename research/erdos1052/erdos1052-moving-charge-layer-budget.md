# Moving charged roots and the abundance budget of their layers

Let $a=km$ for a unitary perfect number, where $k$ is a power of two and $m$ is odd. Write $D>1$ for its binary transfer, $D_d$ for the transfer allocated to the cyclotomic layer $d\mid m$, and $L$ for the number of layers with $D_d>1$. These bounds allow arbitrary width. They separate the number of layers that need their own charged simple roots from the number that can fit into the binary group's abundance.

## The number of large charged roots required by the odd index

Factor $m=st$ with $\gcd(s,t)=1$, where $t>1$ has no prime divisor at most $\max(D,7)$. In an unbounded fixed-transfer family this is also applicable to the subsequence obtained by holding the bounded odd prime powers fixed. Let $u$ count the charged simple seed roots in layers whose index contains a prime of $t$. If such a layer charges, it needs a simple charged root. In fact a repeated direct seed factor $q\mid D$ occurs only at orders $2kd=\operatorname{ord}_q(2)q^j$, $j\ge0$, by the [imprimitive-factor criterion](erdos1052-layer-strata.md#removing-a-possible-imprimitive-factor). No prime above $D$ divides this right-hand side. Every simple root in these layers therefore has order $2kd$ and exceeds $2kd$. In an escaping subsequence each of the counted roots moves.

There are $T_0=\tau(s)(\tau(t)-1)$ such layers. At $k=1$ all charge, so $u\ge T_0$. At $k=2$, only a positive layer can be pure among these layers, and must then contain simple three. There is at most one such exception. Moreover [each prime-index layer above seven](erdos1052-signed-layer-transfer-lower-bound.md#every-prime-index-layer-at-least-seven-spends-both-units) spends a unit in each of its signed halves, so
\[
 u\ge T_0+\omega(t)-\varepsilon_3,
\]
where $\varepsilon_3=0$ if three is repeated, absent, or already supplied as a simple prime by the initial layer, and $\varepsilon_3=1$ otherwise. If the primes of $t$ are sufficiently large in terms of fixed $s,D$, the [rough mixed signed budget](erdos1052-rough-mixed-signed-terminals.md#every-mixed-sign-must-charge-apart-from-simple-three) strengthens this by $f2^{\omega(t)-1}$, where $f$ is the number of prime divisors of $s$ at least five. Indeed for each such prime $s'$ and each odd-cardinality squarefree product $t'$ of primes of $t$, the layer $s't'$ needs both halves to charge. The possible exception here is again simple three, so the two exception counts share one allowance.

At $k\ge4$, a pure layer needs $315\mid b$, where $b=d/\operatorname{rad}(d)$, and must contain the Mersenne terminal $2^{kb+1}-1$. It follows that for each $b$ at most one layer is pure. Thus
\[
 u\ge T_0-\tau\!\left(\frac{s/\operatorname{rad}(s)}{315}\right)
                 \tau\!\left(\frac{t}{\operatorname{rad}(t)}\right),
 \tag{1}
\]
where the first divisor count is zero unless its argument is a positive integer. The possible reduced indices $b$ are products of a divisor of $s/\operatorname{rad}(s)$ and a divisor of $t/\operatorname{rad}(t)$, and the factor 315 must come entirely from the former. For squarefree $t$, the subtraction in (1) is independent of the number of moving primes. These counts apply to the roots in the [exact binary-exponent recovery](erdos1052-charged-layer-determination.md#exact-recovery-from-charged-roots-and-direct-valuations).

## An abundance budget for charged layers at high phase

Put $\omega_d=F_d/2^{k\varphi(d)}$. The ordinary Möbius formula gives the uniform bound $|\log\omega_d|\le 2^{1-k}$, by summing $2^{-kc}$ over odd positive $c$. Here and below $\log$ is natural unless a base is given. If a charged layer spends $M=D_d>1$, its simple abundance is $2^jM/\omega_d$ for an integer $j$. For odd $M$ its dyadic mantissa $W(M)=M/2^{\lfloor\log_2 M\rfloor}$ lies strictly in $(1,2)$, with
\[
 \log W(M)\ge1/M,\qquad \log(2/W(M))\ge1/(2M).
\]
Choose any real $H\ge3$ with $2^{1-k}\le1/(4H)$. For every charged layer with $M\le H$, the only possible dyadic scale in $(1,2)$ is therefore $W(M)/\omega_d$, giving log abundance at least $1/(2H)$. Their combined log abundance is below $\log 2$. The remaining charged layers each spend more than $H$, and their product divides $D$. Hence
\[
 L\le 2H\log2+\frac{\log D}{\log H}.
 \tag{2}
\]
Taking $H=\sqrt{\log D}$ for large $D$ gives $L=O(\log D/\log\log D)$ once $k\ge \tfrac12\log_2\log D+3$. For transfer supported on primes at most a fixed $P$, this is $O_P(\Omega(D)/\log(2+\Omega(D)))$. At $k\ge4$ the initial and every prime-power index charge, so $\Omega(m)+1\le L$. All the inequalities in the [near-linear divisor bound](erdos1052-semiprime-shapes.md#near-linear-divisor-counts-from-auxiliary-primes) count charged layers and hence also hold with $L$ in place of $\Omega(D)$ there. In particular $\tau(m)\ll L\min\{k,\log(2L)\}$, giving a linear bound in $\Omega(D)$ for the stated high-phase, bounded-prime support regime. For squarefree $m$ at $k\ge4$ every layer charges, giving the stronger $\tau(m)=L$.

## Distinct small terminals in the light layers

The preceding count can be sharpened by packing actual terminal anchors. At a charged layer with $M\le H$ in the same regime, log abundance is at least $1/(2M)$. The [uncapped terminal tail](erdos1052-fixed-transfer-dichotomy.md#uniform-terminal-path-tail), applied to this forest alone, bounds the log abundance from terminals above $T$ by $(4\Omega(M)+8)/(T+1)$. Thus this layer requires a terminal of size at most $2M(4\Omega(M)+8)$. More precisely any lower bound $g_M$ on its log abundance permits the cutoff $(4\Omega(M)+8)/g_M$. A terminal $p$ must have odd part of $p+1$ dividing $M$ and must be simple. An allocation of the $M$'s therefore needs distinct representatives from these finite sets of eligible terminals. One can further remove any prime whose individual abundance exceeds the layer's abundance, or whose column is already filled elsewhere.

## An absolute constraint across a range of prime-power transfers

Let $D=q^e$ with a fixed prime $q>127$ and $141/128\le W(q)\le10/9$. This includes $q=1129$. For $k\ge16$, every layer with exactly one unit of transfer would have abundance below $8/7$, so it would omit three and seven. Its uncharged terminals could then be 31, 127 and Mersenne primes of exponent at least 13, since $2^{11}-1=23\cdot89$. The [product bound along a terminal path](erdos1052-direct-fermat-pure-forest.md#exact-abundance-and-leaf-bounds) gives at most $(32/30)(128/126)=1024/945$ from the first two terminals. The remaining pure terminals contribute at most $1/1536$ to log abundance, by summing $4\cdot2^{-j}$ over odd $j\ge13$. A $q$-charged terminal has $p+1\ge2q$, so its log contribution is at most $2/q$. There is at most one such terminal, because the layer has one unit. Taking $q\ge131$ and including the phase error gives
\[
 W(q)\le \frac{1024}{945}\exp\!\left(\frac1{1536}+\frac2{131}+\frac1{32768}\right)
 <\frac{141}{128}.
\]
The strict inequality follows already from $e^z\le1/(1-z)$ for the displayed exponent $z$. This excludes every one-unit layer.

A two-unit layer would have abundance near $W(q)^2$, which is below $4/3$, so it omits simple three. If it also omitted seven, the same bound would apply with at most two charged terminals. The resulting bound is
\[
 W(q)^2\le \frac{1024}{945}\exp\!\left(\frac1{1536}+\frac4{131}+\frac1{32768}\right)
 <\left(\frac{141}{128}\right)^2,
\]
again by a rational comparison using $e^z\le1/(1-z)$. Thus every two-unit layer contains terminal seven, and there is at most one such layer. In both tests the normalising dyadic scale really is that of $W(q)$ or $W(q)^2$: the entire specified mantissa intervals are inside $(1,2)$ with margins larger than $2^{1-k}$.

For sufficiently large $k$, the initial factor $2^k+1$ has only simple roots, since each prime divisor exceeds $2k$ and $q$ is fixed. It is $2\bmod3$, so one root supplies simple three. The initial layer charges, since a pure initial abundance would tend to two, exceeding the fixed total mantissa of $D$. It needs at least three units because one-unit layers are impossible and a two-unit layer omits three. Consequently $e\ge3L-1$ whenever $L\ge2$, and even $L=1$ costs at least three. In particular at $D=1129^e$ with $e\le4$, any sufficiently high dyadic phase must have $m=1$ (and for $e\le2$ no such phase occurs). At $e=5$ or $6$, $m$ is either one or prime, since the initial and every prime-power layer charge. These conclusions impose no width cap.
