# A uniform power saving in the peak reduction

This argument uses the constant-form abc input in the earlier notes and the [closed-run bound](../frontier-new/spacing.md). It is a paper deduction. For any order, with M bounding just the defects in the final closed suffix and its immediate predecessor,

    a ≪ M^(1−2^(−32)).

This removes the repeated-width restriction from [the initial growth estimate](README.md). It does not bound M from above. Logs are binary.

## Two neighbouring integers

Use U_i,V_i,E_i,H_i,G_i, δ_i, J, k and the grouping procedure of the initial estimate. The case requiring attention is simple closure with closing prime p. The sorted rows of J are x_1<...<x_k. Fix η=2^(−24), and call a singleton addition i good if log x_i≥(1−η) H_{i−1}. For such a step

    log E_{i−1} ≤ η H_{i−1}+2,      H_i ≤ 2H_{i−1}+2.

Write u=U_{i−1}, v=V_{i−1}, e=E_{i−1}, f=E_i, x=x_i, H=log v. Then

    e(x+1) = u+(e+f),        ex = v+(f−e).

Both differences are nonzero. Indeed f=e would give x|v, impossible by oddness and distinct prime bases. Also u≥v/2.

If i and i+1 are good and H exceeds an absolute threshold, then

    log rad U_i ≥ 0.95 H,     log rad V_i ≥ 0.95 H.            (1)

To see this, e,f≤2^(3ηH), and 0<|difference|≤2^(4ηH) in either identity. Divide the three terms by their gcd, which is at most the absolute difference. In the second identity move a negative difference to the other side. The largest primitive term is at least 2^(H−1−4ηH). The radical of the primitive triple is at most e times the absolute difference times rad U_i or rad V_i respectively, since U_i=u(x+1) and V_i=vx. Apply abc with exponent 101/100, then absorb the constant by raising the threshold. This proves (1).

## Opposite requirements on prime factors

Call i productive if the product of primes dividing x_i+1 for the first time in U_i has log at least H_{i−1}/16. The prime 2 has already occurred for i>1. A row is heavy if its exponent is at least 16.

Consider a run of good additions starting at sufficiently large H. Within the run, apart from the last position, no two consecutive positions can both be unproductive. If i−1 and i were both unproductive, then

    log rad U_i ≤ H_{i−2} + H_{i−2}/16 + H_{i−1}/16
                 < 0.95 H_{i−1},

using H_{i−1}≥(2−η)H_{i−2}. This contradicts (1).

Similarly no two heavy positions at distance one or two can occur there. If h is the earlier and i the later, then

    log rad V_i ≤ H_{i−1} − (15/16) log x_h + (log x_i)/16.

Here log x_h≥H_{i−1}/5 for sufficiently large starting H, by the upper growth H_j≤2H_{j−1}+2 over at most two steps and goodness at h. Also log x_i≤H_{i−1}+2. The bound is below 0.95 H_{i−1}, again contradicting (1).

Now take any productive i with at least six more good positions after it in the run. The part of x_i+1 paid to rows through i+5 divides E_{i+5} by simultaneous column capacity. Since i+6 is good,

    log E_{i+5} ≤ η H_{i+5}+2 ≤ η·64(H_{i−1}+2)+2 < H_{i−1}/16.

Thus at least one new prime must be sent beyond i+5 or outside J. The latter possibility is only p. Otherwise its row q^b is at least x_{i+6}, so

    b log q ≥ (1−η)(2−η)^6 H_{i−1},    log q≤H_{i−1}+3.

Hence b≥16. These recipients are distinct across productive positions because the selected primes are new. The outside exception p can occur only once in the entire argument.

## Counting runs

If the stop occurs before reaching the fixed threshold, then S≤log₂(2d)+H_{j*}=O(log(2M)) immediately. Otherwise start at the first visited cut with H above the absolute threshold (choose it above 10^9 and the threshold for (1)). Ignore all earlier rows, whose count is bounded by an absolute constant before a possible crossing group. A crossing group of unbounded length must itself be counted as bad. Equivalently, classify as bad every nonsingleton group in its entirety, every nongood singleton, and the bounded number of good singletons starting below threshold.

Let b count all bad rows through the stop j*, plus all k−j* unused rows. Let g=k−b and let N≤b+1 be the number of runs of the remaining good positions. A run of length m gives at least m/2−4 productive positions with six successors by taking disjoint adjacent pairs among its first m−6 positions. It contains at most m/3+2 heavy positions by the spacing bound on all but its last position. Comparing distinct mandatory heavy recipients with all available heavy positions yields

    g/2−4N−1 ≤ g/3+2N+b,
    g ≤ 42b+42,      k ≤43b+42.

Each genuine bad row costs a factor at most 2−η in G growth instead of 2. This holds per row of every group of length i≥2 by the (7/4)^i estimate, and for nongood singletons. Unused rows have factor one. The bounded number of small good exceptions costs only an absolute constant. Thus

    G_{j*} ≪ 2^k (1−η/2)^b ≪ 2^((1−2^(−32))k).

Indeed η/(86 ln 2)>2^(−32). The stop gives O≤2d V_{j*}, and S≤log O with k≤s+1≤log M+1. Therefore S≪M^(1−2^(−32)). The remaining suffix costs O(√(S log(2M))+M^(5/8)). This proves the stated exponent. The repeated closing and no-switch cases use S=O(log(2M)) as before.

The required opposite estimate M=O(a) for a suitable order would now suffice to establish finiteness. No such estimate has been proved.

## Stronger explicit constants

One can take the saving **2^(−15)** instead of 2^(−32) in the preceding theorem, the [size bound](size.md) and the [boundary bound](boundary.md). Here are all changes.

* Use η=1/512. The common gcd in each abc identity and the absolute difference are bounded by 2^(H/128). With the abc log constant plus one at most H/100, (1) follows even on bounding the log cost of e and the difference by H/128 each.
* Require new prime product of log at least H/8. Two consecutive failures would give an upper bound (9/8)H_{i−2}+H_{i−1}/8, strictly below 0.95 H_{i−1} since H_{i−2}≤(10/19) H_{i−1}.
* Heavy now means exponent at least 12. For two heavy rows at distance one or two the upper bound becomes H−(11/12)H/5+(H+2)/12, still strictly below 0.95H.
* Use four following good positions. The output paid through i+3 divides E_{i+3}, with log at most 16η(H+2)+2 < H/8. The next available row has log at least (1−η)(2−η)^4 H ≥ 14H. Since the new prime has log at most H+3, the exponent is at least 12. The previous run-count inequalities hold unchanged, even if the last six positions are still omitted.
* Each penalised row contributes a normalised factor at most 1023/1024. The integer inequality 2·1023^720≤1024^720 gives a loss of at least one bit per 720 penalised rows. Since 43·720<32768, the saving 2^(−15) follows, absorbing bounded exceptions and rounding. In the boundary statement use b≥(k−6z−36)/43 whenever this is positive.

[Dual.lean](Dual.lean) checks both neighbouring identities and nonvanishing, the numerical abc implication and spacing margins, the heavy-destination estimate, counting implications and the integer block penalty. It does not import abc or check the full proof. The [independent review](../audit-new/two-radicals-review.md) addresses the original parameter set and the full-product variant. The precursor restrictions [for linear peaks](quadratic.md) are superseded, since this argument rules out such a sequence under the stated inputs.

The [second review](../peak-new/two-radicals-review.md) checks the improved parameters. The exact integer comparison in Dual.lean uses 720 rows per bit, avoiding a rounded logarithm.
