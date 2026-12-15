# A height bound using the union of repeated-prime intervals

Use the [simple closing predecessor](pruning.md) J, with k≤s+1 rows and 2^s<M. All logs except ln are binary. For r=2 or 3 take the union of intervals

    [r log q, min(e log q, log p)]

over q^e in J receiving an odd factor from a smaller row of J. Omit empty intervals. Let W_r be its length measured with dh/h, so exp(W_r)≤∏_{e>r}(e/r). Overlap costs nothing extra. Then, **elementarily**,

    log p ≪ log(2M) min(2^(k/2) exp(W₂), (153/100)^k exp(W₃)).   (1)

With the earlier [closed-run inputs](../frontier-new/spacing.md), including abc, this gives

    a ≪ M^(5/8) + log(2M) min(M^(1/2) exp(W₂), M^(log₂ 1.53) exp(W₃)).

In particular if W₃=0, even with arbitrarily many squares and cubes, a≪M^(5/8) since 1.53^8<32. More generally an unbounded sequence with M=O(a^β), β<8/5, requires

    W₃ ≥ (1−β log₂ 1.53) ln a − O(log log a),
    W₂ ≥ (1−β/2) ln a − O(log log a).

The intervals are not known to be sufficiently short. These are constraints on a hypothetical family with controlled peak, not an upper bound on the peak.

## Thresholds

Sort the full rows below p, then append p as a sentinel. Write H_i for their logs. At X=2^H_i take the rows of J below X. The complement includes the supplier of p since any odd supplier y satisfies y+1≥2p. By the [subcut identity](../audit-new/universal-cut-review.md), the reduced half-abundance is U R / V with U≤M a power of two, R precisely the product of odd payments from below X into J at or above X, and V>UR an integer. For an empty cut use 1/2. Its shortfall is at most (M+k)/X by the reciprocal product inequality and d/O≤M/p. Consequently

    X ≤ (M+k)(MR+1),      H_i ≤ B+log R,   B=log((M+k)(M+1)).

Every donor j<i contributes at most H_j bits, because the odd part of x_j+1 is below x_j. Every recipient is repeated, since its prime base is smaller than the donor. This is the lower-side counterpart of the [upper-cut height method](../../research/erdos1052/erdos1052-upward-supplier-height.md).

## Compressing the occupied intervals

Put F(h)=h exp(−∫du/u), integrating over the union up to h. Thus F is nondecreasing, F(h)/h is nonincreasing, and F is constant on each interval. Set T_i=F(H_i) and pad nonpositive indices with zero. Whenever a donor j pays to a recipient at height h≥H_i, we have

    T_i ≤ F(min(h,log p)) ≤ F(r log q) ≤ r T_j.

The same applies at i+1 if the recipient lies at or above that threshold. Scale the threshold inequality by F(H_i)/H_i. This replaces H_i by T_i, each donor bound by at most T_j, and the error by at most B. A payment of at most H_i/3 becomes at most T_i/3.

For r=2, either T_i≤2T_{i−2} or only the previous row can pay, giving T_i≤T_{i−1}+B. Hence T_i+3B≪B(√2)^i by induction.

## Threefold reach and the next threshold

Take r=3 and put Y_i=T_i+3B. Call i exceptional when

    Y_i > max(1.5 Y_{i−1}, 2 Y_{i−2}, 3 Y_{i−3}).

Then only i−1 and i−2 can pay and Y_i≤Y_{i−1}+Y_{i−2}. If i is not the final index, we claim

    Y_{i+1} ≤ 3 Y_{i−2}.

Otherwise i−2 cannot pay beyond the row at i. If it pays that row q^e, then T_i>2T_{i−2} implies H_i>2H_{i−2}, so e≥3. Two copies would require H_{i−2}≥2 log q, giving T_i≤F(3 log q)≤1.5T_{i−2}, impossible. Hence its payment is at most H_i/3. The scaled inequality T_i≤B+T_{i−1}+T_i/3 contradicts exceptionality. This proves the claim, including when i−2 does not exist.

Set λ=153/100 and C=116/100. For i≥1 prove Y_i≤Aλ^i at regular indices and Y_i≤CAλ^i at exceptional ones, starting with A=3Bλ² for indices −2,−1,0. A step after an exceptional index is automatically regular and has ratio at most 3C/λ³≤1 by the claim. Otherwise the preceding index has the regular bound. For a regular step the possible ratios are bounded by 1.5/λ, 2C/λ² and 3C/λ³, each at most one. For an exceptional step the ratio is at most 1/λ+C/λ²≤C. This induction allows alternating exceptional indices. Using H_i≤exp(W_r) T_i at the sentinel proves (1).

[Heights.lean](Heights.lean) checks the cut arithmetic and the numerical induction inequalities. The combinatorial and real-variable steps above are paper arguments.

[Envelope.lean](Envelope.lean) checks the real induction for the normalised sequence at all indices given the two recurrence hypotheses. Put f(i)=Y_{i−2}/(Aλ^(i−2)). The extra initial value at i=3 is ≤1 because T₁≤B and 4B≤Aλ. For a finite sequence one may append zeros since all values are nonnegative. This does not formalise the derivation of the recurrence.

The [flow countermodel](../mass-new/cut_expansion_countermodel.md) only concerns abstract capacities. In applying a fixed threshold X to the predecessor, admissible removed sets must consist of rows ≥X. All low rows belong on the source side together. Thus even the pairwise flow interpretation in that note needs its stronger stated assumption on all separating cuts. The recurrence instead uses ordered physical rows and their exact prime-power destinations.
