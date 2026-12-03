# The exact rational gap between two nonnested forests

Compare two ordinary supplier forests with the same fixed set S of permitted repeated odd recipients. Each ordinary child has at most one supplier in each forest, all ordinary children are smaller than their parents, and all odd children outside S are included. The forests may be finite or infinite. At a numerical cutoff Y, let F₁,F₂ be their prefixes and let C=F₁∩F₂. The intersection is downward closed, because a shared ordinary label has the same shift and hence the same ordinary children on both sides.

For i=1,2 define:

- D_i=F_i\C, its vertices that differ;
- R_i, the product of divergent roots, meaning the vertices in D_i with no parent in D_i;
- L_i, the product of common ordinary children of divergent vertices;
- W_i, the product of binary and repeated receipts of the divergent vertices.

Each vertex in L_i is a frontier root of C. All products are 1 when empty. Let L=gcd(L₁,L₂) and G=gcd(W₁,W₂). The ratio of the two prefix gains in lowest terms is exactly

    (W₁/G)(L₁/L)R₂
    ----------------.                                            (1)
    (W₂/G)(L₂/L)R₁

Indeed ordinary factors within each divergent component cancel. The only remaining ordinary numerator factors in that component are the shared children L_i, and the denominator is R_i. After taking the ratio, the remaining ordinary primes on the two sides are disjoint: common children are disjoint from divergent labels, the divergent sets are disjoint, and the shared-child gcd has been removed. The palette and 2 are disjoint from all ordinary labels. This also proves that the ratio differs from 1 whenever the two prefixes differ.

If each forest has gain at most 2, the positive rational (1) has height at most

    2 R₁ R₂ /(G L).

This follows from W_i L_i/R_i=ρ(D_i)≤2. Thus for unequal prefixes,

    |log(ρ(F₁)/ρ(F₂))| ≥ G L/(2 R₁ R₂).                          (2)

The separation depends on the active divergent frontiers, not on the product of shifts of all differing vertices. In particular very long divergent chains do not automatically weaken it. Shared inputs used on both sides and common binary or repeated expenditure improve the separation.

## Fixed repeated budgets remove an entire frontier product

Suppose the odd repeated product spent by either forest is bounded by H. In (1), at least one of W₁/G,W₂/G has no remaining factor 2 and is therefore at most H. The other side of (1) is at most twice the corresponding numerator or denominator, because both divergent gains are in [1,2]. Consequently

    |log(ρ(F₁)/ρ(F₂))|
       ≥ 1/[2H max{(L₂/L)R₁,(L₁/L)R₂}].                       (3)

When both sides consume the same common roots, L₁=L₂ and the bound is just 1/(2H max(R₁,R₂)). If each side has at most one divergent root, only the larger divergent terminal appears. Arbitrarily many intervening ordinary labels are allowed.

## Quantitative constraint on agreement after a disagreement

For a fixed palette S, the log gain above Y is uniformly O_S((log Y)^(|S|+1)/Y) in either forest. To see it, cover high vertices by paths starting from ordinary leaves x, whose shifts have support in {2}∪S. There are O_S((log Y)^(|S|+1)) potential leaves ≤Y, and the high part of each path contributes O(1/Y) by geometric ancestor growth. The potential leaves above Y, counted in dyadic shells, have total path gain O_S((log Y)^(|S|+1)/Y) by the same smooth-label count.

If the full gains differ in log by at most δ, (2) therefore implies, at every distinct cutoff,

    2 R₁ R₂/(G L) ≥ 1/(δ + C_S (log Y)^(|S|+1)/Y).             (4)

Under a fixed repeated budget one can replace the left side by 2H max{(L₂/L)R₁,(L₁/L)R₂}. For a fixed-core finite witness compared to its stabilized limit, δ=log(1+2^(−a))≤2^(−a). At Y≤2^a the weaker earlier discrepancy bound used the product of all shifts of differing labels. The present bound uses the frontier, its shared children, and the exact binary and repeated cancellation.

In particular suppose the supports already disagree below Z but have no further disagreement in (Z,Y]. All of the data R_i,L_i,W_i in (1) remain unchanged throughout that interval. Later common parents cannot consume an earlier divergent vertex, as closure would make it common. Thus an agreement interval following a divergence must end once Y/(log Y)^(|S|+1) exceeds a suitable constant times the fixed reduced frontier height, provided the full-gain discrepancy is smaller than the rational gap. For equal full gains, a fixed small frontier height cannot be followed by an arbitrarily long agreement interval.

This localizes the possible failure of nesting: low discrepancies must either carry large frontier height or be followed by additional disagreements. It does not show that either forest's entire support embeds in the other.
