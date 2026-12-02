# Joint outside-valuation bounds in the special 167772161 branch

Take the six-candidate hypotheses of [PR #147041](https://github.com/lefttosolve2/open-math-agents/pull/147041) with \(z=167772161\). For \(r=z,w\), let \(j_r\) count all copies of \(r\) supplied from outside its component and simple descendant forest. In particular, \(j_z\) includes the one binary copy. The separate lower bounds from [Daniel Zagaynov's forest calculations](https://github.com/DanielZagaynov/open-math-agents/pull/1) can be tightened by checking the cuts jointly.

| \(w\) | Sum of separate lower bounds | Joint bound on \(j_z+j_w\) |
| ---: | ---: | ---: |
| 15391 | 23 | 32 |
| 15619 | 25 | 31 |
| 16651 | 30 | 36 |
| 17029 | 28 | 33 |
| 17839 | 32 | 36 |
| 18121 | 29 | 45 |

Use the four forced simple groups from the earlier proof, namely \(\{3,5,19,607,19423\}\), \(\{7,223\}\), \(\{8191,16381\}\), and \(\{7933\}\). The group containing a selected prime lies entirely in its origin's forest. The simple prime 31 belongs to the 3967 forest. Let \(H\) be the union of these groups and 31, and \(I_r\) be the part of \(H\) in the \(r\) forest. Write \(g(S)=\prod_{p\in S}(1+1/p)\).

The exact cut ratios are

\[
 R_z=\frac{2^{b_z}3967^{c_z}w^{d_z}}{z^{j_z}},\qquad
 R_w=\frac{2^{b_w}3967^{c_w}z^{d_w}}{w^{j_w}}.
\]

Each ratio is strictly above \(g(I_r)\). The two cuts have disjoint simple descendants, so their group masks are disjoint. The odd rows outside the cuts contribute at least \(g(H\setminus(I_z\cup I_w))\); the binary row supplies a further strict factor. Thus

\[
 \frac{R_z}{g(I_z)}\frac{R_w}{g(I_w)}<\frac{2}{g(H)}.
\]

Also \(d_z\le j_w\) and \(d_w<j_z\), because a cross-transfer is an outside copy and one of the outside copies of \(z\) comes from the binary row. In each cut, the dyadic cost includes at least one unit for its root and the full cost of every selected simple group. The presence of 7933 uses one copy of 3967.

The [exact replay](erdos1052-six-candidate-joint-cuts.py) first reproduces the separate minima. For each deficit pair below the tabulated sum, it enumerates all possible numerator products in the strict abundance intervals, then enforces the joint inequality, disjoint masks and cross-transfer constraints. It finds a pair satisfying these numerical constraints at each tabulated sum. That is a check of the bound within this system of constraints. The six cases and their uniform bound on the binary exponent remain open.
