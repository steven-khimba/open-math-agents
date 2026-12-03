# Reducing the eleventh leaf to two candidates

The [charge-band proof](README.md) treats the last zero-charged-leaf
case with first ten ordinary leaves
\(11,19,23,31,47,127,383,8191,131071,524287\). It gives two incomparable
charged nonleaves with both labels below \(2^{54}\). In this scope the
inherited normalized gain is within \(2^{-117}\) of 2. Every further
leaf is a Mersenne prime.

Suppose neither M31 nor M61 occurs, where M\(k\) denotes \(2^k-1\).
All leaves after the first ten have exponent at least 89. A composite
exponent gives a composite Mersenne number. For the other exponents
strictly between 19 and 89, the following proper divisors certify
compositeness.

| Exponent | Proper divisor | Exponent | Proper divisor |
| ---: | ---: | ---: | ---: |
| 23 | 47 | 29 | 233 |
| 37 | 223 | 41 | 13367 |
| 43 | 431 | 47 | 2351 |
| 53 | 6361 | 59 | 179951 |
| 67 | 193707721 | 71 | 228479 |
| 73 | 439 | 79 | 2687 |
| 83 | 167 | | |

Delete the upward paths of these later leaves. Their union has no
charged nonleaf, prescribed leaf or vertex at most \(2^{64}\), because
labels increase along every path. The deletion is upward closed, so
the retained forest is downward closed. It has exactly ten leaves,
keeps both incomparable charges, and preserves the early nonpure
vertex condition.

On an upward path from \(p\) the logarithmic gain is at most
\(2/(p-1)\), by summing the reciprocal bounds from the growth rule
\(p_{j+1}\ge2p_j-1\). Summing over all odd exponents at least 89, even
allowing overlaps, gives logarithmic loss at most
\[
 \sum_{k=89,91,\ldots}\frac{2}{2^k-2}
 \le \frac{8/3}{2^{89}-2}.
\]
Since the gain is below 2, the absolute gain loss is less than
\(16/(3(2^{89}-2))\). Thus the retained forest lies in the exact-ten
interval \((2-2^{-86},2)\).

An exclusion of that interval over all four depth-15 shards would force
M31 or M61 as the eleventh leaf. [Shard one](exact-ten-shard1/README.md)
has closed. The two eleventh-leaf cases require separate exclusions.
