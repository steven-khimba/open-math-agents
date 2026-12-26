# A separate lower bound for each cyclotomic factor

All logarithms are binary. For a unitary perfect n write a=v₂(n), m for the number of odd prime divisors and E=max(0,log(n/8^a)). For **every** a=bc with c odd put g_d=bd/rad(d) for d|c, including rad(1)=1. With an absolute threshold g₀,

    m+E ≫ Σ_{d|c, g_d≥g₀} log g_d · log log g_d.                 (1)

In particular as b grows the right side is at least τ(c) log b log log b. This is a written proof using [AdaptiveForest](AdaptiveForest.md), without abc. Each row is charged to at most one group. There is no upper bound on m+E here.

## Accounting

Put B=2^b, Y=B^c+1. For each d|c let F_d=Φ_{2d}(B), N_d=bφ(d). Suppress subscripts on F,N,g within one group. By Möbius inversion of B^d+1,

    F/2^N = ∏_{s|rad(d)} (1+2^(−gs))^μ(rad(d)/s).

Only s=1 contributes at first order, since the sum of 2^(−gs) over all integers s≥3 is O(2^(−3g)). Hence uniformly

    Λ = 2^N/F = 1−μ(rad(d))2^(−g)+O(2^(−2g)),
    F ≡ 1+2^g (mod 2^(g+1)).                                    (2)

The congruence uses the unnormalised product of odd numbers 1+2^(gs) and their inverses, with either sign giving the same residue at s=1.

Call primes r|Y seeds. Give each the index i=ord_r(B)/2 dividing c. Let S_d be the seeds of index d and P_d=∏_{r in S_d} r^v_r(Y). Then

    Σ_d log ht(P_d/F_d) ≤ 2 log c,                               (3)

where ht multiplies the reduced numerator and denominator. Indeed r divides B^j+1 for j|c exactly when i|j, with valuation v_r(B^i+1)+v_r(j/i) by lifting the exponent. Thus F_i receives the first valuation and each F_{i r^k} for k≥1 with i r^k|c receives one copy. Moving these latter copies back to i costs at most 2v_r(c) log r. In particular every member of S_d divides F_d.

For odd p|n put X_p=p^v_p(n), X_p+1=2^t_p h_p with h_p odd, z_p=log(X_p+1). The odd valuation identity is Y∏h_p=∏X_p. Assign each nonseed q to one supplier p with q|h_p. Put u_p=h_p/∏_{q assigned to p}q. Let G_d comprise S_d and all nonseeds assigned to S_d. These disjoint stars satisfy

    X_p+1 = 2^t_p (A_p/B_p) ∏_{children q} X_q,

where at seeds A_p=u_p and B_p=∏_{children q}(X_q/q), and at children A_p=h_p and B_p=1. Define

    V_d = ∏_{r in S_d} X_r / P_d,      V=∏ V_d,    H=∏_{nonseed q} h_q,
    C_d = 1+|G_d|+Σ_{p in G_d} log(A_p B_p)+log V_d+log ht(P_d/F_d).

Each V_d is integral. By [the size identity](ScaleDensity.md), log(VH)≤E+2m. Also X_q/q≤2h_q since 2^t_q≤q+1 by parity of the exponent and factorisation. Thus ∏u_p=V∏_{nonseed q}(X_q/q) has log O(E+m). This bounds all coefficient costs. Empty groups have F_d≥3 by (2), so their unit costs are covered by (3). Finally log c≤log a=O(m+E) by AdaptiveForest (if E≥√a this is immediate, otherwise its D grows at least proportionally to log a). Consequently Σ C_d=O(m+E).

## A possible exact product

We show C_d ≫ D log D for D=log g tending to infinity. Suppose instead along a sequence C=C_d=o(D log D). First exclude any subset O of G_d with

    ∏_{p in O}(1+1/X_p) = Λ.                                     (4)

For example (4) actually holds at g=2 for O={7,13} with simple powers, d=3 and b=2. A strict gap requires proof.

In (4) Λ>1 and every X_p in O exceeds 2^(g−1) by (2). The reduced odd denominator of the product is exactly the incoming payment from Y and rows outside O to primes in O. The odd numerator is the payment from O to primes outside O. This follows prime by prime from Y∏h_p=∏X_p. Since F is odd, every prime of F must occur in O, hence all of S_d occur and F has no prime of another index. Since F|Y, the incoming payment from Y alone is P_d divisible by F. Thus P_d=F, no other input occurs, and no odd output leaves O. Every assigned child of S_d belongs to O, so O=G_d.

All children q are simple, since otherwise √X_q≤X_q/q≤2h_q≤2^(1+C). All seed primes here are ≥g/2 eventually. Indeed r≥2d+1 suffices if d≥g. Otherwise put j=ord_r(2)/2≤(r−1)/2. Since r divides F and F divides 2^(bd)+1, lifting gives

    g−1 < log X_r ≤ log V_d + log(2^j+1) + log(bd) ≤ C+j+1+2D,

using bd=g rad(d)≤g². This proves the claim without requiring b to be a power of two.

Every u_r at a seed and every h_q at a child is supported on S_d because the simple children consume exactly their assigned copies. Write U=∏u_r over seeds and J=∏h_q over children. Then V_d=UJ by cancellation. Each child has t_q≥g−1−C, and each seed has t_r≤2 since primes 7 modulo 8 have odd order for 2. Thus for L=floor(g−1−C),

    X_r ≡ k_r = (−1)^(number of children) 2^t_r u_r − 1 (mod 2^L).
    ∏ k_r ≡ F V_d ≡ V_d (mod 2^L).

Both sides have absolute size at most 2^O(C), since |k_r|≤5u_r. Therefore ∏k_r=V_d. In particular every |k_r| is supported on S_d, so u_r=1 implies |k_r|=1. For u_r>1 we have 1<|k_r|/u_r≤5. If there are k>0 such rows then

    g/2 ≤ J = ∏ |k_r|/u_r ≤ 5^k,       U ≥ (g/2)^k.

This forces C≥log U ≫ D², a contradiction. Hence U=J=V_d=1 and every k_r=1 (the negative sign gives magnitude at least three). Now each child q=2^t_q−1 has t_q≥g by (2) and (4), since Λ−1<1.5·2^(−g). As each t_r≥1, the seed congruences improve to X_r≡1 modulo 2^(g+1). Their product F contradicts (2). This excludes (4).

## Approaching the target from either side

Write s=Σ_{G_d} t_p and R=(∏ A_p/B_p)(F/P_d)/V_d. Cancellation gives

    ∏_{G_d}(1+1/X_p) = Λ 2^(s−N) R.

The left side lies in [1,2], so |s−N|=O(C) since log ht(R)≤C. Take U₀/W₀=2^(N−s)/R in lowest terms, of log height O(C). The normalised full product is Λ. For dyadic T in [√g,g/32], let P(T) be the normalised product on z_p<T. By the omitted reciprocal losses and (2),

    |1−P(T)| ≤ 2^(P−T),     P(T)−1 ≤ 2^(1−g),

where P=O(C+1) is chosen large enough to cover the forest overhead as well. Equality P(T)=1 would give (4) on the complement.

Use the proof of [AdaptiveForest (5)](AdaptiveForest.md) with A=g, lower parameter 1, Z=2, x_p=X_p and c_p=1. Losing three top scales leaves order D choices. The sum of descendant counts is at most 2|G_d|=o(D log D), so the averaging, absorption and expansion there apply. Until the last integer comparison only closeness to 1 is needed for bounding U/W after absorption. In that proof's notation P(T)=(U/W)f where f is the active product, 1≤f≤2, log W=o(T), U/W≥1/4.

If there are no active vertices then P(T)>1 would exceed 1 by at least 1/W, impossible. Otherwise at an active root the omitted geometric term of index floor(8T/z_p)+1 alone gives f−f₀≥2^(−9T) by positivity. Thus in either case

    0 < 1−(U/W)f₀ ≤ 2^(P−T)+2·2^(−3T),

since the loss in the active case dominates the possible excess 2^(1−g). The same denominator clearing and shift in AdaptiveForest now give the identical contradiction. This proves the local bound and hence (1).

## Consequences

Let K=τ(oddpart(a)). For any fixed 0<γ<1,

    m+E ≫_γ K^(1−γ) log a log log a.

Indeed sort the odd prime powers p^e exactly dividing a by decreasing log(e+1)/(e log p). Take the first fraction 1−γ of the total log weight, allowing a fraction θ of the last block. Its share of total log divisor count is at least 1−γ by the ordering. Round θe down, losing at most one bit since 1+floor(θe)≥(1+θe)/2≥(1+e)^θ/2. This gives c≤a^(1−γ), τ(c)≥K^(1−γ)/2 and b≥a^γ. The empty list gives c=1.

In particular m+E=O(log a log log a) forces bounded K. When a is a power of a fixed odd prime, taking c with half the exponent gives m+E ≫ (log a)² log log a. For powers of two there is only one group. Even for many groups this is a necessary lower bound and does not establish finiteness.

[Lean](LayerDensity.lean) checks only the truncation sign, small congruence lift and final parity contradiction ([output](LayerDensity.log)). The [finite check](check_layers.py) verifies the factor accounting through a=100 and group identities on the five known examples ([counts](layers.log)). Neither verifies the whole asymptotic argument.
