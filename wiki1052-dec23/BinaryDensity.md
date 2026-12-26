# A binary density bound for one supplier at a time

All logs are binary. The finite computations in [JointPrefix](JointPrefix.md) tested inverse subset products up to 4096 bits. Here is an all-precision restriction. It uses no table of Mersenne primes and no abc input. It applies to a single row even when other rows are unrestricted.

## Finite lemma

Let C be a positive odd integer, R a nonzero signed odd integer, and q_i=b_i 2^t_i−1≥3 with b_i odd positive and t_i positive integers. Repetitions are allowed. Assume

    C ∏ (1−b_i 2^t_i) ≡ R mod 2^v.

Let J≥1 be an integer with

    log(C |R| ∏ b_i) ≤ J.

Assume C>|R|, or that C times the product of q_i with t_i≤J exceeds |R|. Write L=floor(log(v/J)/4) and m=# {i:t_i<v}. If L≥16 then

    L(L+1)−240 ≤ 96 m.                                          (1)

More locally, put f(x)=x for x<1 and f(x)=2^(−x) for x≥1. For every integer 16≤j≤L, put d=4j, B=J 2^d and λ=d/B. Then

    Σ_{t_i<B} f(λ t_i) ≥ d/32.                                  (2)

Thus forcing a small signed rational residue costs at least order log²(v/J) factors when v/J grows. The hypothesis on the initial product prevents the trivial case of an exact constant with only factors starting beyond the precision.

## Proof by an empty interval of exponents

Suppose (2) fails. Absorb the factors with λ t_i<1 into C, keeping signs, to obtain X. Since B/d>J,

    |R| < |X| ≤ 2^(J+B/32) < 2^(B/8).

All other factors with t_i<B will be called large. Modulo 2^B we have

    X ≡ R Σ_n (∏ b_i^n_i) 2^(n·t),

where the sum ranges over nonnegative integer vectors on the large factors with n·t<B. This is the finite geometric series identity modulo 2^B. If all large factors have t_i≥B/8, including if there are none, then X≡R mod 2^(B/8). To exclude a wrap of opposite signs, use |X|+|R|≤2^(J+B/32+1)<2^(B/8). This contradicts |X|>|R|.

Hence some large t_i<B/8. Repeating this single coordinate produces a term with B/8≤n·t<B/4. It will ensure that a partial sum is too large to equal X even if X and R have the same sign.

As in [ScaleDensity](ScaleDensity.md), convexity gives −log(1−x)≤2x on [0,1/2]. Thus

    Σ_n 2^(−λ n·t) ≤ ∏ (1−2^(−λ t_i))^(−1) ≤ 2^(d/16).

There are at most 2^(3d/4) vectors with n·t≤B/2, since each contributes at least 2^(−d/2). Each has Σ n_i≤d/2, so |R|∏ b_i^n_i≤2^((d+1)J).

Choose an integer k in [B/4,B/2] such that no n·t lies in [k−w,k), where w=(d+1)J+d+3. This is possible since each vector removes at most w choices, and

    w 2^(3d/4) ≤ (8j+4) J 2^(3j) < B/4

by 4(8j+4)<2^j for j≥16. Let Y be |R| times the sum over n·t<k. The repeated-coordinate term and the empty interval give

    |X| < 2^(B/8) ≤ Y ≤ 2^(3d/4+(d+1)J+k−w) < 2^(k−1).

But sign(R) X ≡ Y mod 2^k, impossible. The width w accounts for both coefficient sizes and carries from repeated equal degrees. This proves (2). For each t_i the arguments λ t_i decrease at least geometrically by a factor ≤2/3 from one scale to the next. The sum of f is at most 6 by the two geometric sums in ScaleDensity. Summing j/8 proves (1).

## Application to unitary perfect numbers

For any odd full power X=p^e in n put v=v₂(X−1)≥2, so X+1 has exactly one factor of two. Use any subset of odd prime factors of (X+1)/2 with their chosen multiplicities and write

    (X+1)/2 = C ∏ q_i,       q_i=b_i 2^t_i−1,   t_i=v₂(q_i+1).

Apply the lemma with precision v−1 and R=(−1)^number_of_factors, because (X+1)/2≡1 mod 2^(v−1). If C>1 take J=max(1,ceil(log(C∏ b_i))). If C=1 and the minimum t_i is unique, that minimum must be ≥v−1 whenever v≥3 and all t_i≥2. Indeed the sign is positive modulo 4 and the first changed bit cannot cancel. In particular a nonempty product of distinct Mersenne primes alone must have an even number of factors, all of index ≥v−1. For other cases with C=1 include the smallest t_i in J by taking a maximum.

For p dividing 2^a+1 one has v−1≥v₂(a) by the order of 2. Choose the assigned nonseed children as in [SparseComplement](SparseComplement.md), so these sets are disjoint. With J_p as above, sum (1) over any such nonempty rows where it applies, using precision v₂(a). If L_p=floor(log(v₂(a)/J_p)/4)≥16, then

    Σ_p (L_p(L_p+1)−240) ≤ 96 · #{nonseed children with t_i<v₂(a)}.

This is a row-by-row restriction. It does not charge a child once per possible supplier.

## Limiting consequence

In the setting of [JointPrefix](JointPrefix.md) with bounded n/8^a and bounded seed count and v₂(a)→∞, *each* seed with a nonempty stabilising set of Mersenne indices has ≫(log T)² such indices below T, for every sufficiently large T. Indeed C and ∏ b_i are uniformly bounded there. One fixed index in that row allows a fixed J. For fixed T take precision T late enough that all indices below T have stabilised. Only boundedly many non-Mersenne children can contribute. In particular a nonempty finite stabilising set on a row is impossible.

More generally if an infinite strictly increasing sequence t_i has a nonzero rational 2-adic product ∏(1−2^t_i)=R/C, take odd C>0 and signed odd R. Choose J to include a long enough fixed prefix to satisfy the size hypothesis. Truncation then gives (1) at every precision. This is a binary analogue of the real-product result. It also applies when just one seed has infinitely many stabilising indices in [MovingPrefix](MovingPrefix.md), regardless of v₂(a), since its binary equation is linear with nonzero constant product C₀ and nonzero multiplier c₁.

The estimate permits dense index sets. It gives no finiteness proof for #1052.

## Paying for the first index, including coincidences

Here is a version that needs no information on the first child index. Put w=v₂(a)≥4 and use distinct assigned nonseed primes q_i per seed p. Let s be the number of seeds, E=max(0,log(n/8^a)) and

    D_p = log C_p + Σ_i log b_i,

where C_p is the unassigned odd remainder of (X_p+1)/2. Call a seed counted if C_p>1 or some child has t_i≤w/2. Let r count these seeds. Write M for the number of simple nonseed Mersenne primes. Then for r>0,

    M + E + s ≫ r · log²(2 + wr/(E+s)).                         (3)

The constants are absolute. Uncounted seeds have even numbers of children, all with t_i>w/2, by reduction modulo 4. In fact for those seeds all t_i≥w−4D_p−2, as shown below. This alternative is important when an entire row starts late.

**Carry cost.** Suppose C_p=1 and the least index is t<w. If t≥2 the number of children is even. Set l=min(t,w−t). Reduction of the product modulo 2^(t+l) leaves only constant and linear terms, hence

    A = Σ_{t_i<t+l} b_i 2^(t_i−t) ≡ 0 mod 2^l.

Since A>0, the last l bits of A−1 are ones. Subtract one from an odd summand at the minimum before adding. This loses one binary one. Subadditivity of popcount yields

    l+1 ≤ Σ_{t_i<t+l} popcount(b_i).

The b_i=1 terms correspond to distinct prime indices, so at most ceil(l/2)+1 can occur, counting the exceptional index 2. Every other term has popcount ≤2 log b_i. Thus l≤4D_p+2. For t=1 this last inequality holds trivially. This argument also covers repeated *indices* on distinct non-Mersenne children.

Consequently on every counted seed we may take J_p=ceil(4D_p+2) in (1). When C_p=1 a child with t_i≤J_p is guaranteed. To bound the total cost, use the [seed accounting](SeedExpansion.md) and [size identity](ScaleDensity.md), with H the product of odd successor parts h_q on nonseeds and V the excess on seeds. We have log(VH)≤E+2s. Each b_i≤h_q, and X_q/q≤2h_q. If h_q=1 then X_q=q is a Mersenne prime, so X_q/q≤h_q² in all cases. Therefore

    Σ_p D_p ≤ log V + 3 log H ≤ 3(E+2s).

At least half the counted seeds have J_p≤54(E+s)/r by averaging. Their child sets are disjoint. Applying (1) at precision w gives (3) when wr/(E+s) is sufficiently large, since at most (E+2s)/log 3 nonseeds are not simple Mersenne primes. For bounded wr/(E+s) the term s suffices.

In particular if E=O(s) and a positive fraction of seeds are counted, w→∞ forces M≫s log² w. If instead M=o(s log² w) and E=O(s), all but o(s) seeds must have C_p=1 and all assigned indices at least w−o(w), by the carry cost and the total bound on D_p. Their child counts are even. A seed cannot have zero children in this last case, since (X_p+1)/2>1.

## Distinct valuations on seed primes

One more consequence applies when w→∞, s→∞ and E≤ηs for fixed 0≤η<log 3−1. If M=o(s log² w), then at least

    (1−(1+η)/log 3−o(1))s

different seed primes p have pairwise distinct values v₂(X_p−1)−1 that are themselves Mersenne prime indices ≥w. Indeed the size identity now has C=s in the notation of ScaleDensity, so log H≤E+s. At most (E+s)/log 3 seed rows can have even one assigned child that is not a simple Mersenne prime. Discard those and the o(s) counted seeds. For each remaining row all the indices are distinct, and the number of children is even and positive. The unique first bit gives exactly v₂(X_p−1)=1+min t_i. The minima are distinct across the rows.

In fact **every one of these exponents e_p is odd**. Every odd prime divisor of X_p+1 is a Mersenne prime and hence 3 modulo 4. An even exponent is impossible since −1 is a nonsquare at each such prime. Factoring X_p−1 then gives v₂(p−1)=v₂(X_p−1) exactly.

It follows that order s of the underlying seed primes satisfy v₂(p−1) ≫ s log s. Discard indices below c s log s for sufficiently small fixed c by the elementary prime counting bound π(x)=O(x/log x). No comparison between s and log a is required.

## Verification

[Lean](BinaryDensity.lean) checks signed congruence separation and the empty-interval size inequality ([output](BinaryDensity.log)). [Exact controls](check_binary_density.py) exercise finite geometric expansions with repeated factors, both signs, first bits and carry costs ([output](binary_density.log)). The density theorem and its applications are written proofs.
