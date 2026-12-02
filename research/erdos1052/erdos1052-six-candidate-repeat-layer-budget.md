# A joint deficit budget for the repeated-source layers

This continues the [binary layer calculation](erdos1052-six-candidate-layer-budget.md) in the [six-candidate branch](https://github.com/lefttosolve2/open-math-agents/pull/147041) with repeated odd bases \(r=3967\), \(z=167772161\), and \(w\). Let \(E_p=k_pm_p\) be the exponent at a repeated base, with \(k_p\) a power of two and \(m_p\) odd. If \(h_{p,d}\) copies of \(p\) are returned by its layer \(d\mid m_p\), define \(j_{p,d}=k_p\varphi(d)-h_{p,d}\). Each deficit is positive by the [layer ledger](erdos1052-compressed-suppliers.md#the-budget-of-a-layer). Their sum \(j_p\) counts copies of \(p\) coming from outside its origin forest. Write \(S=j_r+j_z+j_w\).

## Screening one layer

Write \(F_d=p^{k_p\varphi(d)}\rho_d\), and let \(U_d\) be the product sent to the other two repeated bases. The layer's simple abundance is

\[
 A_d = \frac{2^{C_d}U_d}{p^{j_{p,d}}\rho_d}.
\]

The initial layer at \(r\) has only the simple row 31, since \(3967+1=128\cdot31\) and \(31+1=32\). Its deficit is one. For each noninitial squarefree layer at \(r\), use the normalization \(\rho_0=(1+1/r)^{\mu(d)}\). For a nonsquarefree layer use \(\rho_0=1\). Every prime divisor of \(E_r\) is at least 67 by the [3967 certificate](erdos1052-six-candidate-three-cuts.md#the-exponent-of-3967-and-the-simple-prime-product), so the remaining Möbius terms have absolute log sum at most \(\sum_{a\ge67}r^{-a}\). Hence \(|\rho_d/\rho_0-1|<2^{-768}\). At \(z\) and \(w\), use \(\rho_0=1\) and error \(2^{-2048}\) since \(k_z\ge128\) and \(k_w\ge512\).

For deficits \(j\le32\), enumerate \(U_d\) supported on the other two repeated bases. Candidate ratios \(2^{C_d}U_d/(p^j\rho_0)\) have denominator dividing the numerator of \(p^j\rho_0\) in lowest terms. Its reciprocal exceeds twice the error threshold. Thus any ratio compatible with \(1\le A_d<2\) lies in \([1,2]\), including the exact endpoints in the screen. For each set of known simple groups, enforce their minimum dyadic cost and the necessary copy of \(r\) from 7933 if \(r\) is a cross recipient. Screen the ratios against the [same group intervals and terminal tail](erdos1052-six-candidate-layer-budget.md#terminal-paths-and-the-shared-abundance-budget) as the binary layers. For each admissible deficit retain its least required share of the tail. A layer with at least 33 outside copies is relaxed to cost 33 with no group or tail requirement.

## Joint budgets

All three repeated origins and the binary origin have disjoint simple rows. Therefore their known groups are disjoint and their terminal tail factors still share the product cap \((1-E)^{-1}\). For each source and layer profile, keep the nondominated pairs of deficit and required tail factor at each group mask. Combine the pairs only when their masks are disjoint and their tail factors fit the shared cap. The binary transfer \(J\) must satisfy \(J\le S\) by the [outside valuation identity](erdos1052-six-candidate-three-cuts.md#coupling-all-three-cuts). The joint replay includes the prior individual and paired lower bounds and imposes this inequality as a lower bound on \(S\).

The group-free deficit prices below apply even if a layer has arbitrarily many suppliers. The constant \(K\) bounds total savings relative to 33 per repeated layer other than the fixed initial layer at \(r\). To compute it, relax the source and type of every such layer to any of the five types. A cheaper group-free layer takes a positive share of the terminal tail, and at most four layers can use groups. With the fixed initial layer at \(r\) added back, this proves

\[
 S\;\ge\;1+33\bigl(\tau(E_r)-1+\tau(m_z)+\tau(m_w)\bigr)-K.
\]

| \(w\) | Positive squarefree at \(r\) | Negative squarefree at \(r\) | Nonsquarefree at \(r\) | At \(z\) | At \(w\) | \(K\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 15391 | 33 | 33 | 33 | 10 | 32 | 473 |
| 15619 | 33 | 33 | 33 | 27 | 17 | 119 |
| 16651 | 33 | 29 | 33 | 24 | 31 | 105 |
| 17029 | 33 | 12 | 33 | 19 | 27 | 204 |
| 17839 | 33 | 33 | 33 | 16 | 25 | 280 |
| 18121 | 33 | 33 | 33 | 22 | 26 | 92 |

The conditional bounds below use the original layer identities. In the first column use only the universally required layers. Each additional condition supplies the indicated profile. For \(\omega(E_r)\ge2\), two prime layers are negative and their product layer is positive. For nonsquarefree \(E_r\), use a prime layer and its square layer. Each even exponent with nontrivial odd part supplies at least two layers. Extra layers can be omitted from this calculation because their deficits are positive and their inclusion can only restrict the shared group and tail allocations.

| \(w\) | Minimum profile | \(\tau(m_2)\ge4\) | Nonsquarefree \(E_r\) | \(\omega(E_r)\ge2\) | \(m_z,m_w>1\) | \(m_2,m_z,m_w>1\), \(\omega(E_r)\ge2\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 15391 | 75 | 75 | 75 | 94 | 84 | 139 |
| 15619 | 71 | 71 | 82 | 115 | 80 | 146 |
| 16651 | 85 | 88 | 85 | 99 | 85 | 138 |
| 17029 | 85 | 85 | 85 | 85 | 85 | 118 |
| 17839 | 64 | 90 | 76 | 108 | 85 | 148 |
| 18121 | 85 | 89 | 85 | 103 | 98 | 160 |

Here \(m_2=a/2^{23}\). These budgets give lower bounds on outside supplies. The branch still needs a bound on the supplies available at large indices.

```sh
python3 research/erdos1052/erdos1052-six-candidate-repeat-layer-budget.py
```
