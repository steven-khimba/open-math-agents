# A slower recurrence for arbitrary self-returns

All logs are binary. For any odd prime-power row p^e of a unitary perfect number, consider its simple descendants, reached through odd vertices of exponent one after leaving p. They form a forest since each simple prime has a unique supplier. Select any m≥1 distinct returning vertices, and at each select any positive number h_i of the available p copies in its successor. Sort by increasing h_i, breaking ties arbitrarily. Put

    H_i = h_i log p,      B_i = (e − Σ_{j≥i} h_j) log p,
    B_{m+1} = e log p,    B = B_1.

Let N be the number of selected vertices and their simple ancestors together (counted once). Let K=2(N+1), c=log K. Then

    B_{i+1} ≤ 2 B_i + c                                      (1)
    B_{i+2} ≤ 3 B_i + B_{i−1} + 3c + 3      (2 ≤ i < m).      (2)

Thus with λ=2 cos(π/9)=1.879385… the positive root of λ³=3λ+1,

    e log p ≤ 2 λ^m (B+c+1).                                 (3)

Since m≤N<B, this strengthens the exponential rate of the [ordered truncation bound](../erdos1052-research/research/erdos1052/erdos1052-ordered-return-truncation.md) from 2 to λ, without a width or depth restriction. In particular with E=e log p tending to infinity,

    B ≥ (1/log λ) log E − O(log log E).

The coefficient 1/log λ is about 1.099. The result controls self-returns, not payments from one repeated origin to a different one.

## The exact excess at each cut

At cut i retain the sites j≥i and their simple ancestors. At every retained vertex v write

    x_v + 1 = a_v p^(selected exponent at v) ∏ x_child

with even a_v, using exponent zero at unselected vertices. Put C equal to (p^e+1) divided by the product of retained roots. This too is an even integer. Multiplication and cancellation gives, with b=B_i/log p,

    L_i = C ∏ a_v = p^b (1+p^(−e)) ∏ (1+1/x_v) = p^b + D_i.

The abundance product lies strictly between 1 and 2, since it omits the binary row. In particular b>0, N<B at the first cut and D_i is a positive integer. Each retained row is at least p^h_i, since a selected site is at least 2p^h_i−1 and a simple parent exceeds its child. Hence

    D_i/L_i ≤ (N+1) p^(−h_i),      1 ≤ D_i ≤ K 2^(B_i−H_i).

Write G_i=B_i−H_i+c≥0. This proves (1).

## A return cannot be hidden in a large multiplier

Fix 2≤i<m. We claim

    H_{i−1} ≤ G_i + max(G_i,G_{i+1}) + 3.                     (4)

If removing site i from the selection leaves it as an ancestor of another selected site, then p^h_i divides its new multiplier. It also divides p^(b+h_i), so it divides D_{i+1}. This gives H_{i−1}≤H_i≤G_{i+1}.

Otherwise the disappearing vertices form a nonempty path, from site i upwards to just below the first surviving ancestor or to a root. List its multipliers a₁,…,a_s from bottom to top. Write A_j=∏_{l≤j} a_l, A₀=1 and R_j=Σ_{l=1}^j 1/A_l. Only the bottom vertex carries a selected exponent on this path. Its top value is exactly A_s(p^h_i−R_s), by composing the successor identities. When the path disappears this top value enters either C or the surviving parent's multiplier. Thus

    L_{i+1} = L_i (p^h_i−R_s),
    D_i p^h_i − D_{i+1} = L_i R_s.

Put θ=D_i p^(h_i−b). Its reduced denominator is at most 2^G_i since max(0,B_i−H_i)≤G_i. The second identity gives

    0 < θ−R_s = (D_{i+1}+D_i R_s) / p^b
                ≤ 2^(1+max(G_i,G_{i+1})−B_i),

where R_s<1 since all multipliers are at least two. This adapts the [reverse partial sums](../erdos1052-research/research/erdos1052/erdos1052-ancestral-return-gap.md) to two consecutive cuts.

For every j<s, rational separation from R_j and the geometric tail imply

    2^(−G_i)/A_j ≤ θ−R_j ≤ 2/A_{j+1} + 2^(1+max(G_i,G_{i+1})−B_i).

Consequently if a_{j+1}>4·2^G_i then A_j ≥ 2^(B_i−G_i−max(G_i,G_{i+1})−2). The same lower bound holds for A_s by separation at j=s with zero tail. Since L_i<2^(B_i+1), every path multiplier, and also the product of all multipliers outside the path including C, is at most

    2^(G_i+max(G_i,G_{i+1})+3).

Indeed for a large path multiplier divide L_i by its preceding prefix A_j, and for outside factors divide by A_s.

The previously deselected site i−1 contributes at least p^h_{i−1} to one of these factors. If still retained its multiplier contains those copies. Otherwise its highest omitted ancestor (possibly itself) is an actual simple prime ≥p^h_{i−1} folded into C or a retained multiplier. This proves (4), including ties and partially selected exponents.

## Solving the recurrence

By nonnegativity the right side of (4) is at most 2G_i+G_{i+1}+3. Use H_{i−1}=B_i−B_{i−1} and G_i=2B_i−B_{i+1}+c. This gives (2).

Set Z_i=B_i+c+1. Then Z_{i+1}≤2 Z_i and Z_{i+2}≤3 Z_i+Z_{i−1}. The first three Z_i are at most 2 λ^(i−1) Z₁ by (1), and the rest follow by induction using λ³=3λ+1. This proves (3). Finally N<B implies c≤log(2(B+1)). Taking logs in (3) and considering B≤2 log E and its complement separately gives the asserted asymptotic.
