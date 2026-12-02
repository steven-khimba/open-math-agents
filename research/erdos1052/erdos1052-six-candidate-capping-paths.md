# Prime parent floors for the six-candidate layer budgets

Use the hypotheses of [PR #147041](https://github.com/lefttosolve2/open-math-agents/pull/147041). The repeated odd primes are \(3967,167772161,w\), with \(w\) in the six-candidate list. The [binary budget](erdos1052-six-candidate-layer-budget.md#terminal-paths-and-the-shared-abundance-budget) and [repeated budget](erdos1052-six-candidate-repeat-layer-budget.md) allocate simple rows to paths above disjoint terminal groups. This checkpoint sharpens the abundance bound above each known group. It leaves the budget for other terminal paths in place.

## First parent of a known group

In the successor graph, a parent \(s\) of a simple row \(P\) has \(P\mid s+1\). When that parent is itself simple, write \(s=tP-1\). For each relevant group top \(P\), we have \(P\equiv1\pmod3\). Also \(s\ge2P-1>5\), so the branch's simple-prime restriction gives \(s\equiv1\pmod3\). Therefore \(t\equiv2\pmod6\). This restriction also follows from Hargrave's general 3–5 lemma under the branch's hypotheses on 3 and 5. The proof of the path product uses Hargrave's capping identity as an inequality, allowing other odd factors of \(s+1\). [Hargrave, Lemma 5.5 and `UPN.lemma35`, with `Chain.chain_prod`](https://zenodo.org/records/24713536)

The replay tests every multiplier of the form \(2\pmod6\) up to the displayed floor and certifies candidates with PARI/GP `isprime`. For each prime it factors the odd part of its successor and recursively factors successors of the simple rows it forces. The recursion decreases because each odd factor of a simple successor is smaller than the simple row. The replay stops at repeated recipients and rejects forbidden rows, incorrect suppliers of fixed simple primes or repeated use of any simple prime. The first possible parents in this relaxed closure check give the floors below.

| Group top \(P\) | Lower bound \(Q\) for a simple parent |
| ---: | ---: |
| 19423 | 155383 |
| 223 | 1769281 |
| 7933, in the \(w=15391\) group | 63463 |
| 16381 | 33548287 |
| 63463, in the other five groups | 2161422853 |

The last row is Zagaynov's bound under the original six-candidate hypotheses, conditional on \(63463\mid n\). The five groups in question already include 63463 as the unique supplier of 7933. The lower bound therefore applies whenever a path includes a simple parent above that group. The \(w=15391\) replay allows 63463 to be absent and uses 7933 as the top of its group. [Conditional donor theorem and replay](https://github.com/DanielZagaynov/open-math-agents/tree/eec2a515f72edd9ced8409aba39b0791baae4a74/research/Erdos1052/nine-candidate-exclusions/six-forced-successors/unique-7933-supplier/source-of-63463) · [Branch hypotheses and five-case supplier result](https://github.com/lefttosolve2/open-math-agents/pull/147041)

The same recursive test independently checks the numerical bound for a simple parent of 63463. Its only surviving candidate at or below 2161422853 is the endpoint for \(w=17029\).

If a selected upward path has a first row \(s\ge Q\) above its group top, each subsequent row \(y'\) obeys \(y'\ge2y-1\). The path can start with a parent supplying several children because the inequality uses only divisibility by the previous row. For successive rows define \(r=y-1\), so the corresponding \(r\) values at least double. Then

\[
 \prod_{i\ge0} (1+1/y_i)
 \le \prod_{i\ge0}\frac{2^i(s-1)+2}{2^i(s-1)+1}
 =\frac{s+1}{s-1}\le\frac{Q+1}{Q-1}.
\]

An empty path above the group contributes 1. In a path allocation the actual parent can fall on another path or a repeated origin, so this estimate only charges the successor path allocated to the group. Replacing \(P/(P-1)\) with \((Q+1)/(Q-1)\) in the group interval leaves the exact mask balance and shared tail calculation available unchanged.

## Replayed lower bounds

The binary columns bound \(J\), the total copies of repeated primes supplied by the binary layers. For \(t=\tau(m_2)\), the last column gives the defect \(K\) in \(J\ge65t-K\). The separate whole-binary-forest bound continues to apply.

| \(w\) | \(t=1\) | \(t=2\) | \(t=3\) | \(t=4\) | \(t=5\) | \(t=6\) | \(t=7\) | \(t=8\) | \(K\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 15391 | 17 | 18 | 35 | 52 | 69 | 86 | 103 | 120 | 1667 |
| 15619 | 7 | 12 | 35 | 58 | 81 | 104 | 127 | 162 | 736 |
| 16651 | 15 | 18 | 49 | 94 | 153 | 198 | 243 | 308 | 212 |
| 17029 | 16 | 18 | 63 | 106 | 149 | 192 | 235 | 278 | 242 |
| 17839 | 17 | 18 | 61 | 116 | 160 | 210 | 256 | 301 | 240 |
| 18121 | 15 | 18 | 77 | 130 | 181 | 240 | 299 | 358 | 166 |

The next table bounds the total outside supply \(S=j_r+j_z+j_w\) using the [six joint scenarios](erdos1052-six-candidate-repeat-layer-budget.md#joint-budgets) in the same order. For example, with \(w=18121\) and \(\tau(m_2)\ge4\), the minimum rises from 89 to 130.

| \(w\) | Minimum profile | \(\tau(m_2)\ge4\) | Nonsquarefree \(E_r\) | \(\omega(E_r)\ge2\) | \(m_z,m_w>1\) | \(m_2,m_z,m_w>1\), \(\omega(E_r)\ge2\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 15391 | 75 | 75 | 81 | 116 | 104 | 170 |
| 15619 | 71 | 78 | 82 | 115 | 99 | 165 |
| 16651 | 85 | 100 | 85 | 116 | 112 | 169 |
| 17029 | 85 | 106 | 85 | 91 | 94 | 139 |
| 17839 | 64 | 116 | 83 | 114 | 107 | 172 |
| 18121 | 85 | 130 | 93 | 128 | 119 | 183 |

All six minimum-profile floors are unchanged by this calculation. A uniform bound still requires control over the available supplies for unbounded indices.

## Three forced primes in the \(w=17029\) case

In this case, 155383 must occur as a simple prime, and its successor \(155384=8\cdot19423\) uniquely supplies 19423. Suppose 155383 is absent. The recursion excludes every remaining simple parent of 19423 below 8662657. Apply that higher floor and the unchanged bounds for the other three small groups.

For this implication only, tighten the shared terminal tail. The possible terminal primes strictly above 30000 and at most 2000000 are \(34057,126943,131071,524287,544927\). The branch provides the forced parent 68113 of 34057, with odd successor part exactly 34057. Use their two-row chain in this terminal's path. For each of the five terminals, multiply the displayed path bound above its top by the abundance of the included row or pair. A path capped by \(U\) contributes \(1-1/U\) to the shared sum in place of its previous summand \(2/(p+1)\). This follows by applying \(\prod_i(1-x_i)\ge1-\sum_i x_i\) to the disjoint path factors. The other terminal bounds remain the same. [Forced \(w\)-group suppliers](https://github.com/lefttosolve2/open-math-agents/pull/147041)

| Terminal | Path top | Floor on the first simple parent above the top |
| ---: | ---: | ---: |
| 34057 | 68113 | 544903 |
| 126943 | 126943 | 16248703 |
| 131071 | 131071 | 4194271 |
| 524287 | 524287 | 1048573 |
| 544927 | 544927 | 243037441 |

Include the simple row 31, whose supplier is 3967, and use the capped paths through the four known groups. The exact product calculation gives total simple abundance less than \(1.999997056\). The [exponent bound at 3967](erdos1052-six-candidate-three-cuts.md#the-exponent-of-3967-and-the-simple-prime-product), with the binary and other repeated exponents, requires simple abundance above \(2-2^{-798}\). This contradiction forces 155383 throughout the \(w=17029\) case. The order of 2 modulo 155383 is odd. The orders of each of the three repeated odd bases are \(155382=2\cdot3\cdot19\cdot29\cdot47\). An exponent giving \(-1\) is therefore an odd multiple of 77691. This is impossible at 3967 because the exponent cannot have a factor 3, and impossible at \(z,w\) because their exponents are even. The valuation balance therefore gives 155383 a simple parent, whose floor from the recursive test is 1108813087.

Now include 155383 in the known path above 19423 and bound the further path by its new floor. Its only odd child is 19423, so the two rows can be assigned to the same path. In turn, suppose either 126943 or 131071 is absent and remove its contribution from the tightened terminal sum. Each resulting exact upper bound on the simple abundance is below \(1.999994\), forcing both primes in the \(w=17029\) case. They are separate terminals since \(126944=32\cdot3967\) and \(131072=2^{17}\). The orders at 126943, in the base order \(2,3967,z,w\), are \(63471,63471,42314,63471\). The only even one requires an odd exponent of \(z\). The four orders at 131071 are odd. Thus the valuation balance gives each of these terminals a simple parent as well.

The bound tables above still use the same four groups for all six candidates.


Run the [replay](erdos1052-six-candidate-capping-paths.py) with assertions enabled and `gp` on `PATH`.

```sh
python3 research/erdos1052/erdos1052-six-candidate-capping-paths.py
```
