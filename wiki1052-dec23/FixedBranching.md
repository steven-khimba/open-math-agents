# A power saving for every fixed number of children

All logarithms are binary. This extends [the two-factor calculation](TwoChildren.md) to arbitrary multipliers, repeated seed primes and every fixed arity. It is a written proof, independent of abc. The implicit constants depend on the arity.

**Claim.** Fix k ≥ 1. Suppose P is a power of an odd prime p, P divides 2^a+1, and

    P w = F(2^t₁,…,2^t_k),       F(Z) = U ∏ (D_i Z_i − 1) − 1,

with positive integer parameters, U ≥ 2, t_i ≥ 1. Put T = Σ t_i, C = 1+log(U w ∏D_i). Then

    T ≪_k C + a^(k/(k+1)) C^(1/(k+1)).                         (1)

The prime power hypothesis concerns P alone. In particular w need not be coprime to P. No primality assumption on the factors is needed.

## Preparations

Suppose the ratio of T to the right side is unbounded, and take a sequence on which it tends to infinity. Then C=o(T), log P=T+O_k(C), and hence T=O(a). Indeed 2^(t_i−1) ≤ D_i 2^t_i−1 ≤ D_i 2^t_i. By taking subsequences let every t_i/C have a limit in [0,∞]. Absorb factors with finite limit into U. This leaves at least one variable, changes C by at most a bounded factor and removes O(C) from T. Reducing k only decreases the scale in (1) since a/C tends to infinity. With notation reset we can assume

    min t_i / C → ∞.

Let d be the order of 2 modulo P. It divides 2a, is even, and 2^(d/2) is −1 modulo P since 2^a is −1. In particular d ≫ T. Write B=C(d/C)^(k/(k+1)), so B=o(T).

## Finding a small monomial system

Use the lattice of (h,m) in ℤ × ℤ^k satisfying h + m·t ≡ 0 modulo d. Scale the first coordinate by 1/C. Its covolume is d/C by surjectivity. Minkowski's second theorem on the unit sup-norm cube gives product of the k+1 successive minima at most d/C. Take k independent vectors with scaled lengths L_i equal to the first k minima. Thus

    ∏ L_i ≤ (d/C)^(k/(k+1)).

Let h be the column of first coordinates before scaling and M the matrix of the m rows. Every maximal minor of [h M] using h has absolute value ≤ k! C ∏ L_i. If M is singular then each such minor is divisible by d, by substituting h ≡ −M t. Some minor is nonzero, impossible since k! B=o(d). Thus Δ=|det M| is positive, and

    Δ C + Σ |b_i| ≪_k B,        b = −Δ M^(-1) h ∈ ℤ^k.         (2)

Consider the equations Z^m = 2^(−h_i) for these rows m. Over the algebraic closure of ℚ they have Δ distinct solutions in the torus, by integer Smith normal form (unimodular monomial changes and diagonal power maps). Each satisfies Z_i^Δ = 2^b_i.

## Lifting the actual residue

Write P=p^v and j=v_p(Δ). Then j log p ≤ log Δ=o(T), so v>2j eventually. The given point z_i=2^t_i satisfies all monomial equations modulo P. In ℚ_p let e_i = 2^(−h_i) z^(−m) ∈ 1+p^v ℤ_p. Set

    Z_i = z_i exp((M^(-1) log_p e)_i),

where log_p is the p-adic logarithm on principal units and exp the p-adic exponential. The inverse loses at most j digits by the adjugate formula. For odd p these maps are inverse isomorphisms on p^l ℤ_p and 1+p^l ℤ_p for every l ≥ 1. Thus this is an exact solution with Z_i ≡ z_i modulo p^(v−j). Its coordinates are algebraic by (2). In particular F(Z) ≡ 0 modulo p^(v−j).

In fact **F(Z)=0**. Take the product H of F over all the Δ solutions with nonzero value, in a common splitting field embedded in the algebraic closure of ℚ_p. It is nonzero rational by Galois invariance. At every odd prime all coordinates are units. At 2 their normalised valuations are b_i/Δ, so H times 2^(Σ |b_i|) is an integer. In the complex absolute value each factor is at most

    1 + U ∏(1+D_i) · 2^(Σ |b_i|/Δ).

Consequently this nonzero integer has log absolute value O_k(B) by (2). If F(Z) were nonzero the integer would be divisible by p^(v−j), of log size T+o(T), a contradiction. This product omits zero values, so no nonvanishing resultant assumption is needed.

## What a common zero forces

Write Z_i = ζ_i 2^(b_i/Δ) in a complex embedding, with ζ_i roots of unity. Expand F(Z)=0 and choose a minimal vanishing subsum containing the constant term U(−1)^k−1 ≠ 0, removing any other zero subsums. Its terms are

    c_S ζ_S 2^u_S,       u_S = Σ_{i∈S} b_i/Δ,       ζ_S = ∏_{i∈S} ζ_i,

with integer coefficients of magnitude ≤ 2^C. There are at most 2^k terms. We show that for every term in this subsum, 2u_S is integral, ζ_S has order bounded in terms of k alone and |u_S| ≪_k C.

1. Over the field of all roots of unity the degree of α=2^(1/Δ) is Δ/gcd(Δ,2). Indeed the extension is cyclic with automorphisms multiplying α by roots of unity. If its degree is f then α^f is in the cyclotomic field. A positive radical 2^(r/s) in lowest terms there must have s≤2, since it generates ℚ(2^(1/s)), which for s>2 is real but has a nonreal conjugate by Eisenstein, whereas every subfield of a finite abelian extension is Galois. Conversely √2 is cyclotomic. Grouping powers of α by residue modulo f now gives separate zero sums by linear independence. Minimality and the constant term force the zero residue, proving the half-integrality.
2. The coefficients after including 2^u_S are now in ℚ(√2), contained in ℚ(ζ₈). Let N be the lcm of 8 and the orders of the ζ_S. For a prime l dividing N with l² dividing N and l odd or with l=2 and 16 dividing N, the extension from conductor N/l to N has degree l. Group terms by powers 0,…,l−1 of a primitive l-primary root over the smaller field. These powers are independent, so only group zero occurs by minimality, contrary to the l-part of N. For an odd l occurring just once the degree is l−1, and the only dependence of the l powers is their sum. Thus all l groups occur or again only group zero occurs. Hence N divides J=8 times the product of odd primes ≤ 2^k.
3. Sort the exponents u_S. Across any strict gap with lower endpoint u and upper endpoint u', the lower partial sum divided by 2^u_min is a nonzero algebraic integer in ℚ(ζ_J). It is divisible there by 2^floor(u'−u_min) by the upper sum. Every conjugate has absolute value ≤ 2^(k+C+u−u_min). Taking norms yields u'−u ≤ k+C+1. Since exponent zero occurs and the number of terms is bounded, this proves the size assertion.

Choose any nonempty S in that subsum. Then (∏_{i∈S} Z_i)^J = 2^(J u_S). Transfer back to the p-adic embedding and reduce modulo p^(v−j). The order d' of 2 there divides

    J (Σ_{i∈S} t_i − u_S),

a strictly positive integer O_k(T) eventually by min t_i / C → ∞. Also d' is even with 2^(d'/2) ≡ −1 modulo p^(v−j). Thus a'=d'/2 is comparable to T, and

    F(2^t₁,…,2^t_k) divides w p^j (2^a' + 1),     log(w p^j U ∏ D_i) = o(T).

This contradicts the [positive series gap lemma](../erdos1052-research/research/erdos1052/erdos1052-h2-positive-series-2026-12-13.md). In detail, pass to limits of t_i/T and absorb all zero-limit factors into U at cost o(T). The remaining nonempty fixed list has every t_i ≥ εa' for some ε>0, precisely the impossible case there. This proves (1).

## Consequence for unitary perfect numbers

In the [seed assignment notation](../erdos1052-research/research/erdos1052/erdos1052-h2-seed-forks-2026-12-13.md), let R=1+|T_nonseed|+log W+Σ log D_q. For each seed row with one to k children apply (1) with P the exact seed power in 2^a+1. The sum of the C's is O(R) by the disjoint accounting in that note. When R≤a, Hölder gives for m such rows a combined cost

    ≪_k R + a^(k/(k+1)) m^(k/(k+1)) R^(1/(k+1)).

Thus if m^k R=o(a), these rows carry o(a) cost. In particular if R=o(a^(1/(k+1))) then a−o(a) cost must be assigned to rows with at least k+1 children, since all nonseed suppliers together and seed valuations cost O(R). For k=2 the threshold is the cube root. The known R=o(√a) at bounded n/8^a alone does not reach that threshold. Neither a uniform bound on branching nor finiteness follows.
