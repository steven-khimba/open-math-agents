# Explicit central exponent bounds for the remaining Fermat pairs

After freezing the known small rows, all remaining rows are repeated odd prime powers of dyadic cost one. The [exact replay](erdos1052-fermat-exponent-horizons.py) bounds the central exponents by enumerating only the first four or five rows, then bounding all larger rows in order.

| Simple pair | Central base | Remaining rows | Checked prefixes | Central exponent at most |
| --- | ---: | ---: | ---: | ---: |
| (5, 17) | 641 | 17 | 40,636 | 15,165 |
| (5, 17), after singleton | 205441 | 16 | 37,252 | 3,609 |
| (13, 29) | 641 | 14 | 310,710 | 4,151 |
| (13, 29), after singleton | 205441 | 13 | 164,418 | 986 |

## Ordered bounds from the abundance equation

Write the target as \(N/D\) in lowest terms, with \(v_2(N)=k\) and odd \(D\), where \(k\) is the number of remaining rows. Sort the row values \(w_1<\cdots<w_k\), and put \(P_i=\prod_{j\le i}w_j\), \(S_i=\prod_{j\le i}(w_j+1)\). For \(i<k\) the required remaining abundance is \(R_i=NP_i/(DS_i)>1\). Every row has \(w_j\equiv1\pmod4\), so \(v_2(S_i)=i\) and the positive integer \(NP_i-DS_i\) is at least \(2^i\).

Let \(m=k-i\). By ordering, \(R_i\le(1+1/w_{i+1})^m\). Taking reciprocals and using Bernoulli's inequality yields
\[
 1-\frac{m}{w_{i+1}+1}\le\left(1-\frac{1}{w_{i+1}+1}\right)^m\le\frac1{R_i}.
\]
Therefore
\[
 w_{i+1}+1\le\frac{mR_i}{R_i-1}
  =\frac{mNP_i}{NP_i-DS_i}\le\frac{mNP_i}{2^i}.
\]
The replay enumerates the initial rows in increasing order with the exact middle fraction. It checks distinct prime bases, the known exponent floors, and the remaining capacities of the frozen primes. When it reaches the indicated prefix depth, it takes all possible prefix products multiplied by the exact bound on the next row. Their maximum is a bound on the next prefix product. It then uses the last inequality recursively from that product. Each row bound is rounded down to \(1\bmod4\). Finally it compares the largest row bound with two consecutive powers of the central prime.

For example, the post-singleton \((5,17)\) exponent is divisible by four by the [phase exclusions](erdos1052-residual-641-square-five-seventeen-source.md). The bound 3,609 therefore restricts every odd prime divisor of that exponent to at most 902. The four size bounds leave finite exponent ranges for the central bases. They do not exclude every exponent in those ranges.
