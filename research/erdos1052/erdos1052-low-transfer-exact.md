# Exact seed exclusions for low binary transfers

Let \(D\) be odd, \(3\nmid D\), and put \(j=\lfloor\log_2D\rfloor\) and \(T=D/2^j<4/3\). The [earlier screen](erdos1052-low-transfer-exclusions.md) uses abundance gaps and finite exponent checks. The [exact seed search](erdos1052-low-transfer-exact.py) takes its survivors and uses the equality between the dyadic state and the binary exponent at a completed forest.

Through one million the exact search excludes 17,511 of the 19,536 survivors of the earlier screen. The Python and C++ search backends agree on all results through 100,000. The C++ backend covers the full range.

| Transfer range | Earlier survivors | Exact exclusions | Relaxed matches | Limits | Maximum states per transfer |
| --- | ---: | ---: | ---: | ---: | ---: |
| 5 to 100,000 | 2,409 | 2,186 | 40 | 183 | 39,652 |
| 100,001 to 1,000,000 | 17,127 | 15,325 | 13 | 1,789 | 39,524 |

The SHA-256 digests of the comma-separated, increasing exclusion lists are `133667e2441f40a86adb1a4133cce9ae985723d1dc028f25065dceae0db87cf4` and `cf7ce806a30ac9d8f88027abf2878434f014c5733a5ab964e28bf1172488664b`, respectively.

## The initial layer

The binary forest has abundance \(T/(1+2^{-a})\), where \(a=v_2(n)\). It has no simple row 3 because that row alone contributes \(4/3\). Thus \(a\) is even. Each of its simple primes is \(1\bmod3\), since a prime \(2\bmod3\) would supply 3. Write \(a=km\) with \(k\) a power of two and \(m\) odd. The initial seed factor \(F_k=2^k+1\) is \(2\bmod3\), so at least one of its prime factors \(p\equiv2\bmod3\) divides \(D\). Because \(\operatorname{ord}_p(2)=2k\), the prime factors of \(D\) give a finite list of phases \(k\). Also \(D\le2^a+1\), by the exact binary abundance identity and the nonnegative dyadic cost of the forest.

For \(k\le32\), factor \(F_k\) and every successor of a simple row forced by it. This forest is closed under simple descendants. If it spends transfer \(D/D'\) and has dyadic cost \(C_1\), its abundance is \(2^{C_1}D/(F_kD')\). The outside forest therefore has abundance

\[
\frac{W}{1+2^{-a}},\qquad W=\frac{F_kD'}{2^{j+C_1}}.
\]

Use the initial integer state \((X,e)=(F_kD',j+C_1)\), with spendable transfer \(D'\). Omit the forced simple rows and the repeated bases dividing \(D\). For \(k>32\), retain the whole forest, so \((X,e)=(D,j)\). Subtract the known valuation of \(F_k\) at each repeated base dividing it from the spendable transfer. The unspent copies used directly in the seed are still included in \(X\). The search permits the remaining simple roots to lie in any seed layer.

## The exact search

At a prefix with simple root product \(R\), the state \(X\) is the initial numerator multiplied by \(R\) and divided by the transfer spent so far. The state \(e\) is the initial index plus the cost of the prefix. Cancellation of simple children gives the prefix abundance \(W2^e/X\). At a completion \(e=a\) and \(X=2^e+1\). A next row \(p\) with \(p+1=2^c m\) uses an odd factor \(m\) made of a divisor of the remaining budget and a subset of the current simple roots. It changes the state by

\[
(X,e)\longmapsto (2^cX-X/m,e+c).
\]

With \(G=X-2^e>0\), the next row must exceed \(2^e/G\). If the least possible final exponent for a proper continuation is \(a_0\), its relative abundance gain must be at least \((G-2^{e-a_0})/X\). The implementation can replace \(a_0-e\) by a smaller positive integer to bound that gain conservatively.

The [terminal tail bound](erdos1052-transfer243-exact.md#a-finite-horizon-for-each-prefix) bounds the possible gain from rows beyond each proposed horizon. With budget \(B\), an unseen terminal successor is \(2^c h\) for some \(h\mid B\). For any dyadic endpoint \(2^E\), pure terminal chains starting with successor at or above the endpoint contribute at most \(4/2^E\). At most \(\Omega(B)\) of the terminal chains there have \(h>1\), adding at most \(2\Omega(B)/2^E\). Here \(\Omega\) counts factors with multiplicity. For the smaller terminal successors, the code checks every eligible \(h\) and \(c\) and adds the individual chain bounds. The native version rounds every bound upwards and does the comparisons with integers.

The search admits values passing a necessary primality filter and relaxes which seed layer can contain a root. Only exhaustion of every phase certifies an exclusion. An exact match or a state or horizon limit leaves that transfer unresolved. The default limits are 20,000 states per phase and a dyadic horizon index of 80.

## Replay

```sh
python3 erdos1052-low-transfer-exact.py --limit 100000 --lists
c++ -O3 -std=c++20 erdos1052-low-transfer-native.cpp \
  $(pkg-config --cflags --libs gmpxx) -o /tmp/transfer-exact-native
python3 erdos1052-low-transfer-exact.py --native /tmp/transfer-exact-native --limit 100000 --lists
python3 erdos1052-low-transfer-exact.py --native /tmp/transfer-exact-native \
  --start 100001 --limit 1000000 --progress --lists
```
