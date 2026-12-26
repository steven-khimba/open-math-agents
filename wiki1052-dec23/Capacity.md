# How many different primes must receive the second transfer?

Use natural logs. A row is an odd prime p with exponent e_p in a unitary perfect n, height h_p=e_p log p, and output p^e_p+1. Pick s distinct rows whose exponents are all divisible by an integer D≥2. Write

    c_D = 1 + 9 D^(−1/4) + 8 D^(−1/2).

**Result with the rational abc input below.** As D grows, the number b of distinct odd primes receiving these outputs satisfies

    b ≥ (1−o(1)) s / (c_D + 2s/D).                               (1)

The error is uniform over s and the heights. In particular b ≥ (1/2−o(1))D when s/D tends to infinity. Any specified b=o(min(s,D)) primes take only o(1) of the outgoing log weight averaged with *equal weight per supplier*. A statement for unequal weights appears below.

**Application to [two successive transfers](Routing.md).** Take P the least split prime, P→∞, L=log P, log log(a+3) ≤ L^1.4, and K=2^floor(L^0.25). In the single band [X,2X) furnished by [the cumulative argument](Cumulative.md), there are at least

    (1/2−o(1)) K

pairwise vertex-disjoint paths p → q → r with p simple in that band, q outside the class 1 modulo 2K, K dividing e_q, and r ≡ 1 modulo 2K. Here q ≤ X^o(1), each q has X^(1−o(1)) distinct simple suppliers in the band and **r ≥ X^(1−o(1))**. No uniform bound on the sizes of n or the powers at r is imposed. This excludes absorption by a fixed number of primes in that regime. The first transfer need not come from every simple prime. We select the paths after counting all candidates.

## A column bound without abc, including higher prime powers

Fix an odd prime power M dividing each of some rows' outputs. Write z_p=p^(e_p/D). Modulo M these are roots of x^D=−1. For w_p=log M/h_p we claim

    ∑_{p : w_p > 2/D} w_p ≤ c_D.                                  (2)

Every term is at most one since M is odd and p^e_p+1 is even. For any positive integer l, the rows with w_p > l/D have z_p^l < M. If there are j of them, take products of exactly l of their z_p allowing repetitions. The products are distinct integers by prime factorisation, all below M, and all solve x^D=(−1)^l modulo M. There are at most D such residues by cyclicity of the unit group of an odd prime power. Therefore

    binom(j+l−1,l) ≤ D.

For l=2 this gives at most √(2D) rows above 2/D. For l=4 there are at most (24D)^(1/4) above 4/D.

Also at most one row can have w_p > 2√(2/D). For two such rows, all products z_p^i z_q^j with 0≤i,j≤floor(√(2D)) would be distinct integers below M, since each log z is less than log M/(2√(2D)). But these products solve x^(2D)=1 and number more than 2D. This last step adapts the pair collision in [DivisorPacking](DivisorPacking.md).

Pay at most one for the exceptional row, at most (24D)^(1/4)·2√(2/D) for the other rows above 4/D, and at most √(2D)·4/D for the rest. This proves (2). The key change is using products of a fixed degree across many bases. Distinctness holds even with arbitrary and unequal e_p/D.

**Elementary consequence for actual valuations.** Suppose all chosen heights lie in [H,2H]. For each fixed prime r count rows with actual payment y_p=v_r(p^e_p+1) log r above 2lH/D. Choose M to be the smallest of their r-powers, so all these rows have log M/h_p>l/D. The identical argument with the same three thresholds gives

    ∑_p y_p ≤ 2H(c_D + 2s/D).

Here one applies the cardinality bounds separately at each threshold, using a fresh M each time. Since each row pays at least h_p−log 2 to odd primes, even without abc there must be at least (1−log(2)/H)s/(2c_D+4s/D) recipients. This part allows arbitrary higher valuations. It does not suffice if the heights are spread over too many different scales.

## Distinct primes and arbitrary heights

The external input is [OpenAI's explicit abc inequality, lines 461–467](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L461-L467). I checked the theorem statement at this revision and have not rebuilt the external proof. For each fixed δ>0 it gives

    log(p^e_p+1) ≤ O_δ(1) + (1+δ) log rad(p·(p^e_p+1)).

Removing log p and the factor 2 leaves at least (1−o(1))h_p on distinct odd factors, uniformly because h_p≥D log 3. First take D to infinity and then δ to zero. Consequently the sum of log weights from repeated copies beyond the first is o(h_p), since the entire odd part is less than exp(h_p).

For each actual odd prime r dividing an output, use w_pr=log r/h_p on such incidences and zero elsewhere. For any b chosen recipient primes the sum of w_pr over all selected rows and recipients is at most

    b c_D + 2bs/D,                                                 (3)

by (2) at M=r, plus the terms at most 2/D. Comparing with the lower bound on the sum over all recipients gives (1). The argument still works after removing any set of primes of total first-copy log weight o(h_p) per row.

For nonnegative row weights u_p, put U=∑u_p and let U_b sum the largest min(b,s) weights. If f_p is the fraction of height h_p paid to the indicated b primes counting multiplicities, then

    ∑ u_p f_p ≤ c_D U_b + (2b/D + o(1)) U.                         (4)

Indeed the fractions from first copies above 2/D have row sums at most one and total at most b c_D. Split the weights at the b-th largest value v. The weighted sum is at most ∑(u_p−v)_+ + v b c_D ≤ c_D U_b. The cases b=0 and b≥s are immediate. Use u_p=h_p to see exactly what concentration of the total log size would require. The unweighted conclusion cannot simply be substituted for this one.

## Matching and the large recipients

For the application write t=log(log X/log P) for the last qualifying band. The [whole-power gap and cumulative estimate](Cumulative.md#consequence-for-the-least-split-prime) give t≫L, even with no parity assumption on a. In the interval

    exp(L^5) ≤ q ≤ X^(1/t²)

the primes receiving at least X^(1−2/t²) simple payments in this band have reciprocal sum (1−o(1))t. Indeed the original harmonic interval loses only O(log L) at its lower end, since t≤log log(a+3)+O(1) by the band count. The exceptional bases in [Routing (3)](Routing.md#why-most-receiving-bases-require-a-large-power-of-two-in-their-exponent) have reciprocal sum O((1+t+log L)L^−0.45)=o(t) by summing doubling bands. Keep the remaining q in H. Their number s is much larger than K, since each contributes at most exp(−L^5). Their heights are at least X^(1−2/t²) log q.

Apply (3) with D=K, omitting all primes below X^(1−3/t²). Their first-copy log sum is ≤ X^(1−3/t²) log X=o(h_q) since log X = exp(t) log P. All surviving recipients are in G by the order argument in Routing.

Take a maximal matching of size b between these q and the surviving r. If b≥K the desired bound holds. Otherwise s−b ∼ s rows remain unmatched and every surviving neighbour of every unmatched row is among the b matched recipients. Apply (1) with the omission just justified to those unmatched rows. It gives b≥(1/2−o(1))K. Retain at most K pairs. Choose a different simple supplier p for each matched q greedily, avoiding all chosen q and r as well. This is possible since the number of forbidden vertices is O(K) and X^(1−2/t²)≫K. The resulting paths are disjoint.

## Verification scope

[Lean](Capacity.lean) checks the fixed-degree sign, charge arithmetic, threshold and rearrangement ([axioms](Capacity.log)). The [finite controls](check_capacity.py) exercise odd prime power columns, product counts and collisions, including small tests with composite D ([output](capacity_controls.log)). Run python3 check_capacity.py with SymPy. Neither verifies the full asymptotic argument. The application still allows an unbounded receiving set and does not apply when the least split prime remains bounded.
