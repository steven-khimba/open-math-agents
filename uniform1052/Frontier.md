# A logarithmic bound for the repeated-prime frontier

Write Δ for the physical determinant, L=log₂ Δ, and assume Δ≥2. Exclude the optional closed pair 9,5 when counting repeated odd bases. Let p be the least remaining repeated odd base. The following paper bounds hold at **arbitrary determinant**, including multiple strongly connected components.

    #{repeated bases ≤U} ≤ L+1+2L log₂ U,                         (1)
    p < 10^14 L log₂(2L).                                       (2)

The second conclusion uses the pure forest gap and improves the dependence on Δ in [Anchor](Anchor.md). The first uses no numerical gap. The proof also gives a bound for paths feeding large repeated primes, even in the presence of much smaller repeated primes.

## Two views of a cut

Use the full graph with source 2 and the compressed graph of [Shapes](Shapes.md). Omit the terminal pair from the compressed graph, since the incoming choice for its repeated base is forced after removing self-returns and the pair has no exits. The remaining graph has Δ rooted trees, and each nonsource vertex has at least two incoming edges counted with multiplicity, excluding loops.

Every rooted tree in this compressed graph has at most 2L leaves. Indeed for each leaf pick a second incoming edge. Any choice between original and second parents is safe except for cycles among leaves using their second edges. Those cycles are disjoint and have length at least two. Keep one original parent fixed per cycle. The remaining choices give at least 2^(leaves/2) trees. Parallel edges are distinct choices.

For any nonempty set S of remaining repeated targets ≤U, let R be the vertices reachable from 2 in the full graph without entering S, and B the complementary set of odd vertices. Let b_q count copies from R to q in S. Every edge going from R into B lands in S. With Y=log₂ U the [cut identity](Cuts.md) gives

    2^|B| < 2 ∏ q^b_q,       |B| < 1 + Y ∑ b_q.                  (3)

The positive b_q correspond exactly to the distinct accessible targets in the compressed graph. Indeed each simple intermediate vertex has a unique parent, and every simple chain terminates backwards at the source or a repeated vertex. The vertices in R can be given parents inside R in order of discovery. Choose one accessible edge to every target with b_q>0 simultaneously, then extend the tree by flooding the remaining vertices. In the compressed tree these targets have disjoint subtrees since each attaches to the already fixed portion. Each subtree contains a leaf. Therefore

    #{q in S : b_q>0} ≤ 2L.                                     (4)

## Removing high multiplicities

Start with any target set as above. Whenever some b_q≥2, remove that q from S and recompute reachability. At every such step all b_q parent choices are available independently of earlier choices. The new reachable set depends only on the removed target, not its chosen parent. Give all newly reachable nontargets parents in fixed discovery order. Any remaining choices can be completed by reachability from 2. Thus ∏ b_q over removed targets is at most Δ, exactly as in [Trees](Trees.md). There are at most L removed targets. At stopping, all b_q≤1. Equations (3) and (4) bound the remaining number by 1+2LY, proving (1).

## Distinct supplier populations

Assign distinct simple direct suppliers to targets, assigning any one supplier to at most one target it pays. Write M_q for the assigned count. Then

    ∏ max(1,M_q/(1+Y)) ≤ Δ.                                    (5)

In fact for any nonempty subset S of the targets, at most ∑ b_q assigned suppliers for S belong to R. Those in B are outside S because they are simple. Hence ∑ M_q ≤ ∑ b_q+|B|−|S| < (1+Y)∑ b_q. Start with the subset M_q>1+Y. Some target has b_q≥M_q/(1+Y). Remove such a target and repeat, using the same product-of-choices argument. This proves (5) without assuming that deleting a target preserves an individual supplier count inside R. The original assignment is fixed throughout.

## A uniform abundance tail

For targets in [P,2P) with P≥3 take U=2P. Delete their full powers and every simple vertex with a path of simple vertices to such a target, stopping the path at the first repeated base. Assign each direct simple supplier to one target in this band that it pays. Its entire chain of simple ancestors is then covered. Multiple counting of an ancestor only increases the upper estimate.

A supplier to q has the form 2m q−1. Following unique simple parents upwards at least doubles the previous prime minus one, so that path costs at most 1/(m q−1) in log abundance. Distinct starts for q use distinct m. Their total is at most H_(M_q)/(P−1) with H_0=0 and H_j the harmonic sum.

Use the removal order above, splitting the targets into the removed set and those remaining at stopping. There are at most L removed targets. By (5) their total harmonic sum is at most

    L(1+log(1+Y)) + log Δ ≤ L(2+Y),

where unmarked logs are natural. Their own powers contribute at most L/(P−1). For the targets left at stopping, count one unit per supplier and one per target. The assigned suppliers in R number at most 2L, and those in B together with the targets number at most |B|<1+2LY. Thus the log abundance of all deleted rows in this band is at most

    (6+3Y)L/(P−1).

Sum over the bands starting at P,2P,4P,…, using 1/(2^j P−1)≤3/(2·2^j P). The log abundance of all such rows with target ≥P is at most

    (27+9 log₂(2P)) L/P.                                       (6)

## Least base

Take P=p. A shortest path to the first nonunit repeated base gives 2^a+1≥p, so the binary row costs at most 1/(p−1). The retained odd rows form a pure simple forest or a simple forest with the closed pair and at most one payment to 3. By [Anchor](Anchor.md) their abundance is below 2(1−1/(4·10^10)). Hence

    1/(4·10^10) < (30+9 log₂(2p)) L/p.

The right hand side decreases with p≥3. At x=10^14 L log₂(2L), writing t=log₂(2L)≥1 gives log₂(2x)≤49t, and the bound is at most 471/10^14. This proves (2).

The argument leaves Δ unbounded. It controls the number and abundance of small-target paths through L, but a large population of simple rows paying small repeated bases can still occur in the estimates.

## The total number of crossing copies

There is a sharper version of (4). In the loopless compressed graph without the terminal pair, let R be **any** set containing the source and internally reachable from it. Let b_i be the positive numbers of copies from R to each outside recipient. Let s count the b_i equal to one. Then

    Δ ≥ (∏ b_i) 3^floor(s/2) 2^(s mod 2) ≥ ∑ b_i.                (7)

Fix a tree on R and take all these recipients simultaneously with parents in R. Complete the tree by a fixed exploration starting from the enlarged set. The choices of the b_i incoming edges do not affect that exploration or the resulting subtrees outside R. For each of the s single-copy entries mark one leaf of its subtree. None of those leaves is a multiple-copy entry. Thus their parent switches are disjoint from the initial choices.

As before the only cycles possible are disjoint cycles of marked leaves choosing their alternative parents. A cycle of length d≥2 allows 2^d−1 choices. Each uncycled leaf has two. Compared with 2^s the fraction retained is at least (3/4)^floor(s/2), giving the first inequality. For the second, the product of factors ≥2 dominates their sum if there is at least one such factor. The leaf multiplier is at least s+1, by induction in steps of two. This also handles the case of only single-copy entries.

In particular, for the full graph cut used in (3), ∑ b_q≤Δ. This need not hold on an arbitrary cut of the full graph with simple targets. The restriction to repeated targets outside the pair is essential to the proof of (7).

## Counting all small prime bases

Let U≥3 and J=floor(log₂(U+1)). Every odd prime ≤U has one of the following descriptions.

* It belongs to B in (3) for the set S of all nonunit repeated bases ≤U. The number of such rows is below 1+Δ log₂ U by (7). When S is empty use B empty.
* It is simple in R and leads through simple rows to a nonunit repeated base. That base is smaller than the starting prime, hence in S. The final direct simple supplier is in R. There are at most Δ such supplier edges and at most J simple rows ≤U on any of their ascending ancestry chains, since each step at least doubles the prime minus one.
* It is the repeated 3 of the pair or simple and leads to that 3 through simple rows. There are at most two final simple suppliers to the pair, giving at most 1+2J such bases.
* It is simple with no repeated descendant. Pick any terminal descendant. This terminal is 2^j−1 for a prime j≤J. There are at most π(J) such terminals and each has at most J simple ancestors including itself up to U.

Thus the number of odd prime bases at most U is below

    2 + Δ log₂ U + (Δ+2+π(J)) J.                              (8)

At fixed determinant this is O((log U)²/log log U), even with no bound on exponents. For reciprocal mass the same counting gives a stronger tail. For simple rows ≥U leading to repeated targets <U there are at most Δ+2 paths from direct suppliers in R and at most 1+Δ log₂ U rows in B. Each path above U costs at most 2/(U−1). For pure simple paths with a terminal below U use at most π(J) paths. The paths from terminals ≥U contribute at most 8/U by geometric summation. Include the pair at cost at most 1/U when its power qualifies. Combining with (6), the **log abundance from all odd full powers ≥U** is

    O(Δ log U / U).

Here a repeated base below U whose power is above U is counted in B or in the pair. For Δ=1 use the pair and pure counts alone. This argument gives a uniform tail whenever Δ=o(U/log U).

## A local exponent bound without a radical estimate

For any odd base q, let b count copies coming from suppliers reachable from 2 without passing through q. This equals the number of incoming copies that can be used as the parent of q in some rooted tree. Necessity follows by following parents back to 2. Sufficiency follows by extending a path to the supplier. Hence 1≤b≤Δ, even for simple targets or the closed pair.

Forbid q alone. The complementary region B is exactly the set of vertices every path to which passes through q, including q itself. Its input is q^b. Its cost c satisfies 2^c<2q^b. With outgoing product V the abundance is exactly 2^c V/q^b. Apply the [sorted prefix bound](Level.md) to obtain

    ∏_{i in B} X_i ≤ (4c q^b)^(2^c−1).

Consequently f_q < 2 q^b (b + log_q(4c)). This local estimate requires neither fixed Δ nor a bound on the number of other bases. In particular unbounded exponent at a fixed q forces unboundedly many usable parent copies, regardless of how much internal feedback is present.

## Checks

[frontier_check.py](frontier_check.py) enumerates all reachable loopless labelled compressed multigraphs through four nonsource vertices with indegrees two or three, checking (7) for every internally reachable source set by comparing its lower bound against the exact determinant. It separately checks the local inequality for every odd base in the five examples. See the [integer output](frontier_check.log). These are finite checks. The general counting and gap deductions are paper arguments.

[Frontier.lean](Frontier.lean) checks the numerical leaf multiplier, conversion to the crossing sum and an integer averaging step. The [axiom report](Frontier.log) is reproduced by `bash check.sh Frontier`. These lemmas assume the input inequalities and do not formalise the graph argument. [SupplierProduct](SupplierProduct.md) removes the disjoint-assignment condition for weighted supplier counts.
