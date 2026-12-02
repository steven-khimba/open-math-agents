# Complete single-row refinement graph from the five known examples

Start from any of $6,60,90,87360,146361946186458562560000$. Keep every row except one chosen prime power $T=p^e$. Replace $T$ by two or three prime powers at distinct bases, disjoint from the retained rows, with the same product of abundances. Write $A(x)=(x+1)/x$. Every valid refinement preserves unitary perfection by the product identity. The [exact replay](erdos1052-substitution-chains.py) finds just these edges.

| Start | Replacement | Result |
| ---: | --- | ---: |
| 6 | $2\mapsto4,5$ | 60 |
| 6 | $3\mapsto9,5$ | 90 |
| 60 | $4\mapsto64,7,13$ | 87360 |

Thus the only chains of positive length have one or two steps. None starts from 90, 87360 or the largest example. The local identities $A(7)=A(49)A(9)A(125)=A(49)A(13)A(25)$ illustrate the distinct-base test. In both starting numbers containing the row 7, base 5 is already occupied. This classification leaves simultaneous substitutions at several old rows and refinements into four or more new rows open.

## Finite exponent range

Each new row exceeds $T$ because every other abundance factor exceeds one. Since the reduced denominator $p^e$ divides the product of the new rows, one of them must be $p^f$, with $f>e$. All other new rows must be odd. Indeed, the known numbers are even and already have a row at 2. Dividing by $A(p^f)$ shows that the remaining one or two rows have product of abundances $1+1/L$ where

$$L=\frac{p^f+1}{p^{f-e}-1}=T+\epsilon,\qquad \epsilon=\frac{T+1}{p^{f-e}-1}.$$

We show that $f\le4e+4$, covering both odd and binary $p$. Suppose $f\ge4e+5$. Then $p^{f-e}\ge32T^3$ and $0<\epsilon<1/50$ for $T\ge2$. A single remaining row would be the noninteger $L$. For two remaining rows $y<z$, the exact equation gives $yz=L(y+z+1)$ and $z=L(y+1)/(y-L)$. In particular $y>L$ and $y<L+\sqrt{L^2+L}$. The function $yL(y+1)/(y-L)$ decreases on that interval, since its derivative has the sign of $y^2-2Ly-L$. As $y\ge T+1$, this yields

$$yz\le\frac{(T+1)L(T+2)}{1-\epsilon}<4T^3.$$

For the reverse inequality put $G=\gcd(p^{f-e}-1,p^f+1)$, $g=\gcd(f-e,f)=\gcd(f,e)$. The number $p$ is invertible modulo $G$. Bézout's identity applied to the two exponents gives $p^g\equiv\pm1\pmod G$, so $G\le p^g+1\le T+1$. The reduced numerator of $L=yz/(y+z+1)$ divides $yz$. Consequently $yz\ge (p^f+1)/G>32T^4/(T+1)>4T^3$, a contradiction. This common bound is sufficient to exhaust every exponent in each search.

## Exact enumeration

Write $L=n/d$ in lowest terms. With one additional row take $n$ only if $d=1$. With two additional rows the exact equation takes the form

$$(dy-n)(dz-n)=n(n+d).$$

Both factors are positive integers. Enumerate the divisor pairs of $n(n+d)$ and retain the ones giving integral odd prime powers $y<z$ at distinct available bases. The replay verifies every positive primality decision for a row base and every prime in the divisor factorisations using PARI/GP `isprime`. It checks each resulting identity with rational arithmetic and follows every valid edge to exhaustion. Each replacement strictly increases the integer, ruling out cycles.

Run `python3 research/erdos1052/erdos1052-substitution-chains.py` with SymPy and `gp` installed. Across all row contexts in the five starting numbers, the replay found nine two-row and thirteen three-row candidates before checking the other occupied bases. It certified 235 distinct primes. Only the three edges above survived.

## Four-row replacements at 6

A separate exhaustive pass at $6$ allows exactly four new rows. Its unique valid substitution replaces 2 by $5,7,13,64$, giving a direct edge $6\to87360$. There is no four-row replacement of 3 that keeps 2 as a separate base.

For this small input sort the rows by value. If $k\ge2$ rows remain, their target abundance is $R>1$ and their least value is $y$. Then $R>A(y)$ gives $y>1/(R-1)$. Also $1/R\ge(1-1/(y+1))^k\ge1-k/(y+1)$, giving $y+1\le kR/(R-1)$. The replay uses these finite limits on each of the first two rows, rejects conflicts with occupied bases, and divides out the chosen abundance. For the last two rows it enumerates the same exact divisor pairs as above. The four-row pass is restricted to the starting number 6.
