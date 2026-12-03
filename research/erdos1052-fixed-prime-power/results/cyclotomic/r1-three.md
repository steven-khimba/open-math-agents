# No multiple of 3 in the binary odd part for four residual cores

For \(q\in\{11,19,23,41\}\), an admissible balance from Hargrave's residual even-core family with \(a=2m\), \(m\) odd, must have \(3\nmid m\). This holds for every surviving core exponent \(e\), independently of the size of its odd cofactor. The statement restricts the residual family but leaves \(3\nmid m\) open. [Hargrave, Theorem H and its exponent-side restrictions](https://doi.org/10.5281/zenodo.24709184)

Suppose \(3\mid m\). Then \(4^3+1=5\cdot13\) divides \(4^m+1\). Its ordinary closure contains 5 and 13 as seed primes and 3 and 7 as their respective children. The gain of this forced cluster is \(128/65\). None of these four primes can appear as an ordinary divisor in any other shift. The ordinary gain after removing this cluster is therefore

\[
 \rho_{\mathrm{rem}}=\frac{65}{64(1+2^{-a})(1+q^{-e})}<\frac{65}{64}.
\]

Every remaining ordinary prime is at least 67 since \(1+1/61>65/64\). When \(a,e\ge64\), the displayed value is greater than \(65/64-2^{-60}\). Hargrave's certified binary restrictions give this bound on \(a\) throughout the residual family. His verified exponent restrictions give \(e\ge64\) for \(q=19,23,41\), and for \(q=11\) away from \(v_2(e)=1\). At \(q=11\) and \(v_2(e)=1\), the odd-multiple inheritance of \(11^2+1=2\cdot61\) forces 61 in the core. Since 61 is outside the forced cluster and is too small, this last class also fails.

## Exact finite prefix search

Set \(N=10^6\). The [replay](r1-three-check.py) enumerates ordinary candidate primes up to \(N\) with exact least prime factors. A candidate is retained only if every odd factor of its shift, excluding the distinguished prime \(q\), is a distinct earlier candidate. The reserved primes \(3,5,7,13\) are unavailable. A prefix is generated in increasing order and each ordinary candidate can supply only earlier vertices without a known supplier. This enumerates every possible prefix. No total charge bound is imposed.

The following tail caps make the finite cutoff sufficient. An upward chain starting at \(p\) has maximum gain \((p+1)/(p-1)\), by telescoping the slowest admissible growth. For a known vertex whose parent has yet to occur, bound its continuation using the least eligible parent still at or above the current cutoff. If no such parent is in the enumerated range, start its tail at \(N+1\). For a candidate with no ordinary child, start another chain at that candidate. Counting overlapping upward chains can only increase the cap.

The only unknown starts above \(N\) have the forms \(2^k-1\) and \(2^b q^j-1\) with \(j\ge1\). If \(h\) is the smallest odd exponent with \(2^h-1>N\), the Mersenne chain reciprocal mass is at most \(8/(3(2^h-2))\). Let \(J\) be the largest positive index with \(2q^J\le N+1\), or zero if none. For every \(1\le j\le J\), summing reciprocal path bounds over powers of 2 past the cutoff gives at most \(4/(N-1)\). For larger \(j\), summing the full two-variable geometric tail gives less than \(5/(N-1)\). Hence all unknown starts contribute product at most \(1/(1-s)\), where

\[
 s=\frac{8}{3(2^h-2)}+\frac{4J+5}{N-1}.
\]

At each search step, the current exact gain times the tail caps must reach the required lower bound. If it does not, all extensions whose next prime is at least the current cutoff are impossible. The other end of the interval excludes a prefix whose gain has reached \(65/64\), since adding primes only increases it.

| Core base \(q\) | Candidate primes up to \(10^6\) | Visited prefixes | Surviving cuts |
| ---: | ---: | ---: | ---: |
| 11 | 22 | 3 | 0 |
| 19 | 35 | 13 | 0 |
| 23 | 23 | 4 | 0 |
| 41 | 25 | 5 | 0 |

The exact replay runs with the Python standard library. The same cutoff did not close the \(q=17\) or \(q=53\) cases.
