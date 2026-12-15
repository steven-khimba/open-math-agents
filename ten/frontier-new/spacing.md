# A two-thirds bound for closed runs

This strengthens the [linear reduction](linear.md) for a run of closed cuts starting at s₀ with all defects at most M. With the same prior inputs, including constant-form abc, its cost satisfies

    Δ = O(√(s₀ log(2M)) + M^(2/3)).

In particular for increasing full powers the maximum defect in just the final closed suffix must be Ω(a^(3/2)). In that order the final switch from an open cut to a closed one cannot use a simple prime since it would need to divide a smaller odd row plus one. Thus s₀=O(log(2M)) by the earlier repeated-closing estimate, or by the first row if there is no switch. This does not guarantee small defects in the increasing order.

## Physical words

Use the [earlier spectrum certificate](../../research/erdos1052/erdos1052-three-terminal-abundance-spectrum.md), whose integer recurrence is replayed in [spectrum.log](spectrum.log). Write b=8/25. A constant-R chain of primes above 13, with p' = 2^v p−1, encodes each step by v−1 zeros and a one. At every bit the residue x modulo 15015 becomes 2x minus the bit. A one is allowed only if its new residue is a unit. The certificate bounds length-256 words from every starting residue by W with W^25 < 2^(8·256). Splitting into such blocks and a remainder and summing over the fixed 15015 initial residues gives O(2^(bL)) admissible L-bit words. Consecutive physical primes strictly increase, so at most a constant number of starting rows must be discarded for the prime cutoff and first transition.

On a distinct-state traversal in (0,R], the binary expansion of d/R has precisely these prefixes by the [binary identity](entropy.md). Count positions with L future bits available, charging at most L final starting positions separately. This does not assume that virtual primes exist. With L=ceil(log₂ R)+1 the separation is sufficient to bound the number of states by O(R^b+log(2R)). For transient excess above R discard the final O(log(2M)) steps as in the linear proof. Thus over R≤4M² all transient pieces, partial cycles and any bounded number of full copies per block cost O(M^(2b) log²(2M)+log³(2M)).

## Simultaneous use of the return modulus and spacing

Take one physical traversal of a minimal cycle and the first-crossing modulus Y=2^t−1 of the linear proof. Handle R=1 directly. Let q be the least prime divisor of Y. If q does not divide R, the quotient returns to zero modulo q after t turns, so O(log(2R)) copies suffice as an upper bound. Using the physical word count on one traversal costs O(R^b log²(2R)) for those copies together.

Otherwise q divides R and q≤√(3R) by the composite or shared-prime cases of the linear proof (for t=2 and q=3 use R≥3). The return bound is at most q copies. Split the starting positions of the chosen traversal according to their cumulative bit position modulo t. Within each class any two defects are congruent modulo q. Indeed every forward step maps d to 2^v d−R, and 2^t≡1 modulo q. Distinct states in a class thus have normalised spacing at least q/R. Use L=ceil(log₂(R/q))+1 and count physical words separately in each of at most t classes. This gives O(t(R/q)^b+L+1) states. Each step costs O(log(2R)), and t≤log₂(2R). The total for the whole block of complete cycles is therefore

    O(q^(1−b) R^b log²(2R)) = O(R^(33/50) log²(2R)).

Cyclic R are at most M+2 and descend by strict divisibility between blocks. Their sum at this exponent is bounded by the geometric series. Since 2b=16/25 < 33/50 < 2/3, the logarithmic factors are absorbed. For R>4M² and for entry into the simple chain use the previous [halving estimate](../../research/erdos1052/erdos1052-h2-closed-runs-2026-12-13.md). This proves the claimed bound on Δ.

For arbitrary orders the last simple closing step can still have cost O(M). But if M=o(a^(3/2)), the closed suffix after entry costs o(a), using s₀≤a. Hence such an order in an unbounded family requires one simple prime with binary cost a−o(a). This dichotomy supplies no universal upper bound on M.

## Refinement using the four-terminal calculation

Only the unary counting lemma of the [stronger certificate](four.md) is needed here. There is no terminal hypothesis on the physical block. Discard primes through 23 and the next step. For each fixed b strictly above log₂(71/60), the polynomial in the prefix count is absorbed into O(2^(bL)). Taking b strictly between log₂(71/60) and 1/4 gives cyclic exponent (1+b)/2 strictly below 5/8 and transient exponent 2b below 1/2. All logarithms are absorbed into these strict margins. Thus the closed-run estimate improves to

    Δ = O(√(s₀ log(2M)) + M^(5/8)).

In particular, increasing orders have M=Ω(a^(8/5)) on the final closed suffix. For any order with M=o(a^(8/5)) along an unbounded sequence, the simple closing row must have cost a−o(a). This refinement requires the finite integer counting certificate as well as the earlier paper inputs.
