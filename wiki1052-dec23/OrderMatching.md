# Many suppliers to one prime force other distinct recipients

Use binary logs. Let n be unitary perfect with a=v₂(n), and take d|a with a/d odd. Assume d is a power of two or a power of two times one odd prime power. Put

    Q = {q prime : ord_q(2)=2d},    X_q=q^v_q(n),   V=∏_{q∈Q} (X_q / q^(v_q(2^d+1))),

where the quotient in V is taken separately for each q. Every q in Q is a seed of n. Fix an odd prime r coprime to d. Write

    X_q+1=2^t_q r^h_q H_q,      gcd(H_q,2r)=1,      W=V∏_{q∈Q} H_q.

Include arbitrary lifts, extra suppliers, repeated bases and cycles. No bound on a/d is needed.

## Result

Suppose ord_d(r)≥d^α with 0<α≤1 fixed. Fix C>α. As d grows, either W>d^C or the following both hold. Write L=log d.

* For any fixed 0<β<α at least (α−β−o(1))L/log L distinct seeds q have d^β≤log X_q<d^α. For r≡3 modulo 4 these seeds are **simple**. Each sends at least d^β/2 bits to r. With at most two exceptions each also supplies some other odd prime.
* Choose any κ>C/(α−β) and 1<λ<κ/(κ−1). There is a matching of at least (log L)^λ such seeds to distinct other prime recipients s≤L^κ. This permits r to be shared by every supplier and s to receive arbitrary other payments. If r is the only split prime, at least order L/log L disjoint pairs exist with s≤L^κ.

In particular for d a growing power of a fixed prime other than r, any α<1 works by lifting the order from the prime (from 4 for powers of two). For r≡3 modulo 4 the same result holds under the weaker cost condition ∏H_q≤d^C without V. At the scale W≤d^(1+o(1)) and order d^(1−o(1)), the number of disjoint pairs exceeds every fixed power of log log d by choosing β small and κ close to 1. None of these conditional matching statements bounds the total W from above.

## Normalisation

If d has odd prime divisor p, put b=d/p and F=(2^d+1)/(2^b+1). Otherwise put b=0 and F=2^d+1. As in [ThreeDispersion](ThreeDispersion.md), the product of the original powers in Q is F/u where u is either 1 or p, and u=1 for b=0. In particular with N=d−b,

    F/2^N=(1+2^(−d))/(1+2^(−b))  if b>0,
    F/2^N=1+2^(−d)                 if b=0.

## When the suppliers must be simple

For q≠r, if r divides q^e+1 put f=ord_r(q)/2, so e/f is odd and f≤(r−1)/2. Lifting bounds the r-part by (q^f+1)e. When e>f we have f≤e/3. If f itself has an odd divisor l>1 and e=f, the factor q^(f/l)+1 is coprime to r by the order condition and has 2-part at most 4. In either case log X_q≪_r log H_q for q≥2d+1 and d large, as also when r is absent. Thus any repeated row with log X_q≥d^β must have e=f a power of two and q^e already dividing 2^d+1 (otherwise V≥q, contradicting log q≥d^β/f). In particular all rows in the interval are simple if r≡3 modulo 4, since f divides (r−1)/2.

For r≡3 modulo 4 the same argument bounds log V≪_r ∑ log H_q just by summing over repeated rows. Hence the product bound on the H_q alone suffices throughout, since only log V=O_{C,r}(L) is used. Here t_q≤2 by the quadratic supplement for 2, which excludes q≡7 modulo 8, and a power q^e cannot be 7 modulo 8 either.

## Prefix and counting

List Q by increasing X_i, set S_i=∑_{l≤i} log X_l, A_i=∏_{l≤i}(1+1/X_l), and let m=|Q|. Define

    R = u ∏(X_l+1)/(V 2^N),       R/A_m=F/2^N.

Since q≥2d+1 and log V=O_C(L), m=O(d/L). All t_q≤2 by the quadratic supplement for 2. Hence v₂(R)<0 and R differs from every prefix A_i. If b>0 insert one additional event at height b. After it replace R by R(1+2^(−b)), whose dyadic valuation is still negative. With the next event height Z (either log X_(i+1) or b, and finally d as cutoff), the ratio of the current R to A_i differs from one by O((m+1)2^(−Z)), by the normalisation and telescoping. Only events below d are needed.

As in the [draft](../output/pdf/UnitarySums.pdf), apply [Matveev's real product bound, Theorem 2](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7) on 2, r and the rational coefficient u∏H_q/(V A_i), multiplied by 1+2^(−b) after the extra event. Its log height is O_C(L+S), where S is the sum of the preceding event heights, and exponents on 2 and r are O_r(d). Thus

    Z ≤ C' L (L+S).

For all X_i with log X_i<d^α the integers B_i=2^(t_i−1)H_i are distinct. Indeed B_i r^h_i≡1 modulo d and 0≤h_i<d^α≤ord_d(r). Equal B_i would give identical h_i and X_i. Their number k satisfies k!≤2^k d^C, hence k=O_C(L/log L). This bounds the sum of event heights below d^β by O_C(L d^β). Each successive event multiplies L+S by at most 1+C'L. Reaching the first height ≥d^α, or the final cutoff, therefore takes at least (α−β−o(1))L/log L events in the interval, of which at most one is the extra event. Every row there has h_i log r≥d^β−2−CL, and only B_i=1,2 allow H_i=1.

## Allowing larger products

For any fixed A≥1 the **first** conclusion still holds if log W≤L^A, or if ∑ log H_q≤L^A for r≡3 modulo 4. In the proof above replace CL by O_r(L^A) in the lift and payment bounds. The coefficient height is now O_r(L^A+S), so each event multiplies L^A+S by at most 1+C′L. The distinct B_i give log(k!)≤k+L^A, hence k=O(L^A). At the lower cutoff L^A+S is O(L^A d^β), which changes its logarithm by only O_A(log L) compared with βL. The same event count follows. See [TerminalPacking](TerminalPacking.md) for a consequence.

## Matching

At most CL/(κ log L) rows have H_i>L^κ, leaving order L/log L rows. Take a maximal matching to primes dividing these H_i. All unmatched rows have H_i supported on the matched primes. If there are fewer than (log L)^λ matched primes, the number of possible unmatched H_i is, for 1−1/λ<σ<1/κ, at most

    L^(κσ) ∏_{s matched}(1−s^(−σ))^(−1) ≤ L^(κσ) exp(O_σ((log L)^(λ(1−σ)))).

Indeed the sum of the first k prime reciprocal σ-powers is bounded by the sum over integers 2 through k+1. This bound is o(L/log L), impossible since each H_i occurs at most twice. If only r is split each other recipient can be used only once. The two sides of the matching are disjoint by their sizes.


## Verification and relevance

[Lean checks](OrderMatching.lean) cover cofactor distinctness, the maximal matching cover and the threshold comparison ([axioms](OrderMatching.log)). [Integer controls](check_order_matching.py) test the corrected identities and the combinatorics ([log](order_matching.log)). The main proof is written. For a hypothetical solution with only 3 split, take r=3. In the small-product case the matching gives many simple seeds each sending a large power to 3 and a whole factor to a different small recipient. The alternative of large outside products remains possible, so this gives no finiteness proof.
