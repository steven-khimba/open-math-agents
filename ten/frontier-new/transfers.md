# Unrestricted branching and the count of possible transfer values

These are necessary numerical restrictions. They put no bound on a for a particular transfer, and density zero does not establish finiteness. Here D denotes the [binary transfer](../../research/erdos1052/erdos1052-binary-transfer-support-tail.md), K=floor(log₂D), Q=2^K.

## A finite tree containing every possible receiving base

For each a expand every odd prime factor of 2^a+1 with multiplicity. Recursively give each occurrence of p the odd prime factors of p+1 as children, again with multiplicity. Labels strictly decrease. Even though a hypothetical repeated prime is expanded here, we will only use the tree down to its first occurrence on an actual branch. The sum of log₂ labels of children is at most log₂((p+1)/2)≤log₂ p−log₂(3/2). Telescoping therefore bounds the total number of occurrences by (a+1)/log₂(3/2). In particular there are O(a) possible receiving bases.

The actual binary forest expands simple rows and stops at repeated odd bases. Every prime of D occurs among the labels. Moreover its support determines D for this a. Stop each branch the first time its label belongs to that support. Every actual stopped node is in the support, and every occurrence reached of a support prime must be stopped because its base is globally repeated. Multiplying the stopped labels gives D, counting copies separately. If two unstopped occurrences have the same base they would require two incoming copies at a simple row. This rules out the proposed support and gives no extra choice of forest.

## Power saving for polynomial a

Fix B≥1. Among all D in [Q,2Q) attainable with a≤K^B, the count is at most

    Q^(1−1/B+o(1)).

There are no restrictions on charge, repeated powers, fork count, number of terminals or relative sizes of individual primes. For a fixed a, order the N possible receiving primes increasingly, so p_i≥i+1. For fixed 0<σ<1 the count is at most

    (2Q)^σ ∏_{i=1}^N (1−p_i^(−σ))^(−1)
       ≤ (2Q)^σ exp(O_σ(N^(1−σ))).

The first inequality sums (2Q/D)^σ over all positive integers supported there. The second follows by taking logarithms and summing i^(−σ). Choose σ=1−1/B+ε for arbitrarily small fixed positive ε. The exponential factor is exp(o(K)), uniformly over a≤K^B. Summing over those polynomially many a and then taking ε arbitrarily small proves the claim. In particular a≤C K for fixed C gives only Q^o(1) candidate integers, stronger in this range than the four-terminal estimate.

## Density zero up to subexponential a

Let A=A(K)≥K with log A=o(K). Across all a≤A the union of possible primes has O(A²) elements. Multiples of any such prime exceeding A³ contribute O(Q/A) integers below 2Q. The remaining candidates are A³-smooth. Sum log D over smooth D in [Q,2Q) by counting multiples of prime powers. The result is at most

    2Q ∑_{p≤A³} log p/(p−1) = O(Q log A).

For completeness, primes in (n,2n] divide the central binomial coefficient ≤4^n, so their log sum is ≤n log 4. Dyadic summation gives the last bound. Division by log Q shows that the proportion is O(1/A + log A/K)=o(1). For prime transfers alone the union bound gives O(A²) candidates even without smooth-number estimates.

## Independent restriction from the word cover

The [four-terminal certificate](four.md) also controls numerical envelopes without expanding 2^a+1 or enforcing the seed factorisation. In a pure truncation at 2^L, total dyadic cost ≤cK permits only O_c(√K) terminals, since terminal exponents are distinct positive integers. The omitted log abundance is O(L·2^(−L)) with no terminal cap. There are at most L paths starting at smaller terminals, and the paths from larger terminals contribute a geometric sum over distinct exponents. The number of compressed shapes, cost choices and polynomial unary overheads is exp(O_c(√K log K)), by encoding O(√K) nodes and lengths. Hence the number of prefixes is at most 2^(bcK+o(K)), b=log₂(71/60). For a prime transfer and a≤5K, remove the single possible charged path and take L=K. The forest cost is a−K≤4K. Thus even this relaxed counting argument gives Q^(4b+o(1)) possible primes with unbounded branching.

For a composite transfer D=mP with P prime ≥Q^θ, Ω(m)≤√K, and a−K≤cK, erase the row paying the chosen copy of P and its ancestors if the copy is indirect. The remaining indirect charges divide m collectively. Truncate at 2^L for L=floor(θK), with fixed 0<θ≤1. At most √K charged vertices remain, and at most √K additional paths from charged terminals need to be counted in the tail. For fixed m, label the prime copies and assign each to a charged vertex or leave it unused. This costs exp(O(√K log K)) possibilities including the exceptional vertices in the compressed shape. Uncharged runs use the same unary certificate. Terminal and fork counts are O_c(√K). The log error is O(K Q^(−θ)), and abundance stays bounded because the actual ratio is below two. For a given m the mantissas lie on the grid of step m/Q, so each enlarged interval costs O(K Q^(1−θ)/m) grid points since m≤2Q^(1−θ). Summing over m gives at most Q^(1−θ+bc+o(1)) candidates. The arithmetic tree argument is stronger for actual transfers in this range. The word argument also applies when the seed identity is relaxed to a mantissa approximation of the indicated accuracy.

[Transfer.lean](Transfer.lean) checks an integer version of the tree potential. If the current pending label product is Q after n expansions from P, then 3^n Q≤2^n P. It gives n<2(a+1) for P=2^a+1 and positive Q. The interpretation of the transitions and the analytic counting estimates are on paper.
