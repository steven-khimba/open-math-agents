# Odd-cofactor exclusions at surviving even-core heights

Write \(e=2^s m\) with \(m\) positive odd. Each prime
\(\ell\) in the table is excluded as a divisor of \(m\)
at the indicated \(q,s\). The exclusions hold for every
binary exponent \(a\) in the official fixed-core witness.

| Repeated prime \(q\) | Height \(s\) | Excluded prime divisors of \(m\) |
| ---: | ---: | --- |
| 11 | 1 | 223, 227 |
| 17 | 9 | 3, 5, 7, 11, 13, 17, 19, 29, 31, 37, 43, 53, 59 |
| 17 | 10 | 3, 5, 7, 13, 17, 23, 29, 37, 41, 43, 53, 59 |
| 19 | 19 | 3, 5, 7, 13, 43, 47 |
| 23 | 11 | 3, 5, 7, 13, 17, 23, 41, 47, 53 |
| 41 | 20 | 3, 17, 19, 41, 43, 47, 53, 59, 73, 83, 89 |
| 53 | 18 | 5, 7, 11, 13, 17, 19, 23, 47 |
| 257 | 10 | 3, 13, 17, 19, 23, 29 |

There are two certificate types. In 39 rows an odd
\(d\equiv2\bmod3\) divides \(q^{2^s\ell}+1\).
For \(q\ne3\) the odd part of this seed is 1 modulo 3,
so the divisor and its complement either share an
ordinary prime or force two distinct primes that both
supply 3. In 28 rows a seed divisor forces a repeated
ordinary demand along one or two descending paths.
The second verifier checks every prime along those
paths by trial division or Pratt certificates.

Both computations use repeated modular squaring,
and both prove the divisibility in Lean. For instance, at
\((q,s,\ell)=(41,20,83)\), the prime \(53263466497\) divides
the seed and its shift is divisible by \(11^2\). Since
\(q^{2^s\ell}+1\mid q^{2^s\ell k}+1\) for odd \(k\),
each certificate applies to the whole indicated class.
The two Lean theorems use only propext, Classical.choice
and Quot.sound. Four additional candidates were located
with FactorDB and verified by the same kernel checks.
[Odd divisors](EvenCoreHeights.lean) · [Supplier paths](CoreHeightCollisions.lean) · [FactorDB](https://factordb.com/)

The two \(q=11\) entries here require neither a restriction
on the binary height nor primality of the displayed divisor.
They supplement the separate [low cofactor replay](verify_q11_odd_cofactors.py),
which also handles exclusions conditional on the binary 5–3 chain.

The new progression search tested \(p=1+k\,2^{s+1}\ell\)
for \(q^{2^s\ell}\equiv-1\bmod p\). For collision rows, the
odd factors of the resulting shifts supplied the paths.
The progression is a discovery method. The Lean checks prove each
listed exclusion directly, with divisibility, primality when a
path requires it, and odd-multiple inheritance.

For \(q=17\), if \(s=9\) and \(m>1\), then \(m\ge23\)
and \(e\ge11776\). If \(s=10\) and \(m>1\), then
\(m\ge11\) and \(e\ge11264\). In the published residual
\(17\)-core branches, the previous height restrictions
require \(s\ge9\) and exclude \(s=11,12,13\).
Consequently the only surviving \(17\)-core exponents
strictly below \(11264\) are the candidates \(512\)
and \(1024\). [Earlier height restrictions](even-core-heights.md)
