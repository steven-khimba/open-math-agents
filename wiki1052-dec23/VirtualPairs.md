# The odd part of a seed exponent cannot by itself obstruct a matching

Use the hypotheses and binary logarithms of [LayerRadicals](LayerRadicals.md), including its external rational abc input. Thus a=v₂(n) grows, h=Ω(oddpart(a)) counts odd factors with multiplicity, log a=O(h) and the number m of odd prime divisors is O(h). For each odd prime p of n put

    e_p=v_p(n),      d_p=2^v₂(e_p),       u_p=e_p/d_p.

Fix 0<δ<1. Consider the bipartite graph from odd suppliers p to odd recipients r with log r≥a^(1−δ) and at least two suppliers (including 2 if applicable). Draw an edge if r divides p^e_p+1. A matching uses different suppliers and different recipients.

**First conclusion.** If the d_p for p dividing 2^a+1 are bounded, there is a matching of size ≫ h. The odd factors u_p may be arbitrarily large. This includes the case where every seed exponent is odd.

**Structure of a possible exception.** Suppose instead that the maximum matching is o(h). After passage to a subsequence one can select ≫ h seed primes p_i, one per distinct layer of scale A_i, such that

    c A_i ≤ log p_i ≤ 2A_i,     min_i d_{p_i} → ∞,     H_i=d_{p_i} log p_i,

with c>0 fixed. There are ≫ h distinct pairs from these primes to **simple** primes r_i of n with

    log r_i ≫ H_i,     ord_{r_i}(p_i)=2d_{p_i},     r_i≡1 mod 2d_{p_i}.

In fact for each fixed η>0, all but o(h) of the selected primes have simple odd prime factors of p_i^d_{p_i}+1 whose log sum exceeds (1−η)H_i. Yet the H_i of all but o(h) selected primes occupy only o(h) dyadic intervals [2^j,2^(j+1)). These statements impose restrictions on a sequence, not a proof of its impossibility.

## Trimming the root and retaining actual payments

Use ε, E, Q, the selected parents, layer factors F, scales A, and good layers of LayerRadicals. There are at least γh good layers for fixed γ>0, each with at most B new primes and tree vertices combined. Use the same disjoint trees as there. A prime in Q has at least two suppliers.

For each Q root p replace the root by p^d_p. This uses the [odd-multiple sublayer idea](../uniform1052/Terminal.md), with an adjustment for nonsimple children. Keep only direct selected children v dividing p^d_p+1, with their original subtrees. Use the v-part of p^d_p+1 as payment on this first edge. The odd quotient of p^e_p+1 by p^d_p+1 is integral. By lifting the exponent the omitted v-part is exactly v^v_v(u_p), so the total additional log input cost on retained edges at this root is ≤log u_p. The virtual binary valuation is at most the actual one. The new odd outputs all divide actual outputs.

Here log e_p=O(log a) uniformly. Indeed for any nonempty suffix of odd powers sorted increasingly, with integer incoming product I, its abundance is L/I>1 for an integer L, by cancellation. If its smallest power is X, then 1/I≤L/I−1≤2m/X, hence X≤2mI. Deleting that row increases I by a factor at most X+1, and initially I=2^a+1. Iteration gives log I≤2^m(a+1+log(2m+1)), proving the assertion. Thus all extra input charges over the roots have sum O(m log a)=o(A).

The bounded-tree result of [SeedSuppliers](SeedSuppliers.md) applies to these trimmed trees. Its polynomial proof needs at the root only a power of p and its actual successor identity for that power, the bound T≤a+1 for the binary cost, and the bound 1<abundance<2 to within an absolute factor. Here the abundance is at most 2(1+1/p)≤3 by dropping the original root and using unitary perfection on the other rows. In its inequality log |G(1)|>T−1 one uses T−2 instead. This changes no asymptotic comparison. Consequently any such tree rooted at log p≥c A has odd output to Q of log size ≫ A. The original outside-Q root trees have the same property.

## A bounded dyadic part suffices

For fixed K≥1 run the weighted proof of LayerRadicals with the following changes. For a new Q root of seed valuation f=v_p(F) use the trimmed tree with weight 1/d_p if d_p≤K and f=1, and weight zero otherwise. Outside-Q trees keep weight 1. The factor K! clears the weights. At each positive-weight Q root the weighted denominator cancels exactly one copy in F. At nonroots the total extra input error is o(A) by the preceding calculation. The weighted products have log height O_K(A) and all their factors come from rows of log height O_K(A), since the first power is p^d_p and all further steps add at most E+log u_p to the parent height. A positive root of log comparable with A has seed valuation one eventually by abc.

It follows that for each fixed K, in every sufficiently large good layer the union of

* Q primes paid by positive-weight vertices, and
* new Q primes of weight zero

has sum of prime logs ≥b_K A for some b_K>0. To check the argument, if this sum were o(A), delete the factors for rows of log height o(A) after taking a subsequence on which the bounded list of normalised heights converges. The reduced ratio, including Λ^(−K!) as in LayerRadicals, has log radical o(A), log height O_K(A) and differs from 1 by at most 2^(−bA) for fixed b>0. The abc gap forces equality. But some new prime has log ≥A/(2B). It either contributes uncancelled seed weight, or its tree sends ≫ A bits to Q at weight ≥1/K. Thus the original Q valuations cannot all disappear on deleting terms of total log height o(A). The exceptional prime in F contributes only O(log a). Every prime counted in the union has log ≤C_K A by the same height bound.

By summing the geometric series over A as in LayerRadicals, the fixed-K alternative there now has d_p>K in place of e_p>K. Indeed primes of log ≥τ A from the second class have f=1 eventually. This proves the first conclusion.

## Selecting roots with genuinely growing dyadic parts

Assume a matching of maximum size o(h). Its endpoints give sets S of suppliers and T of targets, each of size o(h), covering every edge by maximality. Remove layers whose trees contain any member of S, costing o(h) layers. For each fixed K the first class in the union above has total normalised log sum o(h) over the remaining layers. Primes below the graph threshold cost at most m a^(1−δ)/A=o(1) per layer. For the others sum log r/A over layers with log r≤C_K A, at most 3C_K/2 per r in T. Hence all but o(h) good layers have a new Q root with

    d_p>K,       log p≥c_K A,

where c_K>0 is fixed, using the bound B on root count.

The dependence of c_K on K cannot simply be dropped. Start with K₀=1. If for c=c_{K₀} there are a fixed positive fraction of h such layers for arbitrarily large cutoffs along a subsequence, diagonalise, obtaining the asserted selection. Otherwise choose a fixed K₁>K₀ so that eventually fewer than γh/(4B+4) layers have a root of log ≥c_{K₀} A and d_p>K₁. Thus almost all good layers, with those exceptions, have a root with K₀<d_p≤K₁. Repeat using c_{K₁} and so on. If selection never succeeds then after B+1 steps some good layer has roots in B+1 disjoint intervals, impossible. This proves the selection, deleting the o(h) layers meeting S as before.

## Controlling repeated use of a direct factor

Write d_i=d_{p_i}. For an odd prime r dividing p_i^d_i+1 let y=log r. Its order for p_i is exactly 2d_i since d_i is a power of two. We prove uniformly in r that

    Σ_{i:r | p_i^d_i+1} y/H_i = O_c(1),
    Σ_{i:r | p_i^d_i+1, y<τH_i} y/H_i = O_c(τ log(2/τ))            (2)

for 0<τ≤1/2. Here y≤H_i since the odd part is smaller than p_i^d_i.

In a bin 2^j y≤H_i<2^(j+1)y, j≥0, there is at most one index with d_i>2^(2j+10). Otherwise choose two, with d_i≥d_k. Modulo r the numbers p_i^(d_i/d_k) and p_k both have order 2d_k and their products lie among the at most 2d_k roots of X^(2d_k)=1. With L=floor(√(2d_k)), the (L+1)² products with both exponents from 0 to L collide. As integers the two products are distinct by unique factorisation. Their nonzero difference gives

    y ≤ L(H_i+H_k)/d_k < 2^(j+2)y √(2/d_k),

impossible. The other indices have d_i≤2^(2j+10), so their A_i lie between 2^j y/(2·2^(2j+10)) and 2^(j+1)y/c. Since successive A_i differ by factors of at least three, there are O_c(j+1) such indices. Summing (j+1)2^(−j) proves (2), including its tail.

Now abc on p_i^d_i+1 gives log rad(p_i^d_i+1)≥(1−o(1))H_i uniformly because log p_i/H_i tends uniformly to zero. Every odd factor occurs in n. Shared factors below the graph threshold have log sum o(H_i) per index, and the others lie in T, so (2) bounds their aggregate normalised log sum by o(h). Any one-supplier factor occurring repeatedly either contributes to the radical defect of p_i^d_i+1, which is o(H_i), or divides u_{p_i} by lifting, costing O(log a) bits. Hence almost all the radical weight is on simple primes as claimed.

Summing the tail in (2) over at most m primes and choosing a sufficiently small fixed τ gives ≫ h indices with a simple factor of log ≥τH_i. These factors are automatically distinct by unique supply. Their order gives the asserted congruence, and each has v₂(r+1)=1 eventually.

## Concentration of the virtual heights

For each selected root, consider its trimmed tree even though its dyadic part now grows. The sum of logs of distinct Q primes paid by the tree is ≫ H_i. Otherwise its full abundance has log radical o(H_i) by cancellation. Indeed internal payments cancel, the root prime costs H_i/d_i, other inputs and unused outside-Q payments cost O(mE+m log a), and the binary part contributes at most one bit to the log radical. All row heights are O(H_i) and there are at most B rows. Pass to limits of heights divided by H_i and delete the rows of limiting height zero. The remaining product still includes the root, so is strictly greater than 1. It is within 2^(−bH_i) of 1 for some fixed b>0, with log height O(H_i) and log radical o(H_i), contradicting abc as above.

All these paid primes have log ≤2H_i eventually by the tree height bound. Below the graph threshold their total log is o(H_i). The rest belong to T. Take one index per occupied dyadic interval of H_i. For any r in T the sum of log r/H_i over these representatives with log r≤2H_i is bounded by an absolute geometric series. Summing in the other order proves that only O(|T|)=o(h) intervals are occupied.

This leaves a possible configuration with many simple successors at comparable heights feeding a smaller set of shared primes. The direct-factor order argument does not automatically pass through a second successor.

## Verification

[Lean](VirtualPairs.lean) checks divisibility for odd quotients, the two real inequalities converting a product collision to a restriction on the smaller dyadic part, and the geometric tail identity ([axioms](VirtualPairs.log)). The [integer controls](check_virtual_pairs.py) use 1,260 synthetic root powers and 1,839 pairs with an actual shared odd prime. They check lifting and construct the product collisions, including 800 pairs of unequal dyadic parts ([counts](virtual_pairs.log)). These are local arithmetic checks. The matching theorem, subsequence argument and concentration conclusion are written proofs, conditional on the same external [rational abc theorem](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L461-L467) as LayerRadicals. That external proof has not been rebuilt here.
