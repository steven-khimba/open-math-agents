# Finite depth exclusions at equality in the closed high-row estimate

Let $M=2^t$, $t\ge4$, and let $K$ be a nonempty set of odd prime-power rows with bases $1\bmod 2M$ and no odd output outside $K$. Write $z=|K|$, $A(K)=\prod_{x\in K}(1+x^{-1})$, and let $J$ be the incoming odd product. Balance gives $J=2^z/A(K)\equiv1\pmod{2M}$. At $z=2t+2$ the gap $\Delta=2^z-J$ is positive and $\Delta\equiv-1\pmod{2M}$. Thus

$$M\log A(K)>M\Delta/2^z\ge\tfrac12-\frac1{4M}.$$

A simple row $s<2(2M+1)^2-1$ has $(s+1)/2$ a single high prime $q$, since its odd output is internal and smaller than two high units. The congruence gives $q=1+2Mj$, $s=1+4Mj$. Primality of both implies $3\mid j$, so $q=1+6Mk$ and $s=1+12Mk$. Every other full row is at least $(2M+1)^2$. Therefore

$$ M\log A(K) \le \frac1{12}\sum_{k \text{ used by small simple rows}}\frac1k+\frac{z}{4M}.$$

The [equality-case cut](erdos1052-terminal-prime-pair-sieve.md#the-equality-case-requires-an-unseeded-prime-input) identifies the entering prime. The elementary upper bound $H_z/12+z/(4M)$ contradicts the lower bound for $4\le t\le112$, as checked by exact rational arithmetic.

For $t\ge113$, the previously established equality-case residue analysis gives a prime input $J=\Phi_6(2^n)$ with $n=t+1=2^i 3^j$ and $i\ge2$. The period $27720$ is a common multiple of the orders of 2 modulo the primes from 5 through 43. The residue $n$ therefore lies in the closure of 4 under multiplication by 2 and 3 modulo 27720. There are exactly 302 such residues. Enumerate the eligible $k$ up to $163000$ in these states using that wheel. For each odd prime $p$ in the wheel, remove the two residues killing $1+6Mk$ and $1+12Mk$. A prime form is always larger than the sieve primes used here. Both the individual reciprocals and their sum are computed with upper rounding on a scale of $10^{12}$. The first-range contribution is less than $2.908$, or less than $2.086$ in states $3\mid n$.

Let $T(Y)$ count all $k\le Y$ for which both forms are prime. For the first $h$ primes at least 5, inclusion–exclusion gives $T(Y)\le\delta_hY+3^h$, where $\delta_h=\prod_{p}(1-2/p)$. This follows from the Chinese remainder theorem and the error of at most one per residue class in an interval count. The sum of the unsigned CRT errors is at most $\sum_{d}\!2^{\omega(d)}=3^h$ over squarefree products of the $h$ primes. No prime-form collision is possible because $t\ge113$.

The short-range wheel already covers $e^{12}<163000$. For an integer endpoint $u$, partial summation bounds the additional contribution through $e^u$ by

$$\frac{T(e^u)}{e^u}+\int_{12}^u \frac{T(e^x)}{e^x}\,dx.$$

The [exact replay](erdos1052-equality-large-cutoff.py) uses a fixed wheel size on each interval $[x,x+1]$, applies the exact CRT bound at the endpoint, and bounds the integral on each unit interval by $\delta_h+3^h(0.368)^x(0.633)$, since $e^{-1}<0.368$ and $1-e^{-1}<0.633$. The remaining $k>e^u$ account for at most $z$ terms and contribute less than $z(0.368)^u$.

For $u=29$, $t\le2^{38}$, the replay bounds the entire weighted sum by $5.903$. For $u=35$, $3\mid n$, and $t\le2^{48}$, it gives $5.983$. In each range divide the exact replay bound by 12 and add $z/(4M)$, whose upper bound over $t\ge113$ occurs at $t=113$. The result is below $1/2-1/(4M)$ already at $t=113$, contradicting the lower bound. Thus the equality size is excluded through depth $2^{38}$, and through depth $2^{48}$ if $3\mid t+1$.

## Repeated bases forced by a closed high equality set

Suppose a closed high-row set has size $z=2t+2$, with $M=2^t$, $t\ge113$, and the equality input $p=4M^2-2M+1=\Phi_6(2^n)$ prime for $n=t+1=2^i3^j$, $i\ge2$. The abundance bounds in the equality argument show that if $s=1+12Mk$ runs over its small simple rows, then

$$\sum_k\frac1k>6-\frac{3(z+1)}M.$$

Write $d_p=(2M-1)/3$, an odd integer because $t$ is odd. Discarding all $k\ge d_p$ costs at most $z/d_p<3z/M$, so the retained reciprocal sum exceeds $6-(6z+3)/M>6-10^{-20}$.

Each small simple row has its entire odd output at the single prime $(s+1)/2$. While the path stays at simple rows, it halves the strictly positive quantity $s-1$, so eventually reaches a repeated row. The odd part of the row minus one stays $3\operatorname{odd}(k)$ throughout the path. Different odd parts $d$ of $k$ therefore lead to distinct repeated sites. Since the retained $k$ are below $d_p$, these sites exclude $p$, for which the odd part of $p-1$ is $3d_p$. The row at $p$ must itself repeat: if its exponent $e$ were odd, then $v_2(p-1)=t+1$ and LTE would give $v_2((p^e+1)/2-1)=t$. The odd output is a product of high primes and must be $1\bmod 2M$, a contradiction.

Whenever a prime $q\ge5$ has $\operatorname{ord}_q(2)\mid n$, one has $M\equiv 2^{-1}\pmod q$. Thus both $1+3k$ and $1+6k$ must be nonzero modulo $q$, since the relevant prime forms are larger than $q$. For the wheels $\{5\}$ and $\{5,17\}$, the eligible exponents $j$ in $k=d2^j$ are periodic, respectively with periods 4 and 8. Their entire geometric reciprocal totals can be computed exactly. The total of the largest 1471 or 3520 weights, respectively, is below $6-10^{-20}$. The [exact repeat-pressure replay](erdos1052-equality-repeat-pressure.py) sorts rational weights through odd $d<20000$ and verifies that the uniform tail cap $2/20001$ cannot enter the retained list. This gives at least 1472 sites in every case or 3521 if $8\mid n$.

For larger wheels use cutoff $U=10^7$. Above $U$, every odd class contributes at most $2/U$, by summing the geometric series starting at its first $d2^j>U$. Below $U$ include every $k$ passing the indicated wheel, and sum reciprocals with upward rounding on scale $10^{14}$. If there are $r$ retained repeat destinations then the retained reciprocal sum is at most that finite sum plus $2r/U$. These exact bounds force the following numbers of distinct destinations, to which the separate repeated site $p$ must be added.

| Condition on $n$ | Wheel | Repeat destinations |
| --- | --- | ---: |
| $12\mid n$ | $5,7,13$ | 1,944,503 |
| $24\mid n$ | $5,7,13,17,241$ | 5,575,336 |
| $36\mid n$ | $5,7,13,19,37,73,109$ | 7,430,965 |

These are uniform necessary conditions on surviving equality sets. The general minimum-size case remains open.

## A bounded number of repeated bases gives a finite depth bound

Let \(S\) be the sum of \(1/k\) over all small simple
rows \(1+12Mk\) in the equality component.
The preceding abundance argument gives
\(6-S<3(z+1)/M\). There is also a strict upper
bound \(S<6-1/M\). For \(w=12Mk\) one has
\(\log(1+1/(w+1))\ge 1/w-2/w^2\), so
\(M\log A(K)\ge S/12-1/(36M)\), using
\(\sum_{k\ge1}k^{-2}<2\).
The exact input gives
\(\log A(K)=-\log(1-\delta)\) with
\(\delta=(2M-1)/(4M^2)\).
The series bound \(-\log(1-\delta)\le
\delta+\delta^2/(2(1-\delta))\) then yields
\(M\log A(K)<1/2-1/(9M)\) for \(M\ge16\).

The small simple rows lie in disjoint halving
chains ending at repeats, since a unary predecessor
of \(q\) can only be \(2q-1\). With at most \(R\)
repeated bases there are at most \(R\) chains.
Within a chain the indices \(k\) are consecutive
doublings of the least \(k=b\). Write \(d\) for
the odd part of \(b\). Choose an odd prime
\(\ell\mid1+6d\). Every row on the chain has the
form \(1+3d\,2^\alpha>\ell\), so no exponent is
1 modulo \(\operatorname{ord}_{\ell}(2)\).
This bounds chain length by \(6d\le6b\).
Its reciprocal mass is at most \(2/b\),
and its rational denominator divides its largest
index, at most \(b\,2^{6b}\).

For a quantitative bound set \(L_0=1\), and for
\(i=1,\ldots,R\) define
\[
b_i=4R L_{i-1},\qquad L_i=L_{i-1}b_i\,2^{6b_i}.
\]
Suppose \(0<6-S<1/(2L_R)\). Greedily accumulate
chains. If the denominator of the current
partial sum is at most \(L_{i-1}\), its deficit
from 6 is at least \(1/L_{i-1}\), since even the
whole sum is below 6. The unused chains therefore
contribute more than \(1/(2L_{i-1})\).
Some unused chain then has least index \(b<b_i\)
and adding it leaves a denominator at most \(L_i\).
This continues until all chains have been used,
contrary to the final rational deficit being at
least \(1/L_R\). Thus
\[
\frac{3(2t+3)}{2^t}>\frac{1}{2L_R}.
\]
This gives a finite depth bound for every fixed
number of repeats. For example, putting \(X_i=64R L_i\)
gives \(X_i\le2^{X_{i-1}}\), and \(t\le X_R\)
for \(t\ge16\). The bound is effective but grows
as an iterated exponential in \(R\).

The number of *distinct odd parts* \(d\) among
the small simple rows must also grow in any
unbounded equality family. Fix a finite nonempty
set \(F\) of odd parts and write \(D_F=\operatorname{lcm}F\).
Take \(L\) with \(2^L\ge 2\sum_{d\in F}D_F/d\).
For each \(d\in F\) and \(0\le i<L\) choose a prime
\(\ell_{d,i}\mid1+3d\,2^{i+1}\) and put
\(T=\operatorname{lcm}_{d,i}\operatorname{ord}_{\ell_{d,i}}(2)\).
Choose \(1\le j\le T\) with \(t+2+j\equiv1\bmod T\).
Then none of the indices \(k=d2^{j+i}\), \(d\in F\),
\(0\le i<L\), can occur, since the corresponding
simple row is divisible by \(\ell_{d,i}\) and
strictly larger than it. The partial reciprocal
sum before this gap has denominator dividing
\(D_F2^{j-1}\) and is less than 6. Its tail
after the gap is at most \(1/(D_F2^j)\) by the
choice of \(L\). Thus all the mass from \(F\)
is at most \(6-1/(D_F2^T)\), uniformly in \(t\).

If there are at most \(r\) distinct odd parts,
start with \(F=\varnothing\) and a deficit bound
of 1. Whenever the total deficit is less than
half the bound for \(F\), some unused odd part
\(d\) must contribute at least that half divided
by \(r\). Since its total contribution is at
most \(2/d\), there are only finitely many
possibilities for the next \(d\), bounded in
terms of \(F,r\). Inducting to depth \(r\) gives
a finite tree of possibilities and a uniform
positive bound on the deficit. This contradicts
\(6-S=O(t/2^t)\) as \(t\to\infty\), without
any cap on repeated exponents or on the number
of chains per odd part.
