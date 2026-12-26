# The shape of a family near the quarter bound

This is a necessary condition under the [fixed-parameter abc input](Height.md), not a claim that the quarter bound is attainable or that it is necessary for infinitude. Logs are binary. Use the full list and notation of [Overlap](Overlap.md). Write X_i=q_i^e_i, H_i=log X_i, h_i=log q_i. Suppose a→∞ and

    Σ log e_i = (1/4 + o(1))a².

Then m/a→1 and L=log H_m=(1/2+o(1))a. In every fixed interior range δa≤i≤(1/2−δ)a, outside o(a) indices,

* the exponent e_i tends to infinity,
* U_i has a prime factor Q_i with log Q_i=(1−o(1))H_i. This factor occurs once, goes to a later row and has not appeared in the seed or any earlier successor,
* e_i has no bounded odd prime divisor. In particular for each fixed odd prime l, only o(a) exponents in that range are divisible by l.

The Q_i are distinct and the index gap to their receiving row tends to infinity outside o(a) exceptions. Globally, for each fixed K, only o(a) odd rows have e_i≤K. This still allows a sparse set of small simple primes to contribute to the abundance.

Here convergence outside o(a) indices means for each fixed tolerance the number of exceptions is o(a). One may take tolerances tending to zero sufficiently slowly by a diagonal choice.

## One introduction at a time

Call a prime new at step i if first seen in X_i(X_i+1), starting with all prime divisors of 2(2^a+1) already seen. Fix 0<γ<δ/2. Count only new primes whose log exceeds 2^(γa), and let k_i be their number at that step.

At scale 2^x let R(x) count primes with h_i>2^x. The [scale bounds](Height.md) give R(x)≥L−x−o(a) on any interior interval. Near equality requires

    R(γa)=L−γa+o(a).

Indeed an excess εa persists with excess at least εa/2 to the left over a fixed positive multiple of a by monotonicity. Integrating would save a positive multiple of a², exactly as for the low-row count in (7) of Overlap. Use a sufficiently small fixed abc parameter before passing to the limit.

In the scale proof for primes above 2^(γa), the potential increases by at most 1+η+k_i at each step. For k_i≥2 this is at most (1+η)·2^k_i·(3/4), since (k+1)/2^k decreases. Starting with a potential of log at most γa+O_η(log a), reaching H_m gives

    L ≤ γa+O_η(log a)+m log(1+η)+R(γa)−log(4/3) · # {i:k_i≥2}.

Letting η decrease proves that only o(a) steps introduce two or more such primes.

## Two neighbouring rows

By (7) and the loss sum in Overlap, for almost all indices in the stated interval, and also their immediate neighbours,

    log I_i ∼ H_i ∼ b_i,    b_{i+1} ∼ 2 b_i,    log D_i + log A_i + log J_i = o(b_i).

Indeed b_i≥2^(δa−o(a)) by (7) and doubling back from a fixed later index below a/2. The bounds for D_i,A_i,J_i follow from the nonnegative loss. Hence the total logs of all primes below the chosen threshold among the m bases are negligible. Also log gcd(I_i,U_i)=o(b_i) by (4) there. The adjacent-cut abc inequality in [Upward](Upward.md) gives

    log rad(I_i U_i) ≥ (1−o(1)) b_i.                           (1)

Here and below the fixed-η errors are made arbitrarily small after taking limits. Applying abc instead to I_i+J_i A_i D_{i+1}=D_i X_i, dividing out the common gcd, gives

    log rad(I_i) + h_i ≥ (1−o(1)) b_i.                        (2)

Indeed the radical after reduction by g is at most rad(I_i) q_i D_i J_i A_i D_{i+1}/g. Restoring g drops a favourable term.

Suppose the base q_i is new and above the threshold. Then no large prime of U_i is new, except at one of the exceptional multiple introductions. Every previously seen prime of U_i divides I_i since it belongs to a later row and was supplied earlier. Thus log rad(U_i)=o(b_i) by the gcd bound. Since I_{i+1} divides I_i U_i,

    log rad(I_{i+1}) ≤ b_i+o(b_i) = (1/2+o(1)) b_{i+1}.

By (2) at the next step, h_{i+1}≥(1/2−o(1)) b_{i+1}. This base is above threshold and must be new since otherwise it divides J_{i+1}, whose log is negligible. Hence log rad(U_{i+1}) is negligible too, contradicting (1) at i+1. This excludes new large bases at almost all these steps.

Thus h_i=o(H_i), either because the base is small or because it divides J_i. Applying abc to X_i+1 now requires log rad(U_i)≥(1−o(1))H_i since A_i is negligible. Previously seen factors and below-threshold factors together contribute o(H_i) by the gcd and size bounds. There must be exactly one new large factor Q_i and it has the claimed size. Its square cannot fit. This leaves open whether small bases were supplied earlier.

If l is a fixed odd prime dividing e_i, then q_i^(e_i/l)+1 divides X_i+1. Both this divisor and its cofactor have log at most (1−1/l)H_i+O(1), so neither contains Q_i for large i in the family. For any fixed distance d, a receiver within d steps would have log J at least log Q_i and b at most 2^d b_i, contradicting the small loss at one of the next d steps. This proves the index-gap assertion.

## Bounded exponents globally

For every fixed δ>0 sufficiently small, rows with i≥(1/2−δ)a have log H_i≥(1/2−2δ)a eventually, by a good interior row just below this interval and monotonicity. If e_i≤K then log h_i≥(1/2−3δ)a there. The same scale count R((1/2−3δ)a)≤3δa+o(a) bounds their number. The first δa rows cost at most δa exceptions and the interior count is o(a). Let δ decrease to zero.
