# A uniform cover for four terminals, including moving forks

For the pure forests defined in the [earlier three-terminal note](../../research/erdos1052/erdos1052-three-terminal-abundance-spectrum.md), put λ=71/60 and b=log₂λ≈0.242856524. The spectrum of abundances of forests with at most h terminals, for fixed h, has **upper box dimension at most hb**. In particular four terminals still give measure zero, since 71⁴=25411681 < 25920000=2·60⁴. This is a paper argument using finite integer calculations, independent of abc.

## Uniform unary word certificate

Consider any prime path p' = 2^v p−1, and encode one step by v−1 zeros then a one. After the finitely many primes ≤23, and one further step if necessary, the [modulo 3 and 5 analysis](entropy.md) applies. Modulo 5 the rank never decreases and can increase at most three times. Between increases all v have one fixed residue c=1 or 3 modulo four. Exceptional transitions cost only a polynomial number of length choices in a word of length n.

For a fixed class c, use tiles 0000 and 0^(c−1)1. The first tile acts by x↦16x, the second by x↦2^c x−1, permitted only when the result is coprime to m. Take m=7·11·13·17·19·23 for c=1 and 7·11·13·17 for c=3. Any physical run starting at the previous prime passes these tests. Let V_n(x) count tile strings stopped at the first tile boundary at or past n bits. For n≤0 put V_n=1. For n>0,

    V_n(x) = V_(n−4)(16x) + [gcd(2^c x−1,m)=1] V_(n−c)(2^c x−1),

with arguments reduced modulo m. The [C++ calculation](language71.cpp) verifies elementwise 60 V_n ≤ 71 V_(n−1) at n=178,…,181 for c=1. The [Python calculation](language3_71.py) verifies the same at n=115,…,118 for c=3. Four consecutive inequalities propagate by the positive recurrence, since its lags are at most four. The C++ check starts with unit counts, asserts every new maximum is below half the unsigned 64-bit limit, and uses 128-bit comparisons. Thus each addition is safe inductively. Compile with assertions enabled.

Summing over the fixed initial residues and allowing the boundedly many rank changes gives O(poly(n) λ^n) possible unary words of length n, also for prefixes by allowing trailing zeros. This statement concerns the word count, independently of terminal values. A truncated step can always be continued with zero tiles for this upper cover.

## Global count without fixed fork positions

Truncate the forest to primes ≤2^K. It remains downward closed. Every vertex lies on an upward path from a terminal, and the next prime p' satisfies p'−1≥2(p−1). Thus the total log abundance is O(h), and the omitted log abundance is O(h·2^(-K)), uniformly over all forests. The same tail bound up to a constant depending on h holds for abundance itself.

There are at most h roots and at most h−1 branching vertices in a nonempty truncation, since the total excess of child counts over one at forks equals terminals minus roots. Compress unary runs. The resulting shapes have O(h) vertices, even if a fork moves to arbitrarily high primes as K grows. The dyadic costs v satisfy

    ∑ v = log₂(product of truncated roots) + log₂(truncated abundance)
         ≤ hK + O(h),

by cancelling each nonroot exactly once. Choose the shape and the costs of terminals and forks and total bit lengths of the O(h) unary runs. This costs a polynomial in K for fixed h. Given the unary words, all labels are then determined from the leaves upwards by p=2^v product(children)−1. The sum of run lengths is at most hK+O(h), so there are at most O_h(poly(K) λ^(hK)) truncations. The empty forest adds just one. The tail estimate supplies intervals of length O_h(2^(-K)) for all continuations. This proves the claimed upper box bound.

## Consequences for actual transfers

Use the [binary transfer notation](../../research/erdos1052/erdos1052-binary-transfer-support-tail.md). For a nonempty repeated odd part, the binary forest F with total transfer D satisfies

    (1+2^(-a)) A(F) = D / 2^floor(log₂ D).

Indeed cancellation gives the left side as a dyadic rescaling of D, strictly between one and two since the repeated part remains. In particular D≤2^(a+1) by the nonnegative forest cost. If D=q is prime, there is at most one charged forest row. Erase it and its ancestors. This is a single path starting at p≥2q−1, hence its log contribution is O(1/q). For direct transfer no erasure is required. The mantissa is therefore within O(1/q) of the pure spectrum.

For q in [Q,2Q) with Q a power of two, take K=log₂ Q. Every cover interval enlarged by the error contains O_h(1) grid points of spacing 1/Q. The number of possible prime transfers with at most h remaining terminals is at most

    O_h(poly(log Q) Q^(hb)).

For h=4 the exponent is about 0.97143. This bound applies to individual solutions, with arbitrary forks. For the two-pure-arm limiting equations in experiment 6, scaling the h=2 cover by either fixed prefactor yields exponent 2b≈0.48572, even for integer grid candidates without a primality test.

For composite D in the same interval whose indirect prime divisors are all ≥Q^θ for fixed 0<θ≤1, at most (log₂ D)/(θ log₂ Q) rows carry indirect charges. Erase their ancestor paths. The union has log abundance O_θ(Q^(−θ)), with overlaps counted only for an upper bound. Taking K=floor(θ log₂ Q) gives O_(h,θ)(poly(log Q) Q^(1−θ+θhb)) integer candidates. Direct-only factors impose no restriction. This does not exclude every transfer or handle an unbounded terminal count.

## Replay

Run ./verify-language.sh here. The finite calculations certify only the local counting inequalities. The global count, arithmetic applications and dimension deduction are paper arguments.

[Language.lean](Language.lean) checks propagation from the four consecutive ratios for any lag from one through four, the iterated integer inequality and the strict fourth-power comparison. Set the forbidden transition to the zero sentinel as in the certificate. The finite window itself is checked by the separate integer programs. This is not a kernel evaluation of the large transition matrix.
