# Exchanging two prime-power rows for two others

Write $A(u)=(u+1)/u$. A primitive two-row exchange preserves $A(u)A(v)$ and replaces both row values. Each resulting base must be distinct from every retained base and its new partner's base. The underlying integer stays unitary perfect whenever the starting integer is unitary perfect.

The [exact replay](erdos1052-two-row-exchanges.py) finds just $60\leftrightarrow90$ among all such exchanges reachable from the five known examples. It checks all 83 unordered pairs of old rows, including ones whose bases can disappear through cancellation. This exchange replaces $4,3$ by $2,9$ and is the unique same-two-base exchange, even without any size bound, in which at least one of the two lower row values is prime.

## Exchanges keeping both bases

For distinct primes $p,q$, monotonicity of $A$ requires one exponent to increase and the other to decrease. Orient and label the exchange so that the smaller of the two lower row values is $U=p^e<V=q^g$. The abundance identity becomes

$$A(p^e)A(q^{g+t})=A(p^{e+d})A(q^g),\qquad d,t>0.$$

Put $P=p^d$ and $Q=q^t$. Both sides imply the same rational number

$$L=\frac{PU+1}{P-1}=\frac{QV+1}{Q-1}=U+\frac{U+1}{P-1}=V+\frac{V+1}{Q-1}.$$

Cross-multiplication modulo $Q$ gives $Q\mid P(U+1)$, hence $Q\mid U+1$. Similarly $P\mid V+1$. The equality $P(U+1)/(P-1)=Q(V+1)/(Q-1)$ and $V>U$ require $Q>P$. Since $V$ is integral and $U<V<L$, one also has $P<U+2$, hence $P\le U$ as both are powers of the same prime.

If $U=p$, then $P=p$ and $L=p+1+2/(p-1)$. For odd $p$, the sole possible integer $V$ strictly between $p$ and $L$ is $p+1$. This forces $q=2$ and $Q=1+(V+1)/(L-V)=p(p+1)/2$, which cannot be a power of two. For $p=2$, $L=5$, and the only available odd prime power between 2 and 5 is 3. It gives $Q=3$ and the exchange $2,9\leftrightarrow4,3$.

If $V=q$, then $Q\mid U+1$ and $q>U$ give $q=U+1$ and $t=1$. Thus $U=2^e$ and $P=2^d$. Substituting $L=V+(V+1)/(V-1)=U+2+2/U$ gives $2^d-1=U/2$. This forces $e=d=1$ and gives the same exchange.

There is a further restriction on the exponents. If $j=\gcd(e,g)\ge2$, then $jd<e$. Indeed, $U=s^j$ with $s=p^{e/j}$, and $V$ is another integral $j$-th power, so $V-U\ge (s+1)^j-s^j\ge2s^{j-1}+1$. If $d\ge e/j$, then $P\ge s$ and $L-U\le(s^j+1)/(s-1)\le2s^{j-1}+1$, contradicting $V<L$. In particular no exchange is possible when $e\ge2$ divides $g$, including the equal-exponent case.

## Exact searches

For the five starting numbers, set $R=A(u)A(v)$ for each old pair. Write $R-1=d/n$ in lowest terms. Then the new row values $y<z$ obey $(dy-n)(dz-n)=n(n+d)$. Enumerate the positive divisor pairs, check prime powers and occupied bases, and follow all valid exchanges. The reduced fraction accounts for all cross-cancellation. In particular old bases disappear from the reduced denominator when their entire valuation is covered by the other old successor. No base-retention assumption enters this enumeration.

In the separate same-base search, enumerate every smaller lower prime power $U\le10^{10}$ with $e\ge2$. For each of the 10,084 such values, take all $P=p^d\le U$ and all prime-power divisors $Q=q^t$ of $U+1$ with $Q>P$. The exact identity determines $V+1=P(U+1)(Q-1)/(Q(P-1))$. Retain only integral powers $V$ of $q$ above $U$. No additional exchanges survive. With the prime-row theorem, this rules out every same-base exchange other than $2,9\leftrightarrow4,3$ having smaller lower row at most $10^{10}$. Exchanges with two larger repeated lower rows and different exponents remain open in general.

Run `python3 research/erdos1052/erdos1052-two-row-exchanges.py` with SymPy and PARI/GP installed. The replay verifies the listed search counts and uses PARI/GP to certify the 8,749 distinct primes in its row and divisor certificates.
