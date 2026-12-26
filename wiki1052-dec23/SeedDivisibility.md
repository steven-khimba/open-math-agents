# A large divisor of 2^a+1 cannot end in a bounded tree on fixed primes

All logs are binary. Fix a finite set S of primes containing 2. For a positive rational u in lowest terms let h(u) be the log of the larger of numerator and denominator, and let h_out(u) be the same after removing all factors in S from both.

**One row.** For any fixed δ>0 and positive integer k, if X divides (2^a+1)^k and log X≥δa, then for all sufficiently large a

    h_out(X+1) ≥ c a

for some c=c(S,δ,k)>0. Thus the product of the factors of X+1 outside S grows exponentially in a. No primality or near-total share of 2^a+1 is required. Compare the [earlier single-row estimate](../erdos1052-research/research/erdos1052/erdos1052-seed-fixed-support.md), which gave a saving for divisors larger than the square root.

**Trees.** Fix also B,C. Let a tree with at most B vertices have positive integer labels X_v≤2^(Ca), and set

    D_v=(X_v+1)/∏_{w child of v} X_w.

Allow rational D_v, with no bound on its S part beyond the label sizes. Suppose the root X divides (2^a+1)^k and log X≥δa. Then

    ∑_v h_out(D_v) ≥ c(S,δ,k,B,C) a

for all sufficiently large a, with a positive but ineffective constant. This complements the effective [tree obstruction](TreeObstruction.md), which charges the full omitted products. No abc input is used.

**Application to #1052.** Stop at 2 and the odd split primes as in [CollectiveReturns](CollectiveReturns.md). At an unsplit seed, X divides 2^a+1. Follow its unsplit children, stopping anywhere. The D_v are integers accounting for all omitted and terminal payments. Any bounded tree starting at a seed of at least δa bits must send at least c a bits outside S. In particular with all split primes in a fixed set, remove the B largest unsplit vertices of that seed's subtree (including the root). If fewer exist, remove them all. The roots of the remaining components must together contain at least c a bits. Indeed the removed set is ancestor-closed since a child is strictly smaller, and payments to split primes and 2 have zero cost. This holds for every fixed B, even for prime a. It allows the remaining mass to be spread over many smaller roots. The same proof applies to a split seed with e_p≤k v_p(2^a+1) if the chosen descendants are unsplit, since then X_p divides (2^a+1)^k.

## Two consequences of the Subspace Theorem

The external input is the [S-integer Subspace Theorem, Zerbini, Theorem 1.2.4](https://www.math.u-bordeaux.fr/~ybilu/algant/documents/theses/zerbini.pdf#page=17) over the rationals. Use the places in S and infinity. We work along sequences with a→∞. Call a nonzero rational sequence small outside S if h=O(a) and h_out=o(a). This property is preserved by fixed products, quotients and nonzero rational multiples. For such u the product of |u| over the chosen places is at most 2^o(a) by the product formula. Any fixed list can be made S-integral by one common multiplier of size 2^o(a) clearing outside denominators.

We use the following test. A vector of a fixed number n≥2 of rational coordinates of height O(a), with outside denominators clearable as above, cannot have product of absolute values of fixed independent linear forms at each chosen place at most 2^(−ηa), η>0, unless a fixed rational linear relation holds on an infinite subsequence. Indeed clearing costs 2^o(a) in that product, and the projective height is at most 2^O(a), so the theorem applies with a sufficiently small fixed positive exponent.

1. If a positive integer I≤2^O(a) differs from a fixed finite sum of sequences small outside S by at most 2^(−ηa), then on an infinite subsequence I is **exactly** a fixed rational linear combination of those sequences. Take coordinates I and the summands. At infinity replace the I coordinate by the error and keep the others. At finite places keep all coordinates, using |I|_p≤1. The test applies. If the relation omits I, eliminate a summand by substitution, combine coefficients, and repeat with fewer coordinates. The empty approximation cannot be exponentially close to a positive integer.

2. Suppose a fixed finite sum of such nonzero terms vanishes exactly. Pass to limits λ_i=lim log|u_i|/a. On a further infinite subsequence the terms with each given λ sum to zero separately. To see this, choose a minimal subset supporting a fixed rational dependence along some infinite subsequence. All coefficients in this dependence are nonzero. Two dependent terms have equal rates. For a larger minimal subset with unequal rates, omit a term of smallest rate and take the others as coordinates. At infinity replace a coordinate of largest rate by the omitted term expressed via the dependence. This is an invertible linear change. Keep the coordinate forms at finite places. The product gains a factor 2^(−ηa) for some η>0 from the rate gap, contradicting minimality by the test. Thus all terms of the dependence have the same rate. Use it to eliminate one term of the original sum, absorbing fixed coefficients into the others. Induction on the number of terms proves the assertion, since substitution changes no group sum. In particular an exact identity persists when each term is multiplied by t^λ for **every** real t>0.

## Forcing a positive zero

Suppose the tree assertion fails, passing to a sequence with sum of outside heights o(a), a fixed tree shape and limits x_v=lim log X_v/a. Call a vertex large if x_v>0. Keep just the connected component of large vertices containing the root. Absorb the discarded immediate children into the parent's D_v. Their log sizes are o(a), so the new coefficients remain small outside S. The root is large and all retained labels are at least 2^(ηa) for some η>0 eventually.

Put T=∏ D_v on the retained tree. Exact cancellation gives

    T/X=∏(1+1/X_v),       0<z=1−X/T≤B·2^(−ηa).

Let Y=2^a+1 and I=Y^k/X. For a fixed integer n with nη>k+2,

    I = (Y^k/T) ∑_{j=0}^{n−1} z^j + I z^n.

The remainder is exponentially small. Expand the first term using the tree recurrence X_v=D_v∏X_w−1 and Y=2^a+1. It is a fixed finite sum of signed monomials in 2^a and the D_v with integer exponents, all small outside S. By step 1, I is exactly a rational combination of these monomials along a subsequence.

Substitute that combination into X I=Y^k and expand. Step 2 applies, since the rates of products add. For each member of a further subsequence, replace 2^a by 2^a t and D_v by D_v t^(x_v−∑ x_w), the sum being over children. The latter exponent is the rate of D_v by the tree equation. The resulting identity for every t>0 is

    F_root(t) Q(t) = (1+2^a t)^k,
    F_v(t) = D_v t^(x_v−∑ x_w) ∏ F_w(t) − 1,

with Q a finite sum of real powers, continuous on t>0. All F_v(1)=X_v>0. A retained leaf has positive rate and hence a zero in (0,1). At this zero its parent is −1, so continuity gives a parent zero closer to 1. Repeat to obtain a root zero. This contradicts strict positivity of the right side. Negative powers at internal vertices cause no difficulty since the zeros are positive.

## Checks and boundaries

[Local Lean checks](SeedDivisibility.lean) cover propagation of zeros, the final contradiction and the geometric identity ([axioms](SeedDivisibility.log)). [Rational controls](check_seed_divisibility.py) exercise the expansion and sign changes, including negative rates at internal vertices ([output](seed_divisibility.log)). The Subspace Theorem deduction is a written proof. Constants are not uniform in S, B or δ. The argument does not force any single large seed or bound a.
