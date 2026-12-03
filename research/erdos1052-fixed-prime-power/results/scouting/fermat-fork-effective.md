# An explicit exponent threshold for the high fork

Fix an integer \(Y>3\). Suppose every possible denominator
\(M=3^J D\), \(1\le J\le e\), built from ordinary side primes at most
\(Y\) in the core under consideration, has the following property.
There is some prime \(\ell\mid M\) such that
\[
  v_\ell(2^{\operatorname{ord}_M(2)}-1)=v_\ell(M).
\]
Since a numerator in the descending walk is always prime to 3, its
reduced denominator is also a member of this class.

Put \(B=3^eY^Y\), \(b=\lceil\log_2(YB)\rceil+2\), and
\[
  T=(Y+e+1)(YB+b)+b+2 .
\]
For \(t\ge T\), each charged Fermat root has a descendant with at
least two ordinary children greater than \(Y\).

In fact start with the congruence for the sole high child
\(p\equiv 1/(3^J D_0)\bmod 2^{t+1}\) and the size bound
\(p\ge2^{t+1}/(3^J D_0)\). Here \(D_0\) is the product of low
ordinary children of the charged root. With no high child, the
root equation \(r+1=2\cdot3^J D_0\le 2B\) contradicts
\(r\ge2^{t+2}+1\).

At each step retain the unreduced positive odd numerator \(n<M\).
The current prime satisfies \(p\equiv n/M\bmod 2^{t+1-s}\) and
\(p\ge2^{t+1-s}/M\), where \(s\) is the spent number of dyadic bits.
If there is just one high child, then \(k=v_2(n+M)\) is the
shift valuation, and the next values are
\[
 n'=(n+M)/2^k,\qquad M'=M\cdot3^j E,\qquad s'=s+k,
\]
where \(j\) is the present vertex's charge and \(E\) the product of
its low ordinary children. In particular \(M'\le B\), \(k<b\), and
each increase of \(M\) uses a unit of charge or a previously unused
low side prime. Thus there are at most \(Y+e\) such increases.

When \(M\) stays fixed, reduce \(n/M\) first. The oddpart iteration
returns to its initial numerator after exactly
\(A=\operatorname{ord}_{M}(2)\) dyadic bits, here using the reduced
\(M\). Across a full cycle it transforms an actual prime \(p\)
downwards to \((p+C)/2^A\), where \(C=(2^A-1)n/M\) is an integer.
For the prime \(\ell\) in the hypothesis, this is a nonzero
translation modulo \(\ell\). By the time \(\ell\) cycles finish,
a high prime is divisible by \(\ell\le Y\), which is impossible.
Consequently a stationary segment spends at most \(\ell A\le YB\)
bits. This holds for every incomplete segment as well.

The total spent bits before any permissible next step stay below
\((Y+e+1)(YB+b)\). With the given \(T\), the congruence therefore
determines each shift and the lower bound keeps each next vertex
greater than \(Y\). If at any point all children are low, the
shift identity instead gives \(2^{t+1-s-k}\le M3^j E\le B\),
again impossible. A finite tree must therefore encounter a fork.

For \(Y=6\cdot10^{15}\), the hypothesis holds for the
\(3^{11},3^{13},3^{19}\) cores. The order-dependency argument forces
a Wieferich side prime, and the only two in the census range
are 1093 and 3511. The first cannot anchor the chain starting at
3 because its order 364 has odd prime divisors 7 and 13, both
unavailable in these three cores. The second requires 439, whose
shift supplies 5 in conflict with either the core or the mandatory
supplier 19. In the \(3^{11}\) case the latter supplier is available
as a necessary condition by \(t\ge94\), already below \(T\).
The threshold is deliberately crude. [Dorais and Klyve's census](https://cs.uwaterloo.ca/journals/JIS/VOL14/Klyve/klyve3.html)
