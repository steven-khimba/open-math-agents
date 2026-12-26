# Independent large payments to shared primes

All logarithms are binary. Let n be unitary perfect, a=v₂(n), m the number of odd prime divisors and h=Ω(oddpart(a)), with multiplicity. For each odd prime q of n write X_q=q^v_q(n), z_q=log(X_q+1). Its incoming payments are the q-parts of Y=2^a+1 and of each odd X_v+1. Their product is X_q. Let M_q be a largest payment.

**Consequence.** Suppose a grows, log a=O(h) and m=O(h). For every fixed 0<δ<1, at least order √h distinct odd primes each receive payments from two different suppliers, **both** payments having log size at least a^(1−δ). Moreover the large payments in the layers defined below require order √h independent patterns even allowing errors. In particular this applies when a is a power of a fixed odd prime and m=O(log a).

This strengthens [LayerRank](LayerRank.md) in the sparse regime. There is no bound assumed on the number of shared primes, their sizes, or the sizes of n and its prime powers. The conclusion is a necessary condition, not a contradiction. The proof uses the elementary exact-product exclusion in [LayerForest](LayerForest.md).

## Quantitative version

Fix 0<ρ<1/100 and put E=a^(1−100ρ). Choose any set Q of odd prime bases containing all q with log(X_q/M_q)>E. At every q outside Q select one supplier attaining M_q. Resolve ties arbitrarily.

As in LayerRank start at a₀=2^v₂(a), multiply by the odd prime factors l_i in decreasing order with repetitions, and put

    a_i=l_i a_{i−1},   g_i=a_{i−1},   N_i=a_i−g_i,
    F_i=(2^a_i+1)/(2^g_i+1),    Λ_i=2^N_i/F_i.

All primes in F_i are new except possibly one copy of l_i, which then divides 2^a₀+1. Each new prime appears in no other layer. These facts follow from order and lifting as in LayerRank. Start G_i with the new primes outside Q whose selected supplier is 2. Include their descendants along selected edges. These forests are disjoint by uniqueness of the chosen parent. Components reaching Q first, or trapped in cycles, need not be included.

For q in Q define the entries of a nonnegative real matrix

    W_iq = (v_q(F_i)+Σ_{v in G_i} v_q(X_v+1)) log q.

Thus payments from 2 are counted in their actual factors, including on layers introducing a shared prime. Let r be one plus the least dimension of a real linear subspace of ℝ^Q such that each row W_i is within distance E of it in the sum of absolute coordinate differences. It suffices to use the rows with i>h−floor(4ρh). As h tends to infinity,

    m ≫_ρ h² / [r (log h + r (log a)/h)].                         (1)

For example one can use one plus the ordinary rank after dropping entries of total weight ≤E in each row. This also handles arbitrarily many shared targets in fixed proportions.

To deduce the consequence take ρ=δ/200 and Q minimal. Then (1) forces r log h+r² ≫ h, hence r ≫ √h. Since r≤1+|Q|, this gives the desired target count. The payments other than a largest one at each such q have total log >E, so some other payment has log >E/m≥a^(1−δ) eventually. Also delete entries ≤E/m from W. A nonzero minor of order r−1 in the remaining matrix supplies a matching of distinct layers to distinct targets with W_iq>E/m. At least one constituent payment at each matched entry has log >E/(m(m+1))≥a^(1−δ) eventually. The matching can include contributions from 2.

## The rational quantities and their costs

We may assume m≤h². We can also assume r/h tends to zero when proving (1) by contradiction. Indeed m≥h−O(1) since F_i>l_i for g_i≥2 and then there is a new prime. If r is at least a fixed proportion of h the right side is bounded. Everywhere below h≤log a and implied constants may depend on ρ.

Use only the last floor(4ρh) indices, so g_i≥a^(1−5ρ) eventually by the decreasing order. For T>0 set

    U_i(T)={v in G_i : z_v≥T},     A(U)=∏_{v in U}(1+1/X_v),
    R_i(T)=A(U_i(T))/Λ_i,         R_i=R_i(0).

Let ν(R) have coordinates v_p(R) log p over all primes, including 2. Its sum norm is the log of the reduced numerator times denominator. The restriction of ν(R_i) to Q is exactly W_i. Outside Q and 2 its norm is at most 2mE+log a. Indeed at each q outside Q the contributions from F_i and the odd rows of G_i cancel the selected payment against X_q if q belongs to G_i. Otherwise no selected payment is counted. Here one omits the possible exceptional copy from F_i first, costing ≤log a. What remains at each coordinate is the difference of two sums of unselected copies, each of log at most E.

We have |log R_i|≤2 by the abundance bound and the formula for Λ_i. The binary coordinate has magnitude ≤a+1 since all odd rows together supply a+1 copies of 2. Hence the W_i have norm O(a). For any T,

    ‖ν(R_i(T))−ν(R_i)‖₁ ≤ 2 Σ_{v in G_i, z_v<T} z_v,
    |log R_i(T)| ≤ 8(m+1)2^(−min(T,g_i)).                        (2)

The second inequality uses the reciprocal losses at the retained rows and Λ_i=(1+2^(−g_i))/(1+2^(−a_i)).

Here is the counting device used twice below. For K of these rows, and any integer 1≤L≤a^ρ with

    (L+1)^K > a^(3r),

there are integers c_i, not all zero, of magnitude ≤L with

    ‖Σ c_i ν(R_i)‖₁ ≤ a^(1−97ρ).                                 (3)

Indeed approximate the Q coordinates by the stipulated subspace and retain the binary coordinate as a further direction. In that space of dimension ≤r the combinations with coefficients 0 through L lie in a ball of radius O(KLa). They can be covered by at most (1+O(KLa)/E)^r ≤a^(3r) balls of radius E. To see the volume bound, take a maximal E-separated set and compare disjoint balls of radius E/2 with the enlarged ball, using volume in the subspace. Subtract two combinations in the same ball. The discarded coordinates and approximation errors cost at most KL(2mE+log a+E), which together with 2E is within (3) for large a.

## Exact tails and late starts

Put T₀=a^(1−80ρ), V_i=R_i(T₀), and let w_i be the minimum of g_i and the z_v≥T₀ in G_i. We may assume V_i≠1. Indeed equality says that U=U_i(T₀) has abundance Λ_i with reduced numerator a power of two. By the valuation balance at every odd prime, no odd payment leaves U. Thus U is closed under chosen children. At v in U its equation has the form

    X_v+1=2^t_v (A_v/B_v) ∏_{chosen children w} X_w,

where A_v contains unselected outgoing copies, and B_v is the product of X_w/M_w over children. All odd outputs go to vertices outside Q because U is disjoint from Q. Thus Σ log(A_v B_v)≤2mE. The exact-product exclusion of LayerForest applies with g=g_i and overhead 1+2mE. Its proof uses only these coefficient costs, closure and Λ_i=1+2^(−g_i)+O(2^(−3g_i)). Alternatively the root product H satisfies H/F_i=2^(Σt_v−N_i)∏(A_v/B_v) by cancellation, with the binary exponent zero by oddness, so the full overhead there is ≤1+4mE. Since log(g_i/(1+4mE))≫_ρ log a, equality would require m≫_ρ (log a)², already sufficient for (1).

In particular

    2^(−4a_i) ≤ |log V_i| ≤ 8(m+1)2^(−w_i).                      (4)

For the lower bound ν(R_i) has norm ≤2a_i+O(mE+log a) by the same accounting using the binary lower bound −N_i and |log R_i|≤2. More explicitly its odd coordinates are nonnegative apart from total negative weight at most 2mE+log a. Hence the positive part is at most N_i+2mE+log a+2. Passing to V_i costs ≤2mT₀=o(a_i). A nonunit rational with log height H has absolute log at least 2^(−H−1).

Call i late when w_i≥a^(1−60ρ). The exponent vectors of all late V_i have rational rank at most d=ceil(5r/ρ). Otherwise apply (3) with K=d and L=floor(a^ρ) to d independent vectors. Passing to V_i increases the bound in (3) by at most 2KLmT₀, giving log height ≤a^(1−77ρ). By (4) the product of these V_i powers has absolute log at most 8KL(m+1)2^(−a^(1−60ρ)). The rational gap forces it to equal one, a contradiction. This step converts an approximate real dimension into an exact rank, with no restriction on the number of columns.

## Finding many long intervals

Partition the last floor(4ρh) indices into 2d consecutive blocks of equal length t=floor(floor(4ρh)/(2d)), dropping any remainder. Here t≫_ρ h/r tends to infinity. Say that a block starting at j is fast if it contains i with w_i>10a_j. At most d blocks are fast. Otherwise select one witness in each of d+1 such blocks. These witnesses are late. Some earlier exponent vector lies in the span of subsequent ones, with coefficients bounded by d!(5a)^d by an invertible integer minor and Cramer's rule, using (4)'s height calculation. Taking logarithms gives a contradiction since subsequent witnesses have w_k>10a_i, whereas |log V_i|≥2^(−4a_i) and d log a=o(a_i).

Take the last half of every nonfast block. This provides at least ρh/2 indices eventually. For each of them set b_i=max(w_i,a^(1−40ρ)). Then

    log(g_i/b_i) ≥ t/2

for large t, since g_i≥a_j 3^(floor(t/2)−1) and b_i≤10a_j.

## Using all blocks in the same relation

Put u=t/10. Bin the selected indices by log b_i in [ku,(k+1)u) for integer k. Keep the more numerous parity of bins, retaining at least ρh/4 indices. For each real s in (0,u) assign to bin k the cutoff

    T_k=2^((k+1)u+s).

Thus b_i<T_k<g_i there. Every index in a subsequent retained bin has b_i>T_k, and therefore w_i>T_k since T_k>a^(1−40ρ). This separation allows one short relation to cover bins at different scales.

Set L=ceil(a^(40r/(ρh)))≤a^ρ eventually and J=16hLm. For each s, fewer than ρh/8 retained indices can lack a row with

    T_k/J ≤ z_v < T_k.                                            (5)

Suppose otherwise. Apply (3) on the indices lacking a row. Take the earliest bin k with a nonzero coefficient and put T=T_k. In this bin replace R_i by R_i(T). In all subsequent bins replace R_i by V_i. The product with exponents c_i now has log height at most

    a^(1−97ρ)+2hLm T/J+2hLmT₀ < T/2

by (2), since all removed rows in the first bin have z_v<T/J. Its absolute log is at most 8hL(m+1)2^(−T) by (2) and (4). It must equal one.

To see why this is impossible, take a nonzero coefficient in that first bin. There exists a removed row with z_v≥T₀ since w_i≤b_i<T<g_i. Ascend its selected parents while still among removed rows, ending at v. On any selected edge from p to q we have X_q≤X_p 2^E because M_q≤(X_p+1)/2. Thus log X_v≥T₀−1−mE. At v the selected payment is included in R_i(T), either in F_i at a root or from its retained parent. The denominator X_v has been removed. Its weighted valuation in R_i(T) is at least log X_v−E. In every other factor of the signed product the absolute weighted valuation at v is at most E, since v is in no other forest, no other layer contains its selected payment and all remaining incoming copies have total log ≤E. Even hL such errors cannot cancel the selected payment, as (hL+m+2)E=o(T₀). This contradicts the product identity and proves (5).

For every s at least ρh/8 indices thus have a row in (5). Each row belongs to just one forest with one bin and can cover at most log J of the s interval. Integration yields m log J ≥ ρhu/8. Now log J=O_ρ(log h+r(log a)/h), proving (1).

The use of the earliest bin is important. Looking for independent relations separately in each bin would make the coefficient bound worse by another factor of the dimension in its logarithm.

## Verification and limits

[Lean](LayerPatterns.lean) checks four scalar steps, covering survival of a signed valuation, separation of later bins, the algebraic rank trade and the final height budget ([axiom trace](LayerPatterns.log)). The [arithmetic replay](check_patterns.py) runs on the five known examples with all choices of split targets to exclude and ties of largest suppliers, plus synthetic systems with external payments. The latter impose only the relevant local balances. The [counts](patterns.log) include 67 marker checks with a nontrivial unselected part and nine cut incidences where a retained child has a removed parent. The global asymptotic argument is a written proof. In particular these tests do not establish that the growth hypotheses hold in any infinite family.

The proof still permits many independent large payments, a large m, or a nearly prime odd part of a. A lower bound for independent patterns alone gives no uniform upper bound for a.
