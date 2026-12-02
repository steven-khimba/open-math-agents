# Exponent exclusions from forced primes in the fixed-167772161 branch

Use the [six-candidate hypotheses](https://github.com/lefttosolve2/open-math-agents/pull/147041) with repeated odd bases \(3967,z,w\), where \(z=167772161\). The [fixed-seed reduction](erdos1052-six-candidate-three-cuts.md) has \(a=v_2(n)=2^{23}m\) with \(m\) odd. The exclusions below use divisibility of individual prime-power successors, so they apply at arbitrary exponents and with arbitrary numbers of other simple rows.

## The binary index

For an odd prime \(P\) with \(\operatorname{ord}_P(2)=2^{24}d\), \(d\) odd, the condition \(d\mid m\) forces \(P\mid 2^a+1\). A prime \(P\) outside the three repeated bases must be simple. In this branch a simple odd prime congruent to \(2\pmod3\) is forbidden apart from 5. Also the only simple primes below 2224 are 3, 5, 7, 19, 31, 223 and 607, and all of those except 223 have predetermined suppliers. The prime 8191 also has a predetermined supplier, 16381. If \(P\) itself violates the conditions, or \(P+1\) supplies a forbidden or already supplied child, then \(d\nmid m\).

For \(d=3\), the prime \(1107296257\) has the required order, and its successor supplies the forbidden prime 17. For \(d=7\), the prime \(469762049\) has the required order and is \(2\pmod3\). The prime \(4194304001\) gives the same immediate obstruction for \(d=125\). Hence \(3\nmid m\), \(7\nmid m\), and \(5^3\nmid m\). In particular \(a=2^{23}\), or \(a\ge5\cdot2^{23}\).

The [binary replay](erdos1052-six-candidate-source-phases.py) checks \(P=1+2^{25}k\) for \(1\le k\le2{,}000{,}000\). A progression sieve marks composites using every prime through the square root of the largest candidate. At a surviving prime, set \(y=2^{2^{23}}\bmod P\) and take \(s\) to be the odd part of \(k\). Because the odd part of \(P-1\) is \(s\), the test \(y^s\equiv-1\pmod P\) is equivalent to the order of \(y\) having 2-adic valuation one. Strip prime factors from \(s\) while preserving the congruence to obtain the minimal \(d\), so \(\operatorname{ord}_P(2)=2^{24}d\). The case \(d=1\) is omitted, as it includes the allowed repeated base \(z\).

The replay finds witnesses for 38,725 distinct forbidden divisors, including 6,012 prime divisors. Some composite indices are already excluded by their proper divisors. Keeping just the smallest forbidden power \(q^{h_q}\le10000\) for each of the 249 prime bases that have such a witness gives a finite union of divisibility exclusions. By the Chinese remainder theorem the proportion of odd indices surviving these restrictions is \(\prod_q(1-q^{-h_q})<0.381\). This bounds the upper density among odd \(m\) in the branch without a cutoff on \(m\).

## The repeated exponents

If the exponent \(E\) at a repeated base \(b\) has \(v_2(E)=t\), then \(b^{2^t}+1\mid b^E+1\). Given a certified prime factor \(P\) of \(b^{2^t}+1\) outside the potential repeated support, follow a path of prime factors of simple successors. A forbidden prime or a simple prime with a different predetermined supplier rules out the phase. So does a square factor at a simple receiving prime. Each path is checked by exact modular exponentiation and divisibility. PARI/GP verifies the listed primes. The checks avoid the union of all possible repeated bases along the paths, so the certificates at \(z\) work uniformly across the six candidates.

For example, phase 16 at \(17029\) forces the prime \(1398691987457\), which is \(2\pmod3\). At \(18121\), phase 16 forces \(149247098881\), which would also supply 7 after 223 has filled it. Phase 18 at \(18121\) forces \(2112547717121\), another forbidden prime \(2\pmod3\). The replay checks 82 phase certificates in total, including the low phases at \(z\) that establish divisibility by 128. Combining the exclusions with the reduction's initial divisibilities gives the following lower bounds.

| Repeated base | Lower bound on \(v_2(E)\) supplied by this replay | Divisibility of \(E\) |
| ---: | ---: | ---: |
| \(167772161\) | 7 | 128 |
| \(15391\) | 9 | 512 |
| \(15619\) | 9 | 512 |
| \(16651\) | 11 | 2048 |
| \(17029\) | 17 | 131072 |
| \(17839\) | 11 | 2048 |
| \(18121\) | 22 | 4194304 |

In particular 17029 and 18121 require respectively eight and 256 times the minimum numbers of incoming copies in the starting reduction. Phases above the tested range and binary indices avoiding the certified divisors remain possible under these tests.

```sh
python3 research/erdos1052/erdos1052-six-candidate-source-phases.py
```
