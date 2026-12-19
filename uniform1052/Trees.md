# Many choices even when suppliers lie behind their recipients

Use the full odd matrix T and graph of [Pool](Pool.md) with vertex 2 as root. Put Δ=det T. Each copy of an odd prime received from a supplier is a separate directed edge. Then Δ counts rooted spanning trees directed out of 2. Indeed the column for q sums vectors e_q−e_p over incoming edges from p, with e₂=0. A cyclic selection contributes zero by dependence and every acyclic selection contributes one by triangularity. This is the [packet determinant argument](../research/erdos1052/erdos1052-physical-packet-forest-budget.md) on uncompressed rows. Every vertex is reachable from 2, since a nonempty unreachable set would have no external input and violate the [cut identity](Cuts.md).

**Claim.** Let J consist of k odd target primes ≤U. Suppose every target has at least M distinct odd supplier rows. Supplier sets may coincide, overlap, or be disjoint. Then

    Δ ≥ (M/(1+k log₂ U))^k.

### Reaching the targets one at a time

Keep the remaining nonempty target set S forbidden. Reach all possible vertices R from 2 without entering S. Give the reached vertices fixed parents in discovery order, keeping all previous parent choices. Write B for the complementary set and b_q for the number of edges from R to q in S. Every edge entering B lands in S by maximality of reach. With b=max b_q, the incoming product of B is at most U^(b |S|). The cut identity gives

    2^|B| ≤ 2^cost(B) < 2 U^(b |S|).

In fact |B| < 1+b |S| log₂ U. For any one q in S, at most b of its distinct suppliers are reached. At least M−b are in B and q itself cannot be its own supplier. Thus |B| ≥ 1+M−b. Combining gives b > M/(1+|S| log₂ U).

Take a maximising q, add it with any one of these b incoming edges and remove it from S. Flood all newly accessible nontargets in a fixed order. The reached set is independent of which copy was chosen. Every sequence of choices therefore extends to a different rooted tree, giving the product bound and proving the claim. In particular no independence assumption on incoming edges inside cycles is needed.

### Consequence for the supplier bands

Write X=2^h, L=log h, Y=exp(h/L^10), U=exp(h/L). If the [retained set](Suppliers.md) in this band is nonempty, choose one retained row and one of its medium factors r. The prime replacements in item 4 give more than Y/(2h⁴) distinct primes r′≤2U. Each is a target of a retained row, so item 3 gives at least X/(2U h⁴) distinct odd suppliers per target. Apply the claim with k equal to their count. Since k≤2U and log U=o(h), the logarithm of each choice bound is at least (log 2)h/2 for sufficiently large h. Hence

    log Δ ≥ (log 2) Y/(4h³).

The proof uses the full determinant, without cancelling column gcds. It controls the size of the graph needed for concentration. A large determinant is compatible with small reduced rational denominators. In particular this gives no upper bound for Δ.

A useful direction of comparison is Δ≤∏ f_q by counting all choices. Thus ∑_{q odd} log f_q ≥ (log 2)Y/(4h³) on surviving bands. The latter inequality alone also follows qualitatively from the large supplier counts. The additional information is that exponentially many choices survive the global acyclicity constraint.

### Checks

[Replay](trees_check.py) checks the reachable sets, incoming products and greedy product against exact determinants for every nonempty target set where each target has an odd supplier on the five examples. [Results](trees_check.log) include 249 multi-target sets. The proof for arbitrary overlaps remains a paper argument.
