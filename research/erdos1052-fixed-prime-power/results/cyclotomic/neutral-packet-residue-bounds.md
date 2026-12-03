# Residue exclusions for negative packets with \(4\mid A\)

Write \(A=2^t d/\operatorname{rad}(d)\) and \(Y=2^A\) for a cyclotomic packet \(F_d\), where \(d\) has an odd number of prime divisors. Suppose the packet has zero charge and \(4\mid A\). The strict linear deficit estimate extends from [prime-power packets](neutral-prime-power-branching.md) to this setting. For \(u=1/Y\le1/16\), the alternating cyclotomic product in [seed-packet-bounds.txt](seed-packet-bounds.txt) gives

\[
 \rho\ge(1+u)\left(1-\frac{u^3}{1-u^2}\right),
 \qquad \log\rho\ge u-u^2/2-(6/5)u^3.
\]

The second estimate uses \(\log(1-z)\ge-z/(1-z)\) with \(z=u^3/(1-u^2)\). The reciprocal estimate for linear and branching vertices is unchanged, so their binary linear mass \(S=\sum 2^{-D}\) satisfies

\[
 0<1-S < \left(\frac32+\frac{512}{1395}+\frac65\cdot\frac1{16}\right)u < 2u.
\]

Thus any neutral odd-support packet has \(1-2/Y<S<1\). Its first Mersenne leaf offset is 1, since all other possible starts together contribute at most \(\sum_{k\ge3,\ k\text{ odd}}2^{1-k}=1/3\). For \(A\ge8\) the first path must also occupy position 2. Without that position its mass is at most \(5/8\), and the other roots add at most \(1/3\), below the required lower bound. If \(A\equiv1\pmod5\), that second prime \(4Y-3\) is divisible by 11, since \(A\equiv6\pmod{10}\). In addition, \(A+1\) must be prime. These facts exclude \(A\equiv1\pmod5\) and the large classes with \(A+1\) divisible by 3 or 5. The case \(A=4\) is excluded by the small-\(A\) path calculation in the packet bounds.

## Finite search and tail bound

The [residue checker](neutral-packet-residue-check.py) fixes a period \(M\) of \(Y=2^A\) modulo a selected odd modulus. It enumerates the first \(N\) linear positions. At an odd position a new Mersenne start \(2^kY-1\) can occur at most once. Every existing linear path can either skip the position or occur there after an odd gap \(b\) from its last vertex, with next residue given by \(2^bp-1\). Reject any candidate divisible by a selected fixed divisor strictly below that vertex. No further primality or merging restrictions are imposed.

Scale all binary mass by \(2^N\). For each existing path, find its first residue-compatible continuation at or before \(N\). If this is position \(k\), the mass from that continuation and its whole future is at most \(2^{1-k}\). If the new prime is \(3\pmod5\), all subsequent pure steps have gap \(3\pmod4\), because a gap \(1\pmod4\) would give a multiple of 5. The prime stays in residue class 3, giving a sharper total cap \((8/7)2^{-k}\). If no continuation is found up to \(N\), the remaining mass is at most \(2^{-N}\). For each future residue-compatible Mersenne start up to \(N\), add the path cap \(2^{1-k}\). All new starts after \(N\) are jointly bounded by \(2\cdot2^{-N}\) by summing over odd positions. The integer replay rounds the type-3 cap upward. A prefix is eliminated only if its current mass is at least 1 or its current mass plus these caps is below the required interval.

The checks use divisors of \(2^M-1\), so \(A\pmod M\) determines every residue used in the search.

| Period \(M\) | Classes eliminated | Cutoff \(N\) |
| ---: | --- | ---: |
| 120 | All possible nonzero classes of multiples of 4 | 14 |
| 240 | 120 | 48 |
| 480 | 240 | 80 |
| 960 | 480 | 150 |
| 840 | \(120r\), \(1\le r\le6\) | 20 |
| 1320 | \(120r\), \(1\le r\le10\) | 80 |
| 1560 | \(120r\), \(1\le r\le12\) | 80 |
| 2040 | \(120r\), \(1\le r\le16\) | 200 |
| 2760 | \(120r\), \(1\le r\le22\) | 200 |
| 3480 | \(120r\), \(1\le r\le28\) | 240 |
| 4920 | \(120r\), \(1\le r\le40\) | 240 |
| 6360 | \(120r\), \(1\le r\le52\) | 240 |

For period 120 the small moduli used have individual divisors below \(2^{33}\). The possible smaller cases \(A=12,28\) are replayed separately using only divisors below \(2^A\) and the exact deficit threshold. These exclusions force \(120\mid A\). For the three doubling cases, set the modulus to \(2^M-1\) itself. The representative is \(M/2\), and both factors \(2^{M/2}\pm1\) of the modulus are smaller than every ordinary prime \(p\ge2Y-1\) when \(A\ge M/2\). Therefore a shared divisor with the modulus proves compositeness. The period-840 check uses explicit divisors below \(2^{120}\), giving \(7\mid A\). The resulting \(6720\mid A\) ensures \(A\) exceeds periods 1320, 1560, 2040, 2760, 3480, 4920, and 6360. For those periods the entire modulus \(2^M-1\) is smaller than every candidate prime, so the exact greatest-common-divisor rejection is valid again.

## Additional odd factors from a combined modulus

The preceding checks give \(B=23677715181120\mid A\). Given an additional odd prime \(r\), use the first 80 odd primes \(p\) with \(2^B\equiv1\pmod p\), along with every prime \(p\) below a stated cutoff for which \(2^{Br}\equiv1\pmod p\) but \(2^B\not\equiv1\pmod p\). The modulus is the product of these distinct primes. All are below \(2^B\), which is below every ordinary vertex when \(B\mid A\). Each is a divisor of \(2^{Br}-1\), so the residue class \(A\equiv Bk\pmod{Br}\) determines all modular continuation tests. The code constructs the prime list by an ordinary sieve of Eratosthenes and verifies the period of the selected product by exact modular exponentiation.

| Additional primes \(r\) forced to divide \(A\) | Prime cutoff | Position cutoff |
| --- | ---: | ---: |
| 19, 37, 43, 89 | 100,000 | 260 |
| 31, 47, 59, 67, 71, 73, 79, 97 | 1,000,000 | 520 |

For each listed \(r\), all \(r-1\) nonzero classes \(Bk\) have zero survivors.

The first combined stage yields the larger divisor \(B'=14572027423712539915484745944028480\). Applying the same selection rule with \(B'\) gives a second stage.

| Additional prime \(r\) | Classes \(k\) in \(A\equiv B'k\pmod{B'r}\) | Prime cutoff | Position cutoff |
| ---: | --- | ---: | ---: |
| 61 | \(k\ne38\) | 200,000 | 520 |
| 61 | \(k=38\) | 1,000,000 | 1,000 |
| 83 | \(k\notin\{24,36,56,61,67,80\}\) | 200,000 | 520 |
| 83 | \(k\in\{24,36,56,61,67\}\) | 1,000,000 | 1,000 |
| 83 | \(k=80\) | 2,000,000 | 1,800 |
| 113, 127 | Every nonzero class | 200,000 | 520 |

All rows concern \(1\le k<r\), and all those classes have zero survivors.

The second combined stage yields the divisor \(B''=1058790587218628317236216605323457003538240\). A third stage uses this \(B''\), prime cutoff 1,000,000 and position cutoff 1,000. For each of \(r=101,103,107,109\), every nonzero class \(A\equiv B''k\pmod{B''r}\) has zero survivors.

## Excluding \(v_2(A)=6\)

At this point every odd prime through 127 divides \(A\). For a Mersenne root offset \(d\) with \(3\le d\le129\), some prime divisor of \(d\) is at most 127. That prime also divides \(A+d\), which rules out the root. Hence the mass of all paths except the first is at most \(\sum_{d\ge131,\,d\text{ odd}}2^{1-d}=2^{-128}/3\).

If \(v_2(A)=6\), then \(Y\equiv-1\pmod{2^{64}+1}\). If the first path took every position through 127, its prime at position 127 would be \(1+2^{127}(Y-1)\), a multiple of \(2^{64}+1\). Thus a first hole occurs at some \(k\le127\), and the odd-gap rule also prevents a mark at \(k+1\). The first path's mass is at most \(1-3\cdot2^{-128}\). Including the other roots gives \(S\le1-(8/3)2^{-128}<1-2/Y\), a contradiction. Therefore \(v_2(A)\ge7\).

## Consequences

Any neutral odd-support packet with \(4\mid A\) requires

\[
 256926524117314316102044236737666888745336655854720=128P\mid A,
\]

where \(P\) is the product of all 30 odd primes at most 127. For \(A=2^t d/\operatorname{rad}(d)\), this forces \(t\ge7\) and \(P^2\mid d\). In particular all prime-power packets charge at \(t\ge2\), giving \(\Omega(m)\le e\) there.

A neutral odd-support packet in this range forces \(m\) to have at least \(3^{30}=205,891,132,094,649\) divisors. Among the divisors of \(P^2\), the only one with all 30 required squares has even support. Thus all its odd-support packets charge. At most one even-support packet can be neutral, giving at least 205,891,132,094,648 charges overall. If \(X\ge q^e\), the even-support packets charge as well, bringing the lower bound to 205,891,132,094,649. Consequently \(\tau(m)\le e+1\) whenever \(e<205{,}891{,}132{,}094{,}648\) and \(t\ge2\), improving to \(\tau(m)\le e\) if \(X\ge q^e\). The remaining highly divisible classes are not excluded by the finite sieve.
