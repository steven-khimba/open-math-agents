# A bounded repeated core for every fixed prime determinant

Let Δ be the determinant of the odd physical matrix T from [Pool](Pool.md), without column reduction. Call a strongly connected component nonunit if its principal block has determinant δ>1. The [determinant-one argument](UniqueComponent.md) leaves just simple singletons and the closed pair 9,5 outside these components.

**Paper result.** Whenever Δ>1 the smallest base p in any nonunit component satisfies

    p < 10^14 Δ log(2Δ).                                           (1)

Here p is the minimum over the union of the nonunit components. For **each fixed prime Δ** the possible repeated odd cores and binary transfer products form effectively finite sets. This does not bound the binary exponent at a fixed transfer.

## Two bounds for a single component

Fix a nonunit component S and let r be its least base. Then r is repeated. Indeed a simple singleton has determinant one, and in a larger component a simple least base could not have an internal successor, since its odd targets are smaller.

There are at most δ incoming copies from outside S, counting each prime with multiplicity. In the block tree expansion each such edge can start a tree using only that exterior edge, since S is strongly connected. This gives distinct trees.

Let C_S be the total 2-adic cost of the rows in S. Then

    |S| ≤ C_S ≤ δ z_r ≤ δ log r / log(3/2).                       (2)

The principal inverse is nonnegative, with every entry positive by strong connectivity and therefore at least 1/δ by the adjugate formula. The restricted equation for z has right hand side c plus nonnegative exit contributions, proving the middle inequality. For the last bound apply [the threshold inequality](Level.md) at w_r. Since each odd log abundance is at most log(4/3), we get w_r ≤ log(4/3)/log(3/2), which gives the displayed result.

## Removing the nonunit components and their ancestors

Remove every nonunit component and every odd vertex leading to one. The additional removed rows are simple because the pair 9,5 has no odd exits. Every such simple row lies on an ascending chain starting from a simple supplier into a nonunit component and following unique suppliers back until the binary row or another nonunit component is encountered.

For S each starting supplier x is at least 2r−1. Its chain is bounded below at position j by 1+2^j(x−1), so the total log abundance along it is ≤2/(x−1)≤1/(r−1). There are at most δ starts into S. Overlap only increases this upper estimate. Together with (2) this gives an upper bound for the removed log abundance of

    ∑_S δ (log r / (r log(3/2)) + 1/(r−1)) ≤ 4 Δ log p / p.       (3)

Here r≥3, log r/r decreases, and the sum of integers δ≥2 is at most their product Δ.

The remaining odd set is closed. Without the pair it is a pure forest, with abundance below 2−1/(2·10^10) by the [existing gap proof](../research/erdos1052/erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests) and [replay](pure_replay.log). With the pair, its abundance is below 2(1−10⁻⁶) by the next paragraph. Either way the removed rows and the binary row together supply more than 1/(4·10^10) in log abundance.

## Gap for the pair without any seed hypothesis

The pair contributes (10/9)(6/5)=4/3. Its 5 is already supplied and its 3 can receive at most one more copy. Therefore the residual simple forest has abundance less than 3/2. [pair_gap.py](pair_gap.py) enumerates its prefixes, independently of any binary seed. It uses the existing small-core candidate generator with 3 and 5 unavailable and a budget of one copy of 3. At a prefix of weight A, with b visible roots and d unused copies of 3, put T=(3/2)(1−10⁻⁶). The check requires A<T. Set

    H=⌊(2b+8+2d)/(1−A/T)⌋+1.

If there is no further row ≤H, every path above H starts at a supplier to a visible root, a row spending a copy of 3, or a new Mersenne terminal. The first two classes contribute at most (2b+2d)/H in log abundance. The Mersenne class contributes at most 8/H by summing 4/2^j over 2^j>H+1. Thus the product stays below T. Otherwise the least next prime is one less than a power of two times a subset product of roots times an allowed power of 3. Enumerate these through H, ignoring prefixes of weight ≥3/2. The [run](pair_gap.log) exhausted 66 states with H≤798. No primality false negatives are needed beyond this range.

## Bounding p and all downstream rows

For a=v₂(n)≥38, the binary row contributes at most 2⁻³⁸. By (3), 4Δ log p/p > 2·10⁻¹¹. At x=10^14 Δ log(2Δ) we have log x ≤ 26 log(2Δ) for Δ≥2, so 4Δ log x/x ≤104·10⁻¹⁴. This proves (1). For smaller a, a shortest path from 2 to the first nonunit component uses only simple intermediate rows, so p≤2^a+1, also sufficient.

Let J be the entire forward closure of p. By the same inverse argument on the full T, all entries of the p row of T⁻¹ indexed by J are ≥1/Δ. Hence its total cost C is at most Δ log p/log(3/2). Its input I satisfies I<2^C by closure. It has at most C rows. The [sorted prefix argument](Level.md) therefore bounds the product of all powers in J by

    (4C·2^C)^(2^C−1).

For prime Δ there is just one nonunit component, so J contains all repeated powers except possibly the fixed 9. There are finitely many choices for the repeated part. The complete simple forest below each repeated power is determined by factoring successors and stopping at repeated bases. Thus the product D of contributions to repeated bases from the binary group is also determined by the remaining incoming valuations. The number of prime factors of D with multiplicity is at most Δ+1 by the incoming-copy bound and the possible extra pair.

For example, (1) and the cost bound give C≤166 for Δ=2 and C≤251 for Δ=3 (using natural logs). These are bounds on the closure of p only. The binary simple forest above this closure may be unbounded. The [fixed-transfer dichotomy](../research/erdos1052/erdos1052-fixed-transfer-dichotomy.md) describes the surviving difficulty.

## Scope of verification

The classification of unit components and the gap arguments are paper proofs with arithmetic certificates. [Anchor.lean](Anchor.lean) isolates the sum versus product bound and cost summation. The full finiteness assertion for unitary perfect numbers remains open.
