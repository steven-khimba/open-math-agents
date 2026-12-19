# A uniform reciprocal bound for parts of the successor graph

For any fixed δ in (0,1), consider an odd full prime power X in a unitary perfect n. Start at X and follow any number of **whole** payments. A whole payment means that a single successor supplies the entire power of its odd target in n. Stop wherever desired, retaining a finite rooted tree. Multiply all the odd factors of its successors left over after removing the tree edges, counting multiplicities. Call this product L.

**Result.** Uniformly in n, the sum of 1/X over X ≥ 2^H admitting such a tree with L ≤ X^(1−δ) is Oδ(2^(−cδ H)) for some cδ > 0. No bound on the size of n, the exponents or the tree is needed. The tree containing just the root is allowed.

This is a paper proof. [Lean](Unique.lean) handles the logarithmic equations, comparison and uniqueness. [Exact tests](coding.py) exercise the counting setup, including fractional payments and cycles. The argument is elementary and independent of the effective abc input in [the earlier bound](README.md).

## Counting with fractional payments

Use the [product identity](lean-base/Core.lean) and write Xᵢ = i^fᵢ for full powers in n. Take m odd vertices S, each reachable inside S from a designated root r. For i in S write

    Xᵢ + 1 = 2^tᵢ Cᵢ ∏_{j in S} j^aᵢⱼ,     Mᵢⱼ = aᵢⱼ / fⱼ,

where tᵢ ≥ 1 and Cᵢ is the remaining odd part supported outside S. Each column sums to at most one by the product identity. Let dⱼ be its least common denominator, D = ∏ dⱼ and L = ∏ Cᵢ. Use h ≥ 1 with 2^h ≤ Xᵣ < 2^(h+1).

For integer B ≥ 1, real b ≥ 0 and ε > 0, the number of **distinct possible root values across all n** with these h,m and D ≤ B, L ≤ 2^b is at most

    [8 B² (1+1/ε)]^m binom(B(h+2),m) 2^((1+ε)b).             (1)

1. The data M,t,C determine all the Xᵢ. With natural logs xᵢ = log Xᵢ the equations are
   g(xᵢ) = log(2^(tᵢ−1) Cᵢ) + ∑ Mᵢⱼ xⱼ for g(x)=log((exp x+1)/2).
   For c>1 and x>0 strict convexity of z ↦ z^c at exp x and 1 gives g(cx)>c g(x). Given two positive solutions x,y, if max xᵢ/yᵢ = c>1, at a maximiser the nonnegative right side is at most c times that for y, a contradiction. Interchange x,y.
2. Choose a rooted spanning out-tree, order its children and label by preorder. Balanced parentheses encode the shape in 2m bits. There are at most B^m denominator tuples. For each nonroot column j subtract one from its parent entry in dⱼM. The remaining nonnegative integers sum to at most dⱼ−1, giving at most dⱼ^m lists. The root column has at most (dᵣ+1)^m lists. Thus shape and matrix cost at most 8^m B^(2m) choices.
3. Put wᵣ=1 and wⱼ=wᵢ Mᵢⱼ along each tree edge i→j. Then 1/B ≤ wᵢ ≤ 1 since a path visits each target at most once. Take base-two logs of the factorizations, multiply by wᵢ and sum. Drop all off-tree terms on the right before cancelling the nonroot logarithms. This gives

       ∑ wᵢ(tᵢ+log₂ Cᵢ) ≤ log₂ Xᵣ + ∑ wᵢ log₂(1+1/Xᵢ) < h+2.

   The last bound uses ∏(1+1/Xᵢ)<2 on any odd subset. Thus the positive tᵢ sum to at most B(h+2). Their partial sums give the binomial factor in (1).
4. Sum (2^b/∏ Cᵢ)^(1+ε) over all positive integer tuples. Each admissible tuple contributes at least one and ∑ k^(−1−ε) ≤ 1+1/ε by integration. This proves (1).

For example, with B and m bounded and L=1 the number of possible roots **in one band** is O_{B,m}(h^m). A more flexible consequence uses B the next power of two ≥ D, allowing B=1. The roots with m ≤ h and

    (1+ε)log₂ L + m log₂(72(1+1/ε) B³ h/m) ≤ (1−δ)h

have total reciprocal sum O(h² 2^(−δh)) in the band, even across all n counting each value once. Indeed binom(N,m) ≤ (eN/m)^m and h+2 ≤ 3h. For each m,B use the largest allowed log₂ L as b in (1). There are O(h²) pairs since log₂ B ≤ h.

## Removing the tree size restriction for whole payments

A whole edge i→j gives Xᵢ ≥ 2Xⱼ−1 ≥ (5/3)Xⱼ. Every target has at most one whole parent globally. A tree of whole payments has D=1, since only its root could receive any additional internal payment, and all its descendants have smaller powers than the root. Conversely D=1 forces the spanning edges to be whole.

For m ≤ αh take B=1, ε=δ/4 and b=(1−δ)(h+1) in (1). Choose 0<α<1 so α log₂(72(1+1/ε)/α) ≤ δ/4. The left side is increasing on (0,1). Summing over these m and dividing by 2^h gives Oδ(h 2^(−δh/2)).

For m>αh choose one qualifying tree per root and one leaf v per tree. Multiply the successor factorizations for all vertices except v. All nonroot powers occur on the right. Cancelling and using the odd abundance bound gives

    2 Xᵣ > 2^(m−1) Xᵥ.

All roots charged to v lie on its unique chain of whole ancestors. Starting with the smallest charged power, the reciprocal sum is at most 5/2 times its reciprocal, hence at most 10·2^(−αh)/Xᵥ. Sum over leaves using ∑ 1/Xᵥ < 1 by expanding the odd product. Summing both estimates over h ≥ H proves the result.

## What remains

Take the maximal whole tree at each root. Its boundary consists entirely of partial payments to primes with exponent at least two. The result localises any nonvanishing reciprocal mass at growing heights to roots where that boundary product exceeds X^(1−δ) for every fixed δ, in the sense that the complementary mass tends uniformly to zero. This does not control how often many different successors pay into the same repeated prime. It also leaves open an infinite limiting collection of fixed powers. Neither issue is settled by (1).

## A large split prime from the shifted-prime method in #1003

The [#1003 shifted_prime_weight proof](https://github.com/lefttosolve2/open-math-agents/blob/c8f0c13590b76206e55405f7cc6cb0f58766b4e8/proofs/Erdos1003.erdos_1003.variants.eps87.lean#L416-L490) uses a lower exponent on a smooth Euler product for the large shifted terms. Its statement concerns p−1. Here the shift is +1 and we can drop primality for the smooth-number count. This gives a second uniform bound independent of (1).

Fix A>0. For sufficiently large integer h define

    y = exp(h / (K log h)),     K = 4(A+2+6e)/log 2

with natural logs. In the band [2^h,2^(h+1)), apart from roots of total reciprocal weight O_A(h^(−A−2)) in each n, **every whole-tree leaf V has an odd prime q>y dividing V+1, supplied only partially by V**. Here we use the maximal whole tree. Thus q has exponent at least two in n and at least one other supplier, possibly the binary row.

To prove this, choose one offending leaf per exceptional root. Roots assigned to each leaf form a chain, so pay at most 5/2 times the reciprocal of the smallest assigned root. Leaves V < 2^(h/2) therefore cost at most (5/2)2^(−h/2) in total. For larger offending leaves, V+1 is y-smooth, and distinct leaves have distinct successors. With s = 1−1/log y ≥ 3/4, their reciprocal sum is at most

    2 exp(−h log 2 / (2 log y)) ∏_{p≤y} (1−p^(−s))^(−1).

Indeed 1/V ≤ 2/(V+1), then lower the exponent from 1 to s. The log of the product is at most 3 ∑ p^(−s) ≤ 3e ∑ 1/p, with primes restricted to p≤y. For u=1+1/log y we have ∑ 1/p ≤ e log ζ(u) ≤ e log(1+log y), by the Euler product and integral comparison. Thus the product is ≤ (1+log y)^(3e²). Since K log 2 / 2 = 2(A+2+6e) > A+2+3e², the claim follows after the chain factor.

Even the large witness can be required to occur **exactly once in V+1**, with the same error. For large V ≤ 2^(h+1), the sum of 1/V for which q² divides V+1 for any q>y is at most

    2 (1+log(2^(h+1)+1)) ∑_{k>y} 1/k² = O(h/y).

Use V+1=k²d and sum 1/d. The [MO 233199 finite tail lemma](https://wiki.lefttosolve.com/api/decl/2127199) supplies the corresponding finite inverse-square estimate. Consequently a large partially supplied prime with a single copy in the leaf successor is necessary outside a summable exceptional set. This leaves its other suppliers unconstrained.

The [search manifest](search.json) records the returned declaration IDs from ten additional [wiki searches](https://wiki.lefttosolve.com/agents.txt) (the key recip denotes reciprocal sum, other keys are URL encoded). These are ranked samples. The two adaptations above are paper arguments, with no claim of priority.
