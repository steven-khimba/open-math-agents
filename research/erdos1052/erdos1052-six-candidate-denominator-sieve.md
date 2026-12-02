# Reduced determinant denominators in the six-candidate branch

Use the [six-candidate hypotheses and forced simple groups](erdos1052-six-candidate-three-cuts.md), with repeated odd bases $3967,167772161,w$. Let $S_w$ contain the repeated origins reachable from $w$, including $w$. A simple row is *downstream* if it belongs to one of these origin forests. Write $m/h$ in lowest terms for the $w$ coordinate of $M^{-1}c$, using the [transfer matrix, orientation and dyadic cost vector](erdos1052-terminal-component-determinant.md#extending-the-bound-across-several-components).

| Downstream simple rows known to be absent | 15391 | 15619 | 16651 | 17029 | 17839 | 18121 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| No restriction | 1 | 1 | 2 | 2 | 2 | 2 |
| 3 | 1 | 1 | 3 | 3 | 3 | 3 |
| 3 and 7 | 12 | 15 | 13 | 10 | 6 | 6 |
| 3, 7 and 31 | 12 | 15 | 31 | 16 | 8 | 13 |

Each entry is a lower bound on $h$. In addition, $h=2$ requires simple 3 downstream in every case, including the first two columns. These are restrictions on which origins can own the forced simple groups. The upper range of $h$ remains open.

## Abundance per unit of dyadic cost

If $A_q$ and $c_q$ are the group abundance and cost, let $u_q=(M^{-1})_{wq}$. The downstream determinant identity gives $u_q\ge0$, $m/h=\sum_q u_q c_q$ and

$$
 \log2-\frac{h\log w}{m} = \frac{\sum_q u_q\log A_q}{\sum_q u_q c_q}>0.
$$

Thus any partition of each group's physical rows into blocks with abundance $B$ and cost $k$ provides an upper bound by the largest $\log(B)/k$. All seven eligible simple prime rows below 2224 belong to the three disjoint blocks $G_3=(3,5,19,607,19423)$, $G_7=(7,223)$ and $G_{31}=(31)$. The forced edges put all the rows in each block in the same forest. Some blocks can belong to the binary forest and contribute nothing to this average. Write $A(G)=\prod_{t\in G}(1+1/t)$. The three dyadic costs are 15, 8 and 5, respectively. All other simple rows have abundance at most $2225/2224$ and cost at least one. Each repeated row has abundance at most $R=1000001/1000000$ by the [branch exponent bounds](erdos1052-six-candidate-three-cuts.md#the-exponent-of-3967-and-the-simple-prime-product).

When $G_3$ occurs downstream, put the repeated row of its own forest into its block. Its abundance is then at most $A(G_3)R$ and its cost at least 16. The other simple blocks and unpaired roots have lower log abundance per unit of cost. In the absence of $G_3$, if $G_7$ occurs downstream, pair that block with its repeated root to obtain $A(G_7)R$ at cost at least 9. If both are absent and 31 occurs, its repeated root is 3967, of cost seven, so the pair has abundance at most $(32/31)R$ at cost 12. If all three are absent, $2225/2224$ at cost one bounds each row. The [exact replay](erdos1052-six-candidate-denominator-sieve.py) checks the block comparisons and that these four successive upper bounds decrease.

## Integer test

Let $(B,k)$ be the applicable abundance bound and its cost. Positivity gives $2^m>w^h$. At fixed $h$ the left side $\log 2-h\log(w)/m$ increases with $m$, so it suffices to test the first integer $m$ coprime to $h$ with $2^m>w^h$. If the inequality $2^{mk}\le w^{hk} B^m$ fails there, the proposed denominator is impossible. The replay checks every positive denominator below the table entry, then verifies that the relaxed inequality permits the displayed one. This test uses the forest-wide valuations and the group memberships. It makes no bound on the number of simple descendants.

```sh
python3 research/erdos1052/erdos1052-six-candidate-denominator-sieve.py
```

## Exact terminal test at 16651

If $w=16651$ reaches no other repeated origin, its transfer matrix is $[j_w]$. Its abundance is exactly $(2^m/w^h)^k$ with $c_w=km$ and $j_w=kh$. Since it lies strictly between one and two, $m$ must be the bit length of $w^h$, and only finitely many $k$ need checking for each $h$. The [existing capped group intervals](erdos1052-six-candidate-capping-paths.md) enclose the possible simple abundance, allowing the repeated-root correction by an error of $2^{-800}$. The 31 group belongs to the forest of 3967. The group at 7933 sends a copy to 3967, so its presence would give an outgoing edge from $w$ to another origin. Omit both groups from this test. All assignments of the groups at 3, 7 and 8191 are covered by the remaining masks.

For every $h\le252$ the exact rational test excludes every mask and power $k$. The first match is $h=253$, $m=3548$, $k=2$, with the groups at 7 and 8191. Membership in these intervals is a necessary condition. Thus if $h_w\le252$, the origin at 16651 must supply, directly or through its simple descendants, a different repeated origin. The terminal-tail calculation in this test requires PARI/GP on `PATH`.

## Small group owners at 16651

For $h_w\le16$, enumerate the three remaining possible sets $S_w$ by adjoining 3967, 167772161 or both to $w$. Independently assign each group at 3 and 7 to one of the four physical forests, including the binary forest. The group at 31 always belongs to 3967. This gives 48 profiles. The other simple rows can be left unassigned and bounded by $2225/2224$ per cost unit.

The tops 19423 and 223 each require a simple parent. The orders of $(3967,167772161,16651)$ at 19423 are $(9711,9711,6474)$, and those at 223 are $(222,74,222)$. The even exponents at 167772161 and 16651 cannot produce $-1$ with these orders. The exponent at 3967 has no prime divisor below 67, ruling out divisibility by the half-order 111 at 223. Its order at 19423 is odd. The parent of either top in a repeated forest must therefore be an additional simple row. The successors of every named small-group row are coprime to both tops. The parent is at least 2224, and counting one such parent suffices even if the two tops share it.

For each reachable origin, combine its root and all assigned small groups into one block. When the block contains the group at 3 or 7, include the one additional parent using its abundance upper bound and one unit of cost. Test all other rows as singletons. The numbers of profiles passing the resulting necessary inequality are below. The replay's `owner_profiles(h)` returns the individual triples of reachable-set mask and owners for any listed $h$.

| Denominator | Profiles passing | Passing with 3 absent downstream |
| ---: | ---: | ---: |
| 1 | 0 | 0 |
| 2 | 20 | 0 |
| 3 | 28 | 0 |
| 4–5 | 36 each | 8 each |
| 6–12 | 39 each | 11 each |
| 13–16 | 44 each | 16 each |

In particular $h_w=2$ forces the group at 3 into the forest at $w$ or 167772161, reachable from $w$ in either case. At $h_w=3$ that group must still be reachable. Further constraints must determine which of the surviving owner profiles occur in actual solutions.
