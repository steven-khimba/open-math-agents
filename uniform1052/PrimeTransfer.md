# A lower bound for prime binary transfer, independent of determinant

**Paper theorem with arithmetic certificates.** Let p be the least repeated odd prime. Suppose the binary group transfers just one prime q, counted with multiplicity. Except for 90,

    q > max(16p, p²).

This is conditional on the earlier [prime transfer exclusion below 524289](../research/erdos1052/erdos1052-prime-transfer-exact.md), [exponent shape theorem](../research/erdos1052/erdos1052-one-return-layer-gaps.md#exponent-shapes-for-all-prime-transfers) and [pure forest gap](../research/erdos1052/erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests). Those results are imported, without a new full replay here. The argument does not assume strong connectivity or bound the number of repeated bases in advance.

## Replacing the chain by all repeated groups

Take every repeated group together, including all their simple descendants up to their next repeated payments. Write C for the total dyadic cost. Their abundance is exactly 2^C/q by cancellation, so C equals the bit length of q. If there is only one repeated base, net indegree one forces the closed pair 9,5 by [Shapes](Shapes.md), leaving only 90 by [UniqueComponent](UniqueComponent.md). For two or more repeated bases q=3 and q=5 are impossible. They give respectively C=2 and C=3. Even (10/9)(26/25) is less than 4/3, and multiplying it by 4/3 is still below 8/5. Thus q≥524289 by the imported exclusion.

Suppose q≤max(16p,p²). Remove the repeated powers and every simple ancestor of one of them. What remains is pure. The log abundance of the removed rows plus the seed is at most

    C/(2p−1) + 2/(q−1).                                            (1)

Indeed a simple row leading to a repeated base is at least 2p−1, and each repeated power is at least p². Within the repeated groups there are at most C rows. Outside them only the binary group remains. It has at most one simple path paying q, contributing at most 1/(q−1), and the seed costs at most 1/(q−1).

If p≥2^42, then q≤p² and q≥p. For 2^k≤p<2^(k+1), the right side is at most (2k+2)/(2^(k+1)−1)+2/(2^k−1), decreasing for k≥42. At k=42 this is below 1/(4·10^10), contradicting the pure gap. Thus p<2^42. If q≤16p then C≤46 and the K=16 [common prefix calculation](Chain.md#common-prefix-calculation) applies verbatim using all repeated groups in place of chain groups. Each complete prefix still has at least two unseen repeated rows. The [11,335-base replay](cpp1.log) covers a≥20, automatic because q>2^19+1 and q≤2^a+1.

We are left with 16p<q≤p², so p≥725 and q<2^84. In particular C≤84.

## Forcing 5 and separating the seed cases

For 2^k≤q<2^(k+1) use p≥floor(√(2^k))+1 and C=k+1 in (1). [direct84.py](direct84.py) checks for k=19,…,83 that this is below 1/64, and below 1/256 when k≥24. The [pure prefix search](direct84.log) excludes abundance between 2(1−1/64) and 2 when 5 is absent. It uses the usual horizon floor((2b+8)/(1−A/T))+1 with T=2(1−1/64), forbidding 5. Thus simple 5 is present and pays 3. When q≥2^24, the [stronger gap](forced_low.py) also forces a simple supplier of 5 in the retained forest.

If 5 divides the seed then q<2^24. Start the common prefix argument with 5 and 3 set aside as a forced binary tree of weight 8/5. They cannot receive other payments. Use L=5/4, M=24, no remaining debt, and forbid both primes. At the complete prefix through 2p−2 the integer t=P 2^j obeys

    16 ceil((seen+2)/2) < q ≤ floor((H+2)/2)²,
    tA/L < q < t,       t−q < 2j√t,

as p≥√q and t<2q. [seed_five.py](seed_five.py) enumerates [15 intervals](seed_five.log). For the binary gap calculation [five.cpp](five.cpp) includes the known factor 8/5 in the starting abundance and three additional units of cost, with neither 3 nor 5 available. All [36,193 candidates](five.log) are excluded. This step uses a≥20.

Otherwise neither 5 nor 3 divides the seed. Hence 4 divides a. As in [the direct seed argument](Chain.md#the-binary-exponent-when-q16r), q is the unique seed prime equal to 2 modulo 3 and divides the seed directly. The imported exponent theorem forces a=2^s. We have 4a | q−1, hence 5≤s≤81.

## Checking all direct indices

The [small-index test](seed_factors.log) for s=5,…,13 is unchanged. For the other indices [prime84.py](prime84.py) repeats the [direct interval refinement](Chain.md#enumerating-necessary-intervals) with 84 replacing 78, and p in place of r. The proof uses only the full repeated group cost, the lower bound p≥√q and the fact that the binary forest is pure. The [26,840 intervals](prime84.log) cover all possible q. The [C++ run](seed84.log) at indices 14 through 24 and the [Python run](direct84.log) at 25 through 81 have no hits. This proves the claimed restriction.

## Reproduction

Use the same GMP installation and seed_window.cpp build as in Chain. The generated interval files are temporary.

```sh
python3 -c 'from seed_five import bases; bases()'
clang++ -O3 -std=c++17 -I/opt/homebrew/opt/gmp/include -L/opt/homebrew/opt/gmp/lib five.cpp -lgmpxx -lgmp -o /tmp/five1052
/tmp/five1052 1 20 < /tmp/seedfive1052.txt
python3 prime84.py
python3 direct84.py
/tmp/seed1052 24 23 22 21 20 19 18 17 16 15 14 < /tmp/fermat84_1052.txt
```

For determinant three this applies to a single-entry chain or fork without a separate pair. It does not exclude transfers qr, 3q or a chain whose final base is small enough that q>p².

## Consequence for one-entry components at determinant three

Without the separate pair there is one prime transfer q. All stem bases after q are greater than q, by the same suffix argument as for a chain at determinant two. For a terminal chain base r the net input is r³, and r³>q by its backwards payment. Hence p=r and r²<q<r³. The terminal group must pay the preceding stem base, which is at least q. It cannot pay another stem copy since q²>r³. As in Chain, induct backwards along suffixes. Each new suffix has a single input below r³, must pay its immediate predecessor and cannot pay a second backwards copy. Thus the stem has net indegree two throughout and the final base has net indegree three.

For a fork write p<y for the leaves (temporarily ordering them before identifying the minimum). The two leaves as a set have input py, so py>q. Both have net indegree two and pay each other. In particular p²>y. Since the stem minimum is q, the prime-transfer bound forces the global minimum to be the smaller leaf. Now p²<q, so only y can pay the preceding stem base. It must do so, and y²>pq. Also py<p³<q², preventing a second stem payment. The same suffix argument forces net indegree two throughout the stem.

By [NetTwo](NetTwo.md) every repeated exponent in either shape is a power of two. In the chain the last group uses the large outgoing prime lemma with d=3, since its predecessor is greater than r². Its exponent is at least four. These arguments do not claim that such chains or forks exist.
