# How often must a group of primes share the same suppliers?

This approach borrows the independent prime divisor model from [Ford on shifted primes](https://arxiv.org/abs/2408.03803), the idea of sampling a few coordinates from [entropic independence](https://arxiv.org/abs/2106.04105), and the permutation proof of [Hoeffding's inequality for U-statistics](https://joly415.perso.math.cnrs.fr/2016-Robust%20estimation%20of%20U-statistics.pdf). We need only an upper sieve, and derive the comparison directly without assumptions on primes in large progressions.

## A necessary condition for abundance at large powers

Take a dyadic band [X,2X), h = log X, L = log h, with natural logs. Let P consist of the odd primes in this band occurring exactly once in a unitary perfect n. Set N = |P|. Call a band dense if

    N ≥ X/(h L²).

The sum of log(1+1/X_p) for full odd powers X_p ≥ T outside dense simple bands is O(1/log log T), uniformly in n. Indeed log(1+1/x) ≤ 1/x, the sparse band bounds sum by integration, and powers of exponent ≥2 cost O(1/√T) by separating bases at √T. Thus any fixed positive amount escaping to infinity requires dense bands at unbounded X.

Fix ANY set Q of primes in [L³, X^(1/L²)] with H = ∑_{q in Q} 1/q. It may depend on n and the actual supplier pattern. For the entire interval, H ∼ L by Mertens. Assume H/log L → ∞. For an ordered tuple t of distinct members put d(t) = ∏ q and

    C(t) = #{p in P : d(t) divides p+1}.

For 1 ≤ k ≤ √(H/log L) in a dense band,

    ∑_{distinct ordered k-tuples} |C(t)/N − 1/d(t)| / H^k
       ≪ k √(log L / H).                                         (1)

This holds for **arbitrary subsets of primes** satisfying the density condition. In particular take k=o(√(H/log L)). Sample k times independently with probability 1/(qH). Repetitions have probability at most k²/(L³ H). With probability tending to one the selected primes have (1+o(1))N/d(t) common suppliers. In the full interval, k can be ⌊L^0.49⌋ eventually. Since d(t) ≤ X^(k/L²), the count is X^(1−o(1)). The earlier [simultaneous deletion argument](../uniform1052/Suppliers.md) bounds counts for divisors already witnessed on retained rows. Here the primes are sampled before looking for a single common supplier.

There is also a deterministic restriction involving only the exponents e_q = v_q(n), with absent primes assigned zero. In every dense band and for 0 < ε ≤ 1,

    ∑_{L³ ≤ q ≤ X^(1/L²), q e_q < (1−ε)N} 1/q ≪ ε^(−2) log L.   (2)

Indeed choose Q to be exactly these primes. Each C(q) ≤ e_q by the unitary identity. The left side of (1) at k=1 is at least ε. When H is below a sufficiently large constant times log L the bound is immediate. The proof below works above this constant. In particular almost the entire harmonic mass of the interval must be present at exponents X^(1−o(1)). Even this necessary condition does not bound the number of such primes independently of n.

## Proof of (1)

Put r(p) = |F(p)| with F(p) = {q in Q : q divides p+1}. Take p uniformly in P. For any prescribed support S of size r ≤ R = ceil(4H), put d = ∏_{q in S}q. We have d ≤ X^o(1) since H ≤ 2L eventually. The [two-residue upper sieve](../uniform1052/Suppliers.md#a-uniform-sieve) on m = (p+1)/d gives

    Pr(F(p)=S) ≪ L² exp(−H)/d.                                 (3)

In detail, for odd primes l not dividing d forbid dm ≡ 1 mod l up to (X/d)^κ for an absolute small κ, and forbid m ≡ 0 additionally for l in Q outside S. All Q primes are within the sieve range for large X. Primes of d are omitted. The first exclusions cost O(1/h) by Mertens since ∑_{q in S}1/q ≤ R/L³. The additional factor is at most exp(−H+R/L³). The additive O(√(X/d)) remainder is absorbed by the main upper bound since H ≤ 2L. Divide by N. Dropping the extra exclusions also gives Pr(S ⊆ F(p)) ≪ L²/d.

Thus for r≤R any nonnegative symmetric function of the r labels has expectation on the event r(p)=r at most C L² times its expectation under the following model with the same event. Take a Poisson variable Z of mean H and, given Z=r, r independent labels with law 1/(qH). Indeed the model assigns each distinct unordered support exactly exp(−H)/d. Repeated labels can simply be ignored for this domination. For r>R use the inclusion bound and falling factorials (r)_j to get

    E[(r(p))_R] ≪ L² H^R,
    E[1_{r(p)>R} (r(p))_k/H^k] ≪ L² H^(R−k)/(R−k)!.

The last expression is exponentially small in H for H ≥ C₀ log L with C₀ sufficiently large, by Stirling. It also bounds the tail probability there.

For a fixed function f of ordered k labels with |f|≤1 and zero on repetitions, let μ be its independent mean. Let U_r be the average of f over ordered samples of k positions without replacement, zero if r<k. Write W=(r)_k/H^k. Then

    E_P[W U_r] = ∑_t f(t) C(t)/(N H^k),    μ = ∑_t f(t)/(d(t) H^k).

For |r−H| ≤ B√(H log L) with B a sufficiently large fixed constant and C₀ sufficiently large, r ≥ H/2 and

    |W−1| ≪ k√(log L/H).

This follows by summing log((r−j)/H) for 0≤j<k. Its absolute value is O(k√(log L/H)+k²/H), bounded in the stated range. Outside this window the expected cost of 1+W is O(L^−4). Indeed for r≤R use (3), the Poisson tail inequality and the identity E[(Z)_k g(Z)/H^k] = E[g(Z+k)]. The shift k is smaller than half the window. For r>R use the factorial bound above.

For fixed r in the window, under independent labels U_r is the average over permutations of the mean of f on floor(r/k) disjoint consecutive blocks. Each such block mean has independent summands in [−1,1] with mean μ. Jensen's inequality for the exponential and the bounded-variable exponential moment inequality therefore give

    Pr(|U_r−μ|>z | Z=r) ≤ 2 exp(−floor(r/k) z²/2).

Use z = B'√(k log L/H) for a sufficiently large constant B'. Transfer this bound by (3), summing with the Poisson probabilities, at total exceptional cost O(L^−4). Here the transfer concerns joint window events and never divides by the probability of a particular r under P. Thus

    |E_P[W U_r]−μ| ≪ k√(log L/H).

Choose f on distinct tuples to be the sign of C(t)/N−1/d(t), zero elsewhere. This proves (1).

## A larger range for a lower bound

For k=o(H/log L), keep the same window and use U_r alone, with f the indicator of distinct tuples where

    C(t) < N H^k / (2 d(t) (r₀)_k),   r₀ = floor(H−B√(H log L)).

On the window, E_P[1_window U_r] ≤ μ/2 by counting the tuples with denominator at least (r₀)_k. The block estimate gives the reverse lower bound μ−o(1), so μ=o(1). Since (r₀)_k/H^k ≥ exp(−O(k√(log L/H)+k²/H)), this still forces X^(1−o(1)) common suppliers for nearly every such sample from the full interval. This argument only needs the unweighted tail probability. Repetitions remain negligible.

## Scope of verification

[Lean](CommonSupply.lean) checks local block accounting and inequalities ([output](CommonSupply.log)). The [finite controls](check_common.py) check the signed identity and permutation averaging on 36 choices including deliberately biased prime sets ([output](common_examples.log)). Run python3 check_common.py. The sieve and probability proof is written, without a complete Lean formalisation. This addresses escaping abundance. A sequence converging to an infinite product of fixed powers with abundance 2 is a separate obstacle.

## A global bound using only primes with many distinct suppliers

Write A(T) = ∑_{odd X_p ≥ T} log(1+1/X_p). For real M ≥ 3 let S(M) be the sum of 1/q over odd primes q receiving payments from at least M distinct simple odd suppliers, and put B = exp S(M), H₀ = log M. If B ≤ H₀ then

    A(M) ≪ (B/H₀) (1 + log(H₀/B)).                              (3)

This controls the whole tail with no reference to the size or number of larger bands. For a sequence with T → ∞ and A(T) ≥ δ > 0, for **every fixed 1 ≤ b < exp δ** it follows that

    S(T^b) ≥ log log T − O_{δ,b}(1).

Thus even after discarding every prime with fewer than T^b distinct simple suppliers the remaining prime reciprocal sum must diverge at least this quickly. In particular there are at least T^c such primes for some c>0 by Mertens applied to the smallest primes. This is a joint restriction on multiplicity and harmonic mass. It does not show that the primes all lie below T.

To prove (3), take bands X=M·2^j. Use the ordinary prime bound O(1/log X) in reciprocal weight for j ≤ C log H₀, costing O((1+log H₀)/H₀), absorbed by the right side since B≥1. For larger j put y=(X/M)^κ, with the same small κ as in the two-residue sieve. Discard simple suppliers paying any odd prime ≤y outside the set defining S(M). This costs ≤My/X per band, summing to O(1/H₀) for C sufficiently large. Sieve the remaining primes by forbidding 0 at odd primes through X^κ and additionally −1 at those discarded targets through y. Mertens and the sieve give

    ≪ (H₀+j)^(−1) min(1,B/j) + X^(−1/2)

in reciprocal weight. Sum up to B, then from B to H₀, then beyond H₀, obtaining (3). Higher powers cost O(M^(−1/2)). For the sequence consequence the contribution in [T,T^b) is at most log b + o(1) by Mertens and the higher-power bound. Thus A(T^b) stays positive, forcing B/log(T^b) bounded away from zero by (3) or by B>H₀.

As a check, bounded S(M) along M → ∞ would force A(M) → 0. No bound on S(M) of this kind has been proved. Neither (1) nor (3) forbids a limiting product concentrated on fixed powers.
