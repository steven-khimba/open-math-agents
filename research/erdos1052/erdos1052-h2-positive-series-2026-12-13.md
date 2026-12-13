# A positive expansion for a seed row with many children

Use the notation of the [seed splitting argument](erdos1052-h2-seed-forks-2026-12-13.md).
All logarithms are base two. A consequence for any sequence of unitary
perfect numbers with a tending to infinity and log n ≤ 3a+o(a) is:

**If a seed row has log X_r ≥ δa for fixed δ>0, then after removing
any fixed number of its largest assigned children, the remaining
children still have total dyadic cost at least c a for some c>0.**
Here c may depend on δ and the number removed. In particular no
seed row with boundedly many assigned children has log X_r comparable
to a in this regime. This applies to every assignment. It leaves open
diffuse configurations and larger n.

## An integer gap test

Take positive integers a,w,U,D_i,t_i with U ≥ 2, at least one index i,
m = min t_i ≥ 2, and

    F = U ∏ (D_i 2^t_i − 1) − 1,      F | w(2^a+1).

There is no bound on the number of indices in this test. Write
Λ = {Σ v_i t_i : all v_i are positive integers}. For each integer
b ≥ 0 let y = a+b, λ = min {k in Λ : k > y} and

    L = 2^b U^floor(y/m) ∏ D_i^floor(y/t_i).

If F > 2wL then

    (1−1/m)(λ−y) ≤ log(2w) + log(L/2^b) + y/m.               (1)

To see this consider G(x) = 1/(U ∏(D_i x^(−t_i)−1)−1). Expand
first in the geometric series over l ≥ 1 and then each inverse power
by the negative binomial formula. This gives G(x) = Σ c_k x^k where
each tuple v contributing to k = Σ v_i t_i contributes

    (∏ D_i^(−v_i)) Σ_{l=1}^{min v_i} U^(−l) ∏ binom(v_i−1,l−1).

All terms are positive, and the support is exactly Λ. Both expansions
converge at x = 2^(−1/m) since D_i 2^(t_i/m)−1 ≥ 1, U ≥ 2 and
D_i 2^(t_i/m) ≥ 2. In particular G(2^(−1/m)) ≤ 1. Thus the tail at
x = 1/2 beyond y is at most 2^(−(1−1/m)λ).

The partial sum w Σ_{k≤y} c_k 2^(a−k) has denominator dividing L
since l ≤ y/m and v_i ≤ y/t_i. It is strictly below the integer
w(2^a+1)/F. The difference is therefore at least 1/L and at most
w/F + w 2^(a−(1−1/m)λ). Subtract w/F < 1/(2L) and take logs to get
(1). No assumption about cancellation between sparse terms is needed.

## Consequence for finitely many large children

Suppose along a sequence that the number of indices is fixed, each
t_i ≥ εa for some ε>0, and log(w U ∏D_i) = o(a). This is impossible.
Indeed, F ≥ 2^m, and for every 0 ≤ b ≤ floor(εa/3) the multiplier
L/2^b has logarithm o(a) uniformly. Thus F > 2wL eventually and
(1) forces λ−y = o(a) uniformly throughout that interval.
But below (1+ε)a there are at most
floor((1+ε)/ε)^(number of indices) tuples of positive coefficients.
A bounded number of intervals of length o(a) ending at their sums
cannot cover all the integers in [a,a+floor(εa/3)].

## Application to unitary perfection

The [weighted estimate](erdos1052-h2-weighted-size-2026-12-13.md)
and M = O(√a) imply N + log W = o(a). Thus |T| = o(a) and the
[accounting bound](erdos1052-h2-seed-forks-2026-12-13.md) gives
Σ_{q in T} log D_q = o(a), where q = D_q 2^t_q − 1. Fix a seed
row r. Its full power X_r equals P w, where P is the exact power
of r in 2^a+1 and w divides W. Its successor is 2^t_r w_r times
the product of assigned children, with t_r ≤ 2 and w_r dividing W.

If the claimed lower bound failed, a subsequence would have
log X_r ≥ δa but total cost outside a fixed number of children
equal to o(a). Pass to limits of the selected t_q/a, padding absent
children by zeros. At least one limit is positive because the logs
of all other factors in X_r+1 total o(a) if all limits vanish.
Retain exactly those children with positive limits. Absorb all the
others in U along with 2^t_r w_r. Then log U = o(a), since the
discarded costs and all log D_q total o(a). With F=X_r this is
precisely the impossible situation above. This also proves the same
conclusion for any fixed selection of children, regardless of how
they are ordered.

## Checks

Run python3 -B experiments/h2_seed_series.py. The replay checks 3,132
small synthetic tuples by exact rational arithmetic, including the
coefficient support, denominators, signs and tail bound. There were
47 cutoff instances with F > 2wL, of which 19 involved multiple
children. The test does not require the tuples to arise from unitary
perfect numbers. The proof above has not been formalised in Lean.
