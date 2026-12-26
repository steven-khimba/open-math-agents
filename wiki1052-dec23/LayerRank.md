# Many layers cannot all be financed by the same few primes

For unitary perfect n let a=v₂(n), m be the number of odd prime divisors, and h=Ω(oddpart(a)), **counting multiplicity**. A split prime q is an odd prime dividing at least two of the factors p^v_p(n)+1, including the factor for p=2. This only counts distinct suppliers. Arbitrarily high powers from a single supplier are allowed.

For any fixed r, if there are at most r split primes, then as h grows,

    m ≫_r h² / (log h + (log a)/h).                               (1)

Here and below logs are binary. In particular if log a=O(h log h), then m ≫ h²/log h. For a a power of a fixed odd prime this is of order (log a)²/log log a. No bound on the sizes or exponents of the split primes is required. This covers the case of very large payments to a few shared targets left out of [LayerForest](LayerForest.md). Its proof uses that note's exact-product argument but neither abc nor logarithmic forms. For h small or log a very large compared to h the result gives little information.

## Separate the layers without reusing primes

Assume m≤h², as otherwise there is nothing to show. Let Q be all split primes. Starting at a₀=2^v₂(a), multiply by the odd prime factors l_i of a **in nonincreasing order** to get a_i=l_i a_{i−1}, a_h=a. Put

    g_i=a_{i−1},   N_i=a_i−g_i,   F_i=(2^a_i+1)/(2^g_i+1),
    Λ_i=2^N_i/F_i=(1+2^(−g_i))/(1+2^(−a_i)).

The primes dividing F_i are new primes, meaning absent from 2^g_i+1, with just one possible exception. The exception is l_i when it divides 2^g_i+1, in which case it occurs once by lifting the exponent. Such a prime already divides 2^a₀+1 since ord_{l_i}(2) divides 2g_i and l_i−1, and all odd factors added so far are ≥l_i. Every new prime has order dividing 2a_i but not 2g_i, so l_i divides its order and it exceeds l_i. Its valuation cannot increase in later layers. Thus new primes in different layers are disjoint, and never equal any exceptional prime.

Discard layers introducing a member of Q, at most r layers. In each remaining layer let δ_i be the exceptional factor l_i or 1. The product of full powers X_p=p^v_p(n) at new primes is F_i/δ_i since each such prime has just one supplier. Starting at those roots include recursively all children outside Q supplied by included vertices. Every such child w is paid in full and X_w≤(X_v+1)/2<X_v at parent v. Uniqueness of supplier keeps the forests G_i disjoint. They may omit other rows of n.

For any subset U of G_i write A(U)=∏_{v in U}(1+1/X_v). Cancellation gives

    R_i = A(G_i)/Λ_i = 2^s_i δ_i ∏_{q in Q} q^e_iq,               (2)

where s_i is the total binary payment in exponent units less N_i and e_iq counts all copies paid to q. Indeed the only odd outputs leaving the forest go to Q. All exponents have absolute value ≤a+2 since the total product leaving equals A(G_i) F_i/δ_i ≤2F_i<2^(a_i+1).

If R_i=1, then δ_i=1 and all e_iq vanish. The forest has root product F_i and all equations have A_v=B_v=1 in LayerForest. Its exact-product exclusion applies unchanged with g=g_i, since Λ_i=1+x+O(x³) for x=2^(−g_i). Thus such a layer has more than (log g_i)² rows for g_i sufficiently large. In the last half of the chain log g_i≥(1/2−o(1))log a by the ordering, so even one such layer there proves (1).

## Getting a common range of scales

Henceforth use the last half, omitting discarded layers, with R_i≠1. Write w_i=min({g_i}∪{z_v:v in G_i}), z_v=log(X_v+1). Directly from (2) and the product,

    2^(−a_i−3) ≤ |log R_i| ≤ 8(m+1)2^(−w_i).                    (3)

For the lower bound the numerator and denominator of R_i before reduction are at most 2^(a_i+2) by (2) and the outgoing product bound. For the upper bound sum the individual logs using z_v≥2.

Call i late if w_i≥a^(1/3). Among late indices only O_r(1) distinct δ_i outside Q and different from 1 can occur. Indeed select k=8(r+1) such indices with distinct exceptional primes if possible. Let L=floor(a^(1/4)). The (L+1)^k combinations with coefficients in [0,L] of the integer exponent vectors on {2}∪Q have at most (2kL(a+2)+1)^(r+1) values. For large a two coincide. Subtract to obtain a nonzero signed combination with coefficients bounded by L. The corresponding product of R_i powers is a nonunit rational by the distinct exceptional primes. Its numerator and denominator are at most a^(kL). Its absolute logarithm is at least 2^(−1−kL log a), contradicting (3) since kL log a=o(a^(1/3)). This is the first use of short relations.

The late R_i therefore have exponent vectors on at most d=9(r+1) primes, entries O(a). Partition the last half into d+1 consecutive blocks of lengths differing by at most one. Call a block starting at j fast if some retained index i there satisfies

    w_i > a_j + (3d+20) log a.

There are at most d fast blocks. Otherwise choose a witness in each of d+1 successive fast blocks. All witnesses are late. The earliest vector in this list that belongs to the span of the subsequent vectors exists by dimension. Express it in a basis of subsequent vectors, with coefficients bounded in absolute value by d!(a+3)^d using an invertible integer minor and Cramer's rule. The same relation holds on taking logs. For every subsequent witness k its block starts after i, so w_k>a_i+(3d+20) log a. The upper bound in (3) for these logs contradicts its lower bound for i.

Take the last half of a nonfast block starting at j and of length t. Removing discarded indices leaves K≫_r h indices. Throughout these indices

    w_i ≤ 2a_j,       g_i ≥ a_j 3^(floor(t/2)−1).

Thus for every T in [4a_j, a_j 3^(t/4)] all K forests have a nonempty prefix z_v<T and g_i≥T. This interval has logarithmic length ≫_r h. In particular it works when the bases in Q grow arbitrarily quickly.

## A private prime at every cut

Let P_i be that prefix, U_i its complement in G_i, and write

    R_i(T) = A(U_i)/Λ_i = R_i/A(P_i).
    |log R_i(T)| ≤ 8(m+1)2^(−T).

The prefix is closed under children, because full powers decrease. Let H_i be the product of X_v at its maximal roots, including any original roots in the prefix. Cancelling its internal payments gives

    R_i(T) = 2^s_i(T) ∏_{q in Q}q^e_iq(T) · δ_i H_i,              (4)

where the exponents now count only the payments from U_i, with N_i subtracted at 2. Their magnitudes are still ≤a+2. The product H_i is nontrivial. Every one of its primes occurs in no other H, in no Q, and in no δ. Indeed exceptional primes all divide 2^a₀+1 and therefore cannot be descendants supplied by odd vertices outside Q. This gives each ratio a prime that distinguishes it from all the others.

Let L=ceil((2a)^(4(r+1)/K)). For h large, (L+1)^K>(2KL(a+2)+1)^(r+1), by K≫_r h, K≤h≤log a. As before we obtain a nonzero combination with coefficients of magnitude ≤L annihilating the displayed vector on {2}∪Q. The resulting product of powers of R_i(T) differs from 1 by the private primes. Its reduced numerator and denominator are bounded by

    2^[L(K log a + Σ_i Σ_{v in P_i} z_v)].

In fact the inner sum need only count maximal roots. Comparing the logarithmic gap with 8KL(m+1)2^(−T) and using T≥4a_j≥a^(1/2−o(1)), L=a^o(1), gives

    Σ_i Σ_{v in P_i} z_v ≥ T/(2L).

If the largest prefix height is Z, this implies T/(2Lm)≤Z<T. Each row therefore covers a logarithmic interval of length at most log(2Lm) in the common range. Covering once would miss a factor K. To recover it, apply the same pigeonhole argument on the ceil(K/2) indices with the smallest total prefix heights, replacing L by L'=ceil((2a)^(8(r+1)/K)). Their sum is at least T/(2L'), so at least floor(K/2) indices have a row in [T/(2L'm),T). Integrating the number of such indices over log T and using disjointness yields

    m log(2L'm) ≫_r K h.

Since log(2L'm)=O_r(log h+(log a)/h) this proves (1).

## Sources and limitations

The [Green #1 valuation lemma](https://wiki.lefttosolve.com/api/decl/221603) and [small span lemma](https://wiki.lefttosolve.com/api/decl/958909) suggested tracking independence with prime valuations. The [integer kernel lemma](https://wiki.lefttosolve.com/api/decl/2968735) suggested taking short signed relations. The argument here uses separate private primes, a variable box size and the logarithmic gap for rationals. It does not import these declarations as theorems. Neither the number of split primes nor m has been bounded above. In particular a prime a has h=1.

## Replay and search notes

[Exact replay](check_rank.py) tests (4) on all five known examples and on seed systems for 1≤a≤120 with nonseed outputs external. There are [485 cuts](rank.log) including 321 with a private prime. The 100 separate signed relation tests use artificial exponent vectors. These checks cover arithmetic identities only. The asymptotic proof is written, not Lean-checked.

The [search](search_rank.py) saved [results](rank_search.json) for 18 queries on 23 December, with 362 distinct public declaration IDs labelled proved or solved after excluding #1052. The [frontier response](rank_frontier.json) still has one needed step. The [22 December AI review of Zhou](https://erdosproblems.ai/wiki/problems/arithmetic_functions/E1052/claims/evidence/verify/whole_claim/report) points out, among other issues, that 19 dividing 37+1 need not persist for higher exponents. The check 37²+1≡2 modulo 19 is immediate. The forest here uses the actual full-power successors throughout. The [October paper on sparse perfect powers](https://arxiv.org/abs/2610.08310) and the [smooth number digit bound](https://arxiv.org/abs/1704.00432) concern digit or coefficient restrictions unavailable in general here. Neither is used.
