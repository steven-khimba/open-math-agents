# The three outside valuations in the fixed-167772161 branch

Take the six-candidate hypotheses of [PR #147041](https://github.com/lefttosolve2/open-math-agents/pull/147041) with repeated odd primes \(r=3967\), \(z=167772161\), and \(w\). Let \(j_p\) count all copies of \(p\) supplied from outside its component and simple descendant forest. The count \(j_z\) includes the one binary seed copy proved in the [branch's Lean certificates](https://github.com/DanielZagaynov/open-math-agents/pull/1). Write \(I\) for the number of copies transferred by simple vertices of the binary forest, summed over the three repeated primes.

## The binary seed requires indirect transfer

The order of 2 modulo \(z\) is \(2^{24}\), so \(a=v_2(n)\) is an odd multiple of \(2^{23}\). Neither \(r\) nor \(w\) can divide \(2^a+1\), because its order would have to be divisible by \(2^{24}\). Thus the direct part of the transfer is exactly \(z\), and the rest of the transfer is a product of \(I\) factors from \(\{r,z,w\}\), counted with multiplicity.

The [binary replay](erdos1052-six-candidate-binary-budget.py) excludes every budget below the following bounds.

| \(w\) | Lower bound on \(I\) | Transfer budgets excluded |
| ---: | ---: | ---: |
| 15391 | 20 | 1,540 |
| 15619 | 28 | 4,060 |
| 16651 | 31 | 5,456 |
| 17029 | 19 | 1,330 |
| 17839 | 40 | 11,480 |
| 18121 | 23 | 2,300 |

For each trial transfer \(D\), the exact search starts with \(Q=D\) and \(B=\lfloor\log_2D\rfloor\), and treats \(D/z\) as the unspent indirect product. At a prefix, \(Q\) is \(z\) times the unspent product times the product of the current simple roots. The integer \(B\) increases by the dyadic cost of each inserted row. A completion must have \(Q=2^a+1\) and \(B=a\), with \(a\) in the required phase. The search uses the same [exact horizon bound](erdos1052-low-transfer-exact.md) as the small-transfer replay. It allows simple 3 and checks that the known Wall binary forest, which contains 3, still survives when its rows are supplied to the search.

Only the seven permitted odd primes below 2224 can occur, and 31 belongs to the 3967 forest. The forced simple edges \(5\to3\), \(19\to5\), \(607\to19\), \(19423\to607\), \(223\to7\), and \(16381\to8191\) are conditional constraints on the binary forest: if either endpoint occurs there, so does the other. The same holds for \(63463\to7933\) and \((4w-3)\to(2w-1)\) in the five cases other than 15391, by the [branch's additional Lean certificates](https://github.com/lefttosolve2/open-math-agents/pull/147041). A simple recipient is filled by its unique known supplier, so the search rejects any competing row. A prefix root with a required simple parent cannot be a final seed root. These filters only use the branch hypotheses and the published forced primes.

## Coupling all three cuts

Write \(b_p\) for the dyadic cost of the cut at \(p\) and \(t_{pq}\) for the copies sent from that cut to \(q\). In addition to the two earlier ratios, the third cut gives

\[
 R_r=\frac{2^{b_r}z^{t_{rz}}w^{t_{rw}}}{r^{j_r}}.
\]

Its cost includes seven units from \(3967^{v_{3967}(n)}+1\), because the exponent is odd and \(3967+1=2^7\cdot31\). It also includes five units from \(31+1\). The three cuts have disjoint masks on the forced groups. Include \(2w-1\) and, where proved, \(4w-3\), \(63463\), and \(142711\) in those groups. Each selected group charges the corresponding dyadic costs and actual transfers at its known rows. In the five branches with 63463, its simple supplier exceeds two billion, lies in the same forest, and is outside all named groups. Its cost contributes at least one further unit.

With \(H\) the mandatory ordinary primes, \(I_p\) its intersection with the cut, and \(g(S)=\prod_{q\in S}(1+1/q)\), the product bound is now

\[
 \prod_{p=r,z,w}\frac{R_p}{g(I_p)}<\frac{2}{g(H)}.
\]

For each receiving prime the cross-transfers must fit its deficit and leave one copy at \(z\) for the seed. Column balance also gives

\[
 \sum_p j_p-\sum_{p\ne q}t_{pq}=1+I.
\]

The [three-cut replay](erdos1052-six-candidate-three-cuts.py) uses the certified binary lower bounds as well as the earlier two-cut bounds. It gives the following results.

| \(w\) | Lower bound on \(j_r\) alone | Lower bound on \(j_r+j_z+j_w\) |
| ---: | ---: | ---: |
| 15391 | 26 | 75 |
| 15619 | 18 | 71 |
| 16651 | 20 | 85 |
| 17029 | 13 | 85 |
| 17839 | 19 | 64 |
| 18121 | 24 | 85 |

At a displayed bound of 85 the search exhausted every triple of total at most 84. In the other three rows it stops at the first tuple satisfying the necessary arithmetic conditions. These tuples need not be real forests. The six cases and their uniform bound on the binary exponent remain open.

```sh
python3 research/erdos1052/erdos1052-six-candidate-three-cuts.py
```
