# A joint transfer budget for the binary layers in the fixed-167772161 branch

Use the [six-candidate branch](https://github.com/lefttosolve2/open-math-agents/pull/147041) with repeated odd bases \(R=\{3967,167772161,w\}\). Write \(a=km\) with \(k=2^{23}\), \(m\) odd, and \(t=\tau(m)\). Let \(J\) be the total number of repeated-prime copies supplied by the binary origin and its simple descendants, counted with multiplicity. The exact direct input is one copy of \(167772161\), so \(J=1+I\) in the [outside valuation ledger](erdos1052-six-candidate-three-cuts.md).

## Every layer carries a transfer

For each \(d\mid m\), put \(F_d=\Phi_{2d}(2^k)\), its factor of \(2^a+1\). Assign its simple prime factors and their simple descendants to the layer at \(d\). Simple rows have a unique supplier, so the layers have disjoint simple rows. The [layer balance](erdos1052-compressed-suppliers.md#the-budget-of-a-layer) is

\[
 A_d=\frac{2^{C_d}D_d}{F_d},\qquad
 D_d=\prod_{q\in R}q^{h_{d,q}},\qquad J=\sum_{d\mid m}\Omega(D_d),
\]

where \(A_d\) is the abundance of the simple rows and \(C_d\) their dyadic cost. The initial layer has \(167772161\mid D_1\). For \(d>1\), every [positive layer](erdos1052-pure-prime-square.md#positive-layers-must-spend-transfer-at-even-reduced-exponent) at this \(k\) carries a transfer. A pure negative layer requires \(315\mid d/\operatorname{rad}(d)\) by the [negative-layer residue sieve](erdos1052-pure-prime-square.md#replay-and-consequences). This is incompatible with \(3\nmid m\), which follows from the [forced binary factor 1107296257](erdos1052-six-candidate-source-phases.md#the-binary-index). Hence \(D_d>1\) for all \(d\).

For \(\Omega(D_d)\le64\), the dyadic mantissa of \(D_d\) determines the abundance at the precision needed here. In fact

\[
 \rho_d=F_d/2^{k\varphi(d)},\qquad
 1-\epsilon<\rho_d<1+\epsilon,\qquad \epsilon=2^{-2048}.
\]

By Möbius inversion, \(\rho_d\) is a product of \(1+2^{-kj}\) with exponents in \(\{-1,0,1\}\) for \(j\mid d\). The sum of the corresponding logarithms in absolute value is at most \(1/(2^k-1)\), which yields the displayed bounds. Write \(M(D)=D/2^{\lfloor\log_2D\rfloor}\). Since \(D_d\) is odd, greater than one, and less than \(2^{1792}\) in the tested range, \(M(D_d)\) is separated from 1 and 2 by more than \(2\epsilon\). With \(1\le A_d<2\), the layer balance gives \(A_d=M(D_d)/\rho_d\). Untested transfers already have cost at least 65.

## Terminal paths and the shared abundance budget

Below 30,001 the only possible binary terminals are 3, 7, 7933, 8191. Here a terminal is a simple row all of whose odd output goes to repeated bases. The terminal 31 is outside the binary forest. The other four terminals have respective known groups

\[
 (3,5,19,607,19423),\qquad (7,223),\qquad (7933),\qquad (8191,16381).
\]

For the five cases other than \(w=15391\), include 63463 above 7933, using the [certified supplier in the branch](erdos1052-six-candidate-three-cuts.md). Each group is a chain of simple edges and belongs to a single layer if it enters the binary forest. The group at 7933 requires one copy of 3967 in that layer.

Assign each vertex to one terminal below it, taking the known group chains first. This breaks a layer into upward paths. Above the top row \(P\) of a known group the path abundance is at most \(P/(P-1)\). For an otherwise unassigned terminal \(p\) the entire path abundance is at most \((p+1)/(p-1)\). Both bounds follow by telescoping the lower path growth \(x\mapsto2x-1\).

Let \(E\) bound the sum of \(2/(p+1)\) over all possible terminals \(p>30000\). The [replay](erdos1052-six-candidate-layer-budget.py) enumerates shapes \(p+1=2^c r^i z^j w^h\) with odd factor exponents through six. It certifies the primes through \(10^{10}\), checks the low terminal list, and sums the large tail by geometric series. The parity condition \(c+j\) odd comes from \(p\equiv1\pmod3\) for \(p>30000\). Outside the exponent cube the upper tail is twice the difference between the complete and truncated products of the geometric sums in the three odd factors. It is safe to count all the resulting terms beyond the prime-testing cutoff.

For a choice \(S\) of groups let \(G_S\) be their product of abundances and \(P_S\) their product of top-row path bounds. The measured layer abundance is at least \(G_S\) and at most \(G_SP_S U_d\), where \(U_d\) is the product of \((p+1)/(p-1)\) over its terminals above 30000. These upper tails share one budget across **all** layers. Their terminal sets are disjoint and the product of \(1-2/(p+1)\) over their union is at least \(1-E\), so \(\prod_d U_d\le(1-E)^{-1}\).

## Certified bounds

Enumerate the exponent triples of total at most 64 and screen each dyadic mantissa against the interval for its group assignment. For the initial layer impose the direct copy of \(167772161\). For each surviving mantissa \(M\) record the required tail factor

\[
 \max\left(1,\frac{M}{(1+\epsilon)G_SP_S}\right)\le U_d.
\]

At a given copy count and group assignment, keep the smallest such factor. Choices with higher cost and no smaller factor cannot improve the bound. A joint check assigns each group at most once and requires the product of the recorded factors to fit within \((1-E)^{-1}\). A layer with at least 65 copies uses the relaxed cost 65 and spends no tail or groups in this check.

The following lower bounds on \(J\) use that allocation. The last column gives the linear bound \(J\ge65t-K\) within each branch. To calculate \(K\), the cheapest tail factor above one among the group-free options bounds how many group-free layers can save any copies. There are also at most four layers with groups and one initial layer. The replay runs the joint check with enough slots for all of these saving layers, bounding total savings relative to charging 65 per layer.

| \(w\) | Price for one group-free layer | \(J\) at \(t=2\) | \(t=3\) | \(t=4\) | \(t=6\) | \(t=8\) | \(K\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 15391 | 17 | 18 | 35 | 52 | 86 | 120 | 1722 |
| 15619 | 23 | 12 | 23 | 58 | 104 | 150 | 828 |
| 16651 | 31 | 10 | 35 | 74 | 164 | 268 | 272 |
| 17029 | 43 | 18 | 37 | 80 | 168 | 267 | 304 |
| 17839 | 36 | 18 | 52 | 90 | 172 | 266 | 311 |
| 18121 | 23 | 14 | 40 | 75 | 165 | 277 | 253 |

Combine these bounds with the existing minimum on \(I=J-1\) from the full binary forest. In all six cases, \(\tau(m)\ge4\) requires at least 51 indirect copies. The bound at \(t=4\) continues to hold at larger \(t\): discarding extra noninitial layers relaxes the allocation and the shared abundance budget. These are constraints on the supplies required by each index. A bound on the supplies available as the index grows is still needed for a uniform bound on \(a\).

```sh
python3 research/erdos1052/erdos1052-six-candidate-layer-budget.py
```
