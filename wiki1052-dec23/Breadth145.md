# A cubic logarithmic cost for many divisors

**Proposed bound for review.** Write a=ν₂(n) for a unitary perfect n,
T=τ(oddpart(a)), L=log T, Y=2^a+1. Use binary logs. Let V be the
product of the full prime powers of n based at primes dividing Y,
divided by Y. Let H be the product of oddpart(X+1) over the other
odd full powers X of n.

Suppose a=bc with c odd and at least two distinct primes dividing c.
For fixed η,ρ,δ>0 suppose

    τ(c)≥ηT,       b≥T^ρ,       log c≥T^δ.

With θ=min(ρ,δ,1), as T tends to infinity,

    log(VH) ≥ (θ²(3−2θ)/1152 − o(1)) τ(c) L³.                 (1)

If log(VH)≤T L⁴ the same conclusion holds for log H. In particular
this works for squarefree odd part with distinct primes r,s where
r≥T^ρ and log s≥T^δ. Move r and the power of two into b.
No upper bound on the repeated primes of c is required. This gains
over [Windows53](Windows53.md) in the indicated range. The extra
hypothesis on log c matters. Typical products of small distinct
primes need not meet it.

## Finding enough indices

Use the notation of [Moments142](Moments142.md), Setup. Discard gains
and first losses, at most 2L indices d|c. At least (1/2−o(1))τ(c)
indices remain with

    log d ≥ T^θ/L⁴,       log P ≤ L³,                            (2)

where P is the lost prime or 1. To see this let D=max ν_p(c).
If D<T/L² then there are at most LD losses, since each prime has
only one chain of losing indices. Use d≥√c by divisor pairing.
Otherwise write c=p^D m at a maximiser p. Now 2≤τ(m)≤L².
Apart from O(τ(c)/L) indices all have ν_p(d)≥D/L and satisfy the
size condition. The p chain removes at most D indices, at most
half the total. All other chains together remove at most τ(m)−1
by expanding the divisor product. This proves (2).

## Precision before any root

Assume log(VH)≤T L⁴, since otherwise (1) follows immediately.
By the accounting in [ManySeed2](ManySeed2.md), Σ log(UJ)≤4 log(VH)
in the notation of Moments142. Discard O(T/L²) indices to have
log(UJ)≤M=ceil(L⁶). Every root is at least 2d+1, so J=1 by (2).

Set N=floor(L−6 log L), K=floor(θ L−12 log L). For each integer
1≤k≤K discard groups having a leaf q with z=log(q+1)<2^k and
h=oddpart(q+1)<T/(2^k L⁴). There are at most T/L⁴ such groups
per k by counting distinct pairs (ν₂(q+1),h). In particular there
are at most M leaves below 2^K in each surviving group, as every
one has h>1 and their product of h values divides U.

For B≤2^K only leaves can have z<B. Use the prefix identity of
[Prefix144](Prefix144.md), with g=bd/rad(d)≥T^ρ,

    R_B=A_remaining f=2^t P U_B,    U_B=U ∏_{z<B} q/h,
    log U_B ≤ M(1+B),                f=1+O(2^(−g)).

Here t is integral and U_B odd. R_B cannot equal one. For a nonempty
deletion U_B contains a deleted prime, and for the empty deletion
use the initial Mersenne comparison in ManySeed2. The latter applies
since d and g both tend to infinity. As R_B≥1/2 its denominator is
at most 2 P U_B. Thus R_B<1 would force a deficit at least
2^(−1−L³−M(1+B)), contradicting A_remaining≥1 and the estimate for f,
since M(1+2^K)=o(g). This linear bound in B lets us use θ up to ρ.

For B≥L⁸ through 2^K the tail estimate in Moments142 now gives

    0 < 1−1/R_B ≤ T² 2^(−B).

Apply [ScaleDensity](ScaleDensity.md) to all leaves starting at
1/R for R the undeleted value. Indeed multiplying by the prefix
abundance gives 1/R_B. The initial numerator is at most 2PU since
R≥1/2. With E=M and tail constant T² make the scale parameter J₀
at least ceil(L⁸) by multiplying both sides of the fraction by a
common power of two, so J₀=O(L⁸). Summing its scales through
floor(k−log J₀) by (5) there yields, for 1≤k≤K,

    m(2^k)=#{leaves with z<2^k} ≥ k²/192 − O(L log L).

For fewer than 32 available levels the displayed bound is trivial.

## Reusing the final count

A leaf first counted at k has log h≥L−k−4 log L≥N−k+1.
Thus it pays for all later counts through K and another N−K
copies of the last count. Per group we obtain

    Σ log h ≥ Σ_{k=1}^K m(2^k) + (N−K)m(2^K)
             ≥ (θ²(3−2θ)/576 − o(1)) L³.

Leaves are disjoint, so (2) gives (1). The extra copies are useful
when θ is small. The [checks](breadth145.log) exercise divisor
selection and this accounting. They do not verify the asymptotic
proof. Even in this range large VH is permitted and #1052 stays open.
