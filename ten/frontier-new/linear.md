# A linear necessary peak and a sublinear closed-tail estimate

This supersedes the [quadratic](README.md) and [entropy](entropy.md) bounds, using their notation and proofs. With the constant-form abc input and the earlier [closed-run reductions](../../research/erdos1052/erdos1052-h2-closed-runs-2026-12-13.md), the **paper** conclusion is

    a = O(M).

It suffices for M to bound the defects in the maximal closed suffix and its immediate predecessor. No bound on earlier defects is needed. A sublinear upper bound for these selected defects on even unitary perfect numbers would suffice for finiteness. Such an upper bound is missing.

## The small quotient is Mersenne

Work in a complete cycle with R>1. Each defect is at most R. Take the first crossing of 2^r>R in the extended exponent sequence and put u=r−t, where t is the incoming increment. Write d,f for the previous and current defects. If u≤0 then 2^r≤2^t≤R+f≤2R. The odd multiple 2^r+f of R exceeds R and is at most 3R, so equality forces 2^r=2R, impossible for odd R>1. Thus u≥1. The odd multiple 2^u+d of R is at most 2R, hence equals R. Consequently

    Y=(2^r+f)/R=2^t−1,      1<Y≤2R+1.

As in the quadratic argument, earlier indices at this phase cannot be physical primes since their odd quotient is at most two. Thus positive returns bound any consecutive physical run, including a run beginning at index zero.

If Y is composite, take a prime q|Y with q≤√Y. The affine orbit argument modulo q gives a positive return to zero in at most q turns. All positive returns are composite as the quotient exceeds Y.

If Y is prime and does not divide R, then after t turns the quotient returns to zero modulo Y because 2^(tT)≡1 mod Y and R is invertible. This costs O(log(2R)) turns.

Finally if Y is prime and R=mY, then d=(R+f)/2^t≤2m. For t≥3,

    2^u = m 2^t − m − d ≥ m(2^t−3) > 2^(t−1).

Thus u≥t, so 2^t divides m+d≤3m. Hence Y²≤3R, and the original orbit bound applies. For t=2 the modulus is only 3. R=1 is covered directly by the original bound. This proves O(√R) complete copies in every case.

Put β=log₂ρ<1/2 as in the entropy note. Short blocks with fewer than eight copies cost O(R) for their cyclic part by the elementary T estimate. In fact for those copies we can use the transient estimate below on one traversal repeated at most seven times. Longer blocks cost O(R^(1/2+β)) for complete copies.

## Nonrepeating stretches

Consider a stretch of transitions within a fixed R≤4M² with no repeated starting defect. This includes a single minimal cycle. Backwards, each step takes f to d≤(R+f)/2. After O(log(2M)) backward steps the positive excess over R is below one and thus zero. Discard these final steps. The remaining states are in (0,R]. If the stretch is shorter, simply charge all its steps to the discarded portion.

The mod-3 and mod-5 argument in the entropy note, discarding at most four initial transitions and at most three strict rank increases, splits the rest into at most four runs of constant t modulo 4, with class 1 or 3. In each run omit the last L=ceil(log₂ R)+1 starting positions from the count. Every earlier state d/R has a prescribed prefix of L bits, since the following L increments encode at least L digits via d/R=2^(-t)(1+f/R). Use the expansion ending in ones at dyadic endpoints. Distinct states require distinct prefixes. The composition count bounds these positions by O(R^β). Each transition costs at most log₂(R+M).

There are O(log(2M)) blocks by divisor descent in this range. A deterministic backward orbit has a transient part, complete cycles and at most one partial cycle. Apply the distinct-state bound to the transient and partial pieces and to the bounded number of short copies. Their combined cost is O(M^(2β) log²(2M) + log³(2M)). The longer cycles sum to O(M^(1/2+β)) by R≤M+2 and geometric descent. Both estimates are o(M). For R>4M² use the halving argument in the linked closed-run note. Thus for starting cost s₀ the closed suffix adds at most

    O(√(s₀ log(2M)) + M^(1/2+β)),

since 2β<1/2+β and the logarithmic factors are absorbed.

## A sharper entry bound by grouping rows

Only the simple closing case needs improvement. In the notation of the closed-run note, the preceding k rows satisfy k≤s+1 and 2^s<M. Sort those k powers increasingly as x₁,…,x_k for this estimate alone. Write V_j=2∏_{i≤j}x_i and let O be the denominator of their full reduced half abundance with defect d≤M. The shortfall of the j-prefix lies between 1/V_j and d/O+∑_{i>j}1/(x_i+1). The upper bound follows by multiplying the full ratio by the missing reciprocal factors.

Start at j=0. Whenever O>2M V_j, the remaining reciprocal sum exceeds 1/(2V_j). There must exist 1≤i≤k−j with x_{j+i}≤4i² V_j, since ∑_{i≥1}1/i²<2. Take this entire group. Then

    V_{j+i} ≤ (4i²)^i V_j^(i+1).

Divide its binary logarithm by 2^(j+i). The previous normalised logarithm has coefficient (i+1)/2^i≤1. The extra term is at most C 2^(-j) since i log₂(4i²)/2^i is bounded. The visited j are strictly increasing. Summation gives log₂ V_j=O(2^j) at every visited point. The procedure stops by k, proving log₂ O=O(log(2M)+2^k)=O(M). In the simple closing case the new closed denominator divides O. The other entry cases have cost O(log(2M)) by the earlier argument. Thus s₀=O(M), proving the claim.

In particular, for sorted increasing full powers (where simple closure is impossible), the stronger a=O(M^(1/2+β)) holds. These are one-sided restrictions. No upper estimate for the necessary defects has been obtained.

## Explicit entry inequality

There is a cleaner choice of weights in the grouping proof. Since ∑_{i≥1}2^(-i-1)=1/2, at a non-stopping point some x_{j+i}≤2^(i+1) V_j. Thus V_{j+i}≤V_j^(i+1) 2^(i(i+1)). The elementary inequalities i+1≤2^i and i(i+1)+2≤2·2^i propagate

    4 V_j ≤ 2^(3·2^j).

This starts with equality at zero. At termination 4O≤2M·2^(3·2^k). The propagation and termination from the group-existence hypothesis are checked in [Entry.lean](Entry.lean). The harmonic estimate giving that hypothesis is on paper.

Consequently, if along a sequence M=O(a) and a tends to infinity, the closing row must be simple. The entire suffix after it costs o(a), and the preceding s is O(log a), so this single row has cost a−o(a). Moreover k≥log₂ a−O(1) from the explicit entry inequality, while k≤s+1≤log₂ a+O(1). Thus only O(1) preceding rows can have cost greater than one. The [earlier dominant-path bound](../../research/erdos1052/erdos1052-h2-dominant-path-2026-12-13.md) then requires log₂ n ≥ 4a−o(a). These are necessary restrictions under the extra peak hypothesis.
