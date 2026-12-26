# Transfers inside an arbitrary set of split primes

Use binary logs and let n be unitary perfect. Write X_p=p^e_p for each full power and draw p → q when q divides X_p+1. Use 2 and all split odd primes (those with multiple suppliers) as stopping points. Start at each stopping point, include every unsplit odd descendant until the next stop and record the payments to stopping points with full multiplicity. These groups partition the rows, since an unsplit child's full power is strictly smaller than its parent's. A path can end back at its own start.

Let S be **any** nonempty subset of split odd primes, r its cardinality. Put

    H = log(product of payments into S from stops outside S),
    P = ∏_{q∈S} log q,     E_p = e_p log p,     L_p = P log(3+E_p).

Let u_p be the odd part of e_p. There is a constant depending only on r such that

    ∑_{p∈S} τ(u_p) log E_p / ((1+ω(u_p)) log(2+L_p))
        ≪_r H + 1.                                                   (1)

Thus **all** transfers between members of S can be excluded from the available supply, even with arbitrary cycles and whole powers on paths. For fixed S, if a member has exponent ℓ^k for a fixed odd prime ℓ, the entire set requires outside supply of at least order k²/log(2+k) bits. [ReturnLayers](ReturnLayers.md) is stronger for one prime. The effect of many different or large primes is visible in the denominator and implicit constant.

A second bound concerns the number of divisors rather than the incoming supply. Let U_p be the number of payments from the group of p to odd stopping points outside S, counting each physical supplier and destination pair only once. For every ε>0,

    τ(u_p) ≪_{r,ε} L_p^ε ( U_p + L_p^(r+1)/P ).                     (2)

In particular **if all split primes lie in a fixed set**, each split p has τ(u_p) ≪ (log(3+e_p))^(r+1+ε) with r the number of split primes and the constant allowed to depend on the fixed set. This applies even when the binary exponent is even. It does not bound any single large prime divisor of e_p.

## Cancellation and partition

For each p∈S choose any e_p=bc with c odd. Partition its group into layers indexed by d|c exactly as in [ReturnLayers](ReturnLayers.md), moving all odd copies from the initial row to their first order index, even for direct split payments. Use the notation there

    F=Φ_(2d)(p^b),   N=bφ(d),   G=(bd/rad(d)) log p,
    F γ/δ = corrected initial product,    γδ ≤ c.

The last inequality holds per layer since for each odd ℓ at most v_ℓ(c) copies are moved and the fraction is reduced. Let m count the unsplit vertices of this layer, A their abundance, J the product of payments to S and M the product of remaining payments including those to 2. Then

    A F γ/δ = M J,    M≥2^m,    M J ≤ 2 (p^e_p+1),
    R=M J δ/(γ p^N)=A F/p^N,    |R−A|≤4·2^(−G).

The upper bound follows since the corrected product divides p^e_p+1. Over every layer of every member of S, the internal factors J cancel against the supplied part of the full powers. Hence

    ∑ log M = H + log(abundance of the union of groups) < H+1.        (3)

A layer with M=1 has m=0 and d>1 since the initial dyadic factor is assigned to d=1. It must pay some q in S other than p directly. Indeed [PhaseLayers](PhaseLayers.md) gives a primitive divisor of order 2bd for p by applying it to the index d times the odd part of b, with s=v₂(b). This divisor has order 2d for p^b, so survives the correction. Each q is assigned to just one d. There are at most r(r−1) such layers over the whole set.

## Comparing each prefix

Use [Matveev's real product bound](https://mbpapers.math.cas.cz/full/151/1/mb151_1_3.pdf#page=3) in degree one. For a positive rational α and exponents h_q of absolute value at most 5(1+E_p), the distance of α∏q^h_q from 1, if nonzero, is at least

    2^(−C_r L_p (1+log ht(α))),

where ht is the larger of the reduced numerator and denominator. Include 2 as an additional base if needed. This is the only external estimate.

Order the unsplit vertices by increasing X. Write A_i for the prefix abundance and S_i for the sum of log X over that prefix. As in ReturnLayers, R≠A_i for a proper prefix by the dyadic valuation, and R≠A for the full prefix since F≠p^N. In R/A_i take α=Mδ/(γ A_i). Its log height is at most 1+log M+log c+S_i. The exponents in J/p^N satisfy the required bound. Telescoping the tail gives

    0 < |R/A_i−1| ≤ 2m/X_(i+1) + 4·2^(−G)

with no first term at the final prefix. Since m≤log M≤E_p+2, comparison yields

    min(log X_(i+1),G) ≤ B(S_i+D),
    B=C'_r L_p ≥ 2,     D=1+log M+log c.

Until reaching G, the quantity S_i+D grows by a factor at most 1+B. The crossing or the final prefix therefore gives G≤B(1+B)^m D. Since m≤log M and log c≤log E_p,

    log G / log(2+L_p) ≪_r 1+log M.

Sum using (3) and the exception count. For each p choose b as in ReturnLayers, taking the binary part and, if the largest exact prime power in e_p is odd, at least half its exponent rounded up (take exactly the ceiling). Then τ(c)≥τ(u_p)/2 and each log G≥log E_p/(2(1+ω(u_p))). This proves (1).

## Counting terminals for (2)

Fix p and abbreviate L=L_p. Choose b initially the binary part of e_p. Move odd factors one at a time into b until b≥K_r L or none remain, where K_r is a sufficiently large constant. The moved odd part has divisor count ≪_{r,ε} L^ε by the elementary divisor bound before the last multiplication, which costs at most a factor two. If none remain the conclusion follows. Otherwise G≥K_r L for every layer.

Discard layers with a correction (at most 2 log c by the total moved height), and those paying an odd prime outside S (at most U_p). For the others M is a power of 2. Now R is a product on S and 2, and differs from 1 by the same prefix argument at i=0, including the empty forest case. Matveev gives |R−1|≥2^(−C_r L). Thus A−1≥2^(−C_r L−1) by choosing K_r large enough. Since A−1≤2m/min X, there is a vertex of log size O_r(L). Descend to a terminal of no larger size. Its successor has form

    2^t ∏_{q∈S} q^j_q

with nonnegative exponents. Distinct layers have distinct terminals and hence different tuples. Counting tuples gives O_r(L^(r+1)/P), since L≥log q for each q. This absorbs the discarded correction count. Multiplying by the divisor count moved into b proves (2).

## Verification and limitations

[Lean checks](CollectiveReturns.lean) cover the recurrence, scalar cancellation and adding exceptional costs ([axioms](CollectiveReturns.log)). [Integer controls](check_collective_returns.py) check all odd subset cuts of the five known examples and synthetic depth-one layers ([results](collective_returns.log)). The entire proof is written, with no numerical use of the very large Matveev constants. A cut containing all split primes can still receive up to log(2^a+1) bits from the binary group. Neither estimate excludes unbounded a.
