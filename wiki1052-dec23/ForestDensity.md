# A large split or a long chain of nearly complete payments

Let n be unitary perfect, a=v₂(n), and m the number of odd bases. Write X_p=p^v_p(n), X_p+1=2^t_p h_p with h_p odd, and z_p=log(X_p+1). All logs are binary. A payment p→q between odd bases has size P_pq=q^v_q(X_p+1)>1. By unitary perfection it divides X_q.

Fix 0<ε<1, put T=a^(1−ε), and consider only suppliers with z_p<a/2. For sufficiently large a at least one of the following holds.

1. Some payment satisfies both log P_pq>T and log(X_q/P_pq)>T. In particular q is repeated and substantial parts of its full power come from separate sources.
2. There is a directed path on distinct odd bases with at least

       c_ε (log a)(log log a) / (m log log log a)

   **vertices**, for a positive constant c_ε. Every edge satisfies log P_pq>T and log(X_q/P_pq)≤T. A one-vertex path is allowed when the bound is small.

For m=O(log a), in the absence of the first alternative the required path length grows at least as log log a / log log log a. More generally the length tends to infinity if m=o((log a)(log log a)/log log log a). No restriction on n/8^a or the number of seed factors is imposed. The proof gives a count of ancestor pairs, not just the longest path.

## Choosing the forest

Assume the first alternative fails. Include every edge of size greater than T in logarithms from the indicated suppliers. At most one enters each q: every other payment divides X_q/P_pq. Along a directed cycle write C_q=X_q/P_pq for the unique preceding p on the cycle. Then

    1 < ∏_{cycle p} (1+1/X_p) = ∏_{cycle p} ((X_p+1)/P_pq) / ∏_{cycle q} C_q.

The numerator is an integer and the denominator at most 2^(mT). Hence the product exceeds one by at least 2^(−mT). On the other hand the excess is at most 2m/min X_p on the cycle, by bounding one minus its reciprocal by Σ 1/(X_p+1) and the product by 2. Thus some cycle member has log X_p≤mT+log(2m). Each step increases log X by at most T since P_pq≤(X_p+1)/2≤X_p. All cycle members therefore have log X≤2mT+log(2m).

Delete all cycle edges. The result is a forest because indegree is at most one. For each retained edge put C_q=X_q/P_pq. At each p with z_p<a/2 write

    X_p+1 = 2^t_p U_p ∏_{children q} (X_q/C_q).

The log of U_p is bounded by mT plus the cost of a possible deleted cycle edge. Also log C_q≤T. In particular

    Σ_{z_p<a/2} log U_p + Σ_{retained edges} log C_q ≤ 8m²(T+1) = E.       (1)

No bound on U_p is required for suppliers beyond the cutoff. A child always satisfies z_q≤z_p+log C_q, since X_q≤C_q X_p. Thus any descendant has z at most the initial z plus E.

## A bound on the number of ancestor pairs

Put D=log a, L=log D. Let N₀ be the number of ordered pairs (p,q) with q a forest descendant of p, counting p itself. We prove

    N₀ ≫_ε D L/log L.                                                     (2)

Suppose on the contrary there is a sequence with N₀=o(D L/log L). Then m≤N₀≤D² eventually. The argument extends [the two-level expansion](SeedExpansion.md) to a forest of arbitrary depth.

Choose a dyadic scale B in [a^(1−ε/2), a/4]. Among these order εD choices one can achieve both

    Σ_{z_p<2B/L} z_p = o(B),
    Σ_{B/L≤z_p<B} #{descendants of p including p} = o(L).

Indeed a row contributes at most 4/L in total to the first sum divided by B, by summing geometrically over B. A pair contributes at most 1+log L times to the second. The average of the first normalised sum plus the second divided by L tends to zero.

Take the prefix z_p<B, whose abundance ratio starting at 1/2 is strictly below 1 with deficit at most (m+1)2^(−B), as in SeedExpansion. Absorb the rows with z_p<B/L and all their descendants. All absorbed rows have z_p<2B/L by (1), so they belong to the prefix and their sizes sum to o(B). Write the reduced initial ratio as U/W. Then

    log U, log W = o(B),    log oddpart(U)≤E.

In fact every retained outgoing payment of an absorbed row cancels against the full child power by closure and indegree at most one. Only the U_p can leave odd numerator factors.

Call the other prefix rows active. The union of the subtrees rooted at active rows has o(L) vertices. Every vertex of this union satisfies z_p<B+E<a/2, even if it is not itself in the prefix. Some absorbed rows can occur as descendants here. Their abundance factors are already included in U/W and are not included a second time.

## Separating the small descendants

On the union of subtrees put b_p=max(0,log(B/z_p)). Choose D^(1/2)≤g≤D^(3/4) so that

    Σ_{b_p≤g} b_p = o(g).

Indeed the integral of the sum divided by g against dg/g is at most the number of vertices, over a range of logarithmic length of order L. Keep the active rows and follow edges while b_p≤g, stopping before each first excluded child. Active vertices have b_p≤log L and no excluded vertex can have an active descendant since B 2^(−g)+E<B/L. Thus the retained subforest covers all active rows and each component starts with an active vertex. Call the first excluded children boundary vertices. Their z values are below B 2^(−g).

For each retained vertex p write y_p=1/(X_p+1). The exact substitution is

    y_p = 2^(−t_p) / U_p · ∏_{all children q} C_q
          · ∏_{boundary children q} 1/X_q
          · ∏_{retained children q} y_q/(1−y_q).                        (3)

Here "all children" refers to the forest after cycle deletion. The positive product we need to approximate is F=∏_{active p}(1−y_p)^(−1)≤2, with 0<W−UF≤W(m+1)2^(−B).

## Recursive positive expansion

Process retained vertices from roots to leaves. If the parent passed down exponent r (zero at a root) and e is 1 on active vertices and 0 otherwise, the local factor before substitution is

    y_p^r (1−y_p)^(−r−e)
        = Σ_{v≥0} binom(r+e+v−1,v) y_p^(r+v).

For r+e=0 use only v=0 with coefficient 1. Truncate at v≤floor(8B/z_p). In (3) substitute for each y_p^(r+v), passing the exponent r+v to each retained child. Indegree one ensures a single incoming exponent. Summing the truncations along any ancestral path bounds every passed exponent by

    M=ceil(8m 2^(max retained b_p))=2^o(g),

since the maximum is at most the sum in the choice of g. Take the maximum to be zero for an empty forest. Replacing the maximum by g would lose too much in the boundary denominator below.

Let F₀ be the resulting finite sum. At a local truncation the omitted fraction of the full positive series is at most

    2^(−4B) (1−2^(−z_p/2))^(−r−e) ≤ 2^(−4B+M+1)

since z_p≥2. This bound uses the unexpanded true values y_p, so the subsequent exact substitutions preserve it. Performing one vertex at a time across the current positive summands, each step loses at most that fraction of the current total. Thus 0≤F−F₀≤2^(−3B) eventually, since M=o(B) and m≤D².

Before collecting terms the count N satisfies

    log N ≤ Σ_{retained p} log(1+8B/z_p) ≤ Σ_{retained p}(4+b_p)=o(g).

A common odd denominator is

    Q = (∏_{retained p} U_p)^M · (∏_{boundary q} X_q)^M,
    log Q ≤ M (E+mB 2^(−g)) = o(B 2^(−g/2)).

The products of C_q powers have log at most M E, and the log of the binomial coefficient product is at most m(M+1). These too are o(B 2^(−g/2)), using E/B≤8m²(1+a^(1−ε))/a^(1−ε/2).

Finally QUF₀ consists of N terms c_i 2^(−k_i) with k_i integral, c_i positive integers and log c_i≤R=ceil(B 2^(−g/2)). Move the binary factor of U into the exponents. Each term forbids at most R+ceil(log N)+2 integer shifts j with 0<k_i−j≤R+ceil(log N)+2. The total is o(B), so some 0≤j≤B/4 makes Q 2^j U F₀ an integer plus a remainder in [0,1/4]. The strictly larger integer Q 2^j W gives

    3/4 ≤ Q 2^j (W−UF₀) ≤ Q 2^(B/4) (W(m+1)2^(−B)+U 2^(−3B)) = o(1).

This proves (2). Since N₀ is the sum over vertices of their numbers of ancestors, each bounded by the maximum path length in vertices, the stated alternative follows.

## Many different starting vertices

In (2) one can replace N₀ by

    N₁ = Σ_p min(L, number of descendants of p including p).

Indeed N₁≥m. Use this truncated count in the averaging step as well. If the selected band has truncated sum o(L), no summand can have reached L, so the actual count in that band is identical. Every subsequent estimate is unchanged.

Consequently, under the sparse hypothesis m=o(D L/log L) and with no split as in alternative 1, there are ≫_ε D/log L different starting vertices for paths of length at least r=floor(c_ε D L/(2m log L)) in vertices, where c_ε is a lower bound constant for N₁. To see this, the vertices whose longest downward path has fewer than r vertices contribute at most mr to N₁. Even without truncation a given descendant has at most r such ancestors, since all its ancestors lie on a single path. Each remaining vertex contributes at most L.

One can also choose ≫_ε D/(r log L) pairwise vertex-disjoint such paths of exactly r vertices. Greedily choose a deepest remaining start and one of its paths. A competing start with an intersecting path must be an ancestor of the chosen start, at distance at most r−1, because there is no deeper remaining start. Discard these starts, at most r including the chosen one, and continue. All surviving paths avoid the chosen path. For large a in the sparse regime r tends to infinity, so this gives ≫_ε m/L disjoint paths, and ≫_ε D/log L vertices on the disjoint paths.
