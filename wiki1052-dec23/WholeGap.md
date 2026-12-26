# A gap for whole prime powers and the cost of splitting

Let n > 1 be unitary perfect. Write X_p = p^v_p(n) for each prime dividing n. Then ∏(X_p+1) = 2n. In particular n is even (for odd n there could only be one prime factor and X+1 = 2X is impossible). Write X₂ = 2^a. A supplier of an odd q is a p with q dividing X_p+1, including p = 2. Call q split if it has at least two suppliers. A sole supplier contributes exactly the full power X_q, by the product identity.

**Classification.** With no split prime the complete list is 6, 60 and 87360. This permits arbitrary exponents. For example, 90 falls outside the hypothesis because 2+1 and 5+1 both supply 3.

**Quantitative extension.** For split q let E_q be the set of distinct positive valuations v_q(X_p+1) from odd suppliers. Put

    Z_q = ∑_{h in E_q} q^(-h),    S = ∑_{split q} Z_q/(1+Z_q).

Since Z_q ≤ 1/(q−1), S ≤ ∑_{split q} 1/q. For a ≥ 38 we obtain

* S > 3/10¹² in general,
* S > 1/100 for odd a,
* S > 1/13000000 for a ≡ 2 mod 4.

For example, for odd a ≥ 38 with k split primes at least one is below 100k. There is no bound here on k or on a.

This computer-assisted argument extends the [pure forest method](../erdos1052-research/research/erdos1052/erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests) to [whole payments](../uniform1052/Coding.md). It uses no abc hypothesis.

## Finite gap calculation

Take a finite collection of odd prime powers X with distinct bases. Require that the odd part of each X+1 is a product of distinct members, each member used at most once across the collection. Draw edges from X to those members. Every child Y satisfies X ≥ 2Y−1 > Y. For abundance A = ∏(1+1/X) < 2 the search proves A < G = 2−g with the following gaps.

| Bases forbidden as children | g | Prefixes checked | Largest cutoff |
|---|---:|---:|---:|
| None | 1/20000000000 | 1330 | 5960169532829 |
| 3 | 1/8 | 49 | 882 |
| 5 | 1/1048576 | 172 | 3303932 |

A forbidden base may still occur as a root. Process the powers in increasing order. For a prefix with unused members R the next power must equal 2^t times the product of a subset of R, minus one, with t ≥ 1. Its base must be new. Reject abundances ≥ 2 since abundance increases.

Suppose every remaining power exceeds H. Among the remaining rows select one child for each row having children, preferring a remaining child when available. The retained edges among remaining rows form disjoint chains. At most |R| chain minima use a visible child, since the visible children they use are distinct. All other minima are leaves 2^t−1 > H. From minimum x upwards the sum of reciprocals along a chain is ≤ 2/(x−1), since the excess over one at least doubles at every step. Thus the first group costs ≤ 2|R|/H. For leaves starting at index t₀ with 2^t₀−1 > H the sum is bounded by

    ∑_{t≥t₀} 2/(2^t−2) ≤ 8·2^(−t₀) < 8/H.

If a completion has abundance B ≥ G, its remaining reciprocal sum is at least 1−A/B ≥ 1−A/G by expanding the loss in ∏ X/(X+1). So for A < G it suffices to try next powers through

    H = floor((2|R|+8)/(1−A/G)) + 1.

The assertion A < G holds at every visited prefix, including the empty one. This proves exhaustiveness by induction along any proposed counterexample.

[The script](check_whole.py) uses exact fractions. It strips small divisors and uses Fermat failures only to certify compositeness. Candidates passing both tests undergo trial division through the square root. For certified composites without small factors it tests exact integer roots for every possible exponent with base at least 37, recursively checking any exact root. Thus probable primes are never accepted on that basis alone.

## Closing the case with no splitting

The odd powers form such a collection with abundance B = 2−2/(2^a+1). The first gap forces 2^a+1 < 40000000000, hence a ≤ 35. Each odd power has a unique supplier. Following suppliers backwards strictly increases the power until reaching 2^a, since no odd cycle is possible. Thus starting at 2^a we must repeatedly take the exact odd prime power factors of each successor X+1. A repeated base rejects the case. The first generation is finite and subsequent odd powers strictly decrease. The script checks a = 1 through 37 by trial division and tests the final product identity. The surviving pairs are (1,6), (2,60), (6,87360).

## Splitting with no bound on the number of suppliers

Mark every odd X whose successor supplies a split prime. Delete all marks and all their ancestors along whole edges (edges to unsplit odd primes). The remaining collection is closed and satisfies the gap hypotheses. For odd a, 3 divides 2^a+1, so any odd supplier of 3 would be marked. Likewise 5 is forbidden as a child for a ≡ 2 mod 4.

Let D be the sum of reciprocals of deleted powers. With A the remaining abundance and B the original odd abundance,

    D ≥ 1−A/B > (g−2/(2^38+1))/2.

Each mark X has at most one whole parent, and likewise at each further step. The union of these chains covers all deletions. Since X ≥ 5 for marks, the cost per chain is ≤ 2/(X−1) ≤ 3/(X+1). For a mark, X+1 has a unique factorisation into a positive power of two, a subset product of unsplit powers, and a nonempty product of split prime powers with exponents in E_q. Distinct X give distinct tuples. Summing over all possible tuples gives

    D ≤ 3 (∑_{t≥1} 2^(−t)) ∏_{unsplit odd q}(1+1/X_q) (∏_{split q}(1+Z_q)−1).

The middle product is at most B < 2. For S < 1, writing c_q = Z_q/(1+Z_q) gives ∏(1−c_q) ≥ 1−S, hence D ≤ 6S/(1−S). For each stated bound b the script checks (g−2/(2^38+1))/2 > 6b/(1−b), excluding S ≤ b.

## Verification scope

Run `python3 check_whole.py` with assertions enabled to reproduce [the output](whole.log). [Lean](WholeGap.lean) checks only local real inequalities and the general numerical comparison [recorded here](WholeGap.log). The combinatorial argument and exhaustive Python search have not been formalised in Lean.
