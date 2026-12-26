# A superlinear support bound with no seed count hypothesis

Let n be unitary perfect, a=v₂(n)>0 and m the number of distinct odd prime factors. All logarithms are binary. Write

    E = max(0, log(n/8^a)),     D = log(a/(1+E)).

As D tends to infinity,

    m ≫ D log D / log log D.                                      (1)

In particular if E≤a^(1−δ) for fixed δ>0, then

    m ≫_δ (log a)(log log a)/(log log log a).

There is no bound assumed on the number of prime factors of 2^a+1. The proof combines exact cancellation of odd inputs with two geometric expansions. The second expansion is needed because the odd part of a seed successor can be very large even when E is small.

## Accounting

Put Y=2^a+1. Let S be its prime factors and T all other odd primes of n. For each odd prime p of n put X_p=p^v_p(n), X_p+1=2^t_p h_p with h_p odd, and z_p=log(X_p+1). The [size identity](ScaleDensity.md) gives, with V=∏_S X_p/Y an integer and H=∏_T h_q,

    log(VH) ≤ E+2m.

For q in T, B_q=(q+1)/2^t_q is integral and ≤h_q. Also X_q/q≤2h_q since 2^t_q≤q+1. Assign each q in T to a single odd supplier p with q dividing h_p. This is possible since ∏ h_p=V∏_T X_q. Writing u_p=h_p/∏_{assigned q} q gives

    ∏ u_p = V∏_T (X_q/q),     Σ log u_p ≤ E+3m.                  (2)

The crucial feature is that each assigned q occurs just once in this description.

Suppose (1) fails. Along a sequence with D→∞ take

    L=log D,    m=o(D L/log L).

We use little-oh estimates along this sequence. In particular m≤D² eventually.

## Selecting a size and closing the small rows

Choose a power of two B in the interval

    (1+E) 2^(D/2) ≤ B ≤ a/2.

There are order D choices. We can choose one with all three properties below.

* The sum of z_p for seeds with z_p<B/L is o(B).
* The number of children assigned to seeds with B/L≤z_p<B is o(L).
* The number of rows of T with B/D⁴≤z_q<B is at most D^(1/4).

Indeed a fixed seed of size z contributes at most 2/L to the sum over B of (z/B) times the indicator of z<B/L, by geometric summation. A child occurs in the second count for at most 1+log L choices, and a row in the third for at most 1+4 log D choices. After dividing the three statistics by B, L and D^(1/4) respectively (the first statistic is the unnormalised sum), the mean of their sum is o(1). Take a minimiser.

Work with the entire prefix z_p<B. Its abundance ratio, starting at 1/2, is strictly below 1 and has deficit at most (m+1)2^(−B), since each omitted reciprocal factor loses at most 2^(−B), including the binary row.

Absorb all seeds of size below B/L and all T rows of size below B/D⁴ into the initial fraction 1/2. Also absorb every T child assigned to any absorbed seed. Such a child belongs to the prefix: q≤X_p+1 and log(X_q/q)≤1+E+2m=o(B), so z_q≤z_p+2+E+2m<B. The extra rows have total size at most the sum of absorbed seed sizes plus 2m+log H, by disjoint assignment. The initial T rows have total size at most mB/D⁴. Thus the resulting reduced fraction U/W has

    log U=o(B),   log W=o(B),   log oddpart(U)≤2E+5m.           (3)

For the last assertion every assigned q from an absorbed seed cancels against the corresponding denominator X_q. The only possible odd numerator left divides the product of the absorbed seed remainders u_p and the absorbed T odd parts h_q. This is the reason for including the children before expanding.

## Selecting which prime factors to expand

Call the remaining prefix rows active. Active seeds have z_p≥B/L and at most o(L) assigned children altogether. For each of those children (whether or not its own row is active) put

    g_q=log(B/t_q) ≥ 0,

since 2^t_q≤q+1≤X_p+1. We can choose D^(1/2)≤g≤D^(3/4) such that

    Σ_{g_q≤g} g_q = o(g).                                        (4)

Indeed the integral of the left side divided by g against dg/g over this interval is at most the number of children, since ∫_{x}^∞ x dg/g²=1 for x>0. The interval has logarithmic length of order L. Choose a point at or below the mean. Call children with g_q≤g expanded, leaving all others unexpanded. An unexpanded child has log q≤B 2^(−g)+log B_q. The sum of their log sizes is at most mB 2^(−g)+log H.

## A positive polynomial approximation

Write F for the product of (1−1/(X_p+1))^(−1) over active rows. Then

    0 < W−UF ≤ W(m+1)2^(−B),     F≤2.

For each active row truncate its geometric expansion at l=floor(4B/z_p), retaining l=0. For a T row use (X_p+1)^(−l)=h_p^(−l) 2^(−l t_p). For an active seed use

    (X_p+1)^(−l) = 2^(−l t_p) u_p^(−l) ∏_{assigned q} q^(−l).

Leave unexpanded q as odd denominators. For an expanded q and l≥1 use

    q^(−l) = (B_q 2^t_q)^(−l)
             · Σ_{v≥0} binom(l+v−1,v) (B_q 2^t_q)^(−v),

truncating at v=floor(8B/t_q). For l=0 take just the factor 1. Denote the resulting product of finite sums by F₀.

    0 ≤ F−F₀ ≤ 2^(−3B)                                         (5)

eventually. The relative loss in each first truncation is at most 2^(−4B). In a second truncation the omitted sum, even before dividing by the full sum ≥1, is at most

    2^(−4B) (1−2^(−t_q/2))^(−l) ≤ 2^(−4B+2l),

by summing the negative binomial series at half the exponent. Here l≤4L. The loss of a product is bounded by the sum of relative losses. For positive sums the maximum relative loss of any summand bounds that of the sum. There are at most m rows and m assigned children, so F≤2 gives (5).

The number N of terms before collecting equal exponents satisfies

    log N ≤ (D^(1/4)+o(L)) log(1+4D⁴) + Σ_{expanded q} (g_q+4)
          = o(g).                                               (6)

Indeed every active seed with a child is counted by the second selection property, and one with no child would have z_p≤2+E+3m<B/L by (2) and t_p≤2 on S. This last seed cost bound follows because primes 7 modulo 8 have odd order for 2. Formula (6) counts multiplicities of choices of l and v, not the sizes of binomial coefficients.

An odd common denominator Q for the terms apart from powers of two can be taken as the product of

* h_p^(floor(4D⁴)) for active T rows,
* u_p^(floor(4L)) and q^(floor(4L)) for the active seed remainders and unexpanded children respectively,
* B_q^(floor(4L)+floor(8·2^g)) for expanded children.

Then

    log Q ≤ O((D⁴+2^g)(1+E+m) + LmB 2^(−g)) = o(B 2^(−g/2)).    (7)

This uses B≥(1+E)2^(D/2) and g≤D^(3/4). Each binomial coefficient has log at most l+v≤4L+8·2^g, so the log of their product in any one term is also o(B 2^(−g/2)).

## The integer gap

By (3) and (7), QUF₀ is a sum of N terms c_i 2^(−e_i), with integer e_i of either sign and positive integer c_i≤2^R for R=ceil(B 2^(−g/2)). Indeed move all powers of two in U into the exponents. For each term exclude integer shifts 0≤j≤B/4 with

    0 < e_i−j ≤ R+ceil(log N)+2.

The number excluded is at most N(R+ceil(log N)+2)=o(B) by (6). For a remaining shift Q 2^j U F₀ is an integer plus a nonnegative remainder ≤1/4. The integer Q 2^j W is strictly larger. Therefore

    3/4 ≤ Q 2^j (W−UF₀)
        ≤ Q 2^(B/4) (W(m+1)2^(−B) + U 2^(−3B)) = o(1)

by (3), (5) and (7). This contradiction proves (1).

The argument leaves open sequences with more rows or with E comparable to a or larger.

## Local version with no size restriction on n

In fact let S be **any** subset of the odd bases and T its complement. Define a measure of the payments between elements of S below the cutoff by

    I = Σ_{p in S, z_p<a/2} Σ_{q in S} v_q(X_p+1) log q,
    E* = I + Σ_{q in T} log h_q.

Then (1) holds with D*=log(a/(1+E*)) in place of D whenever D* tends to infinity.

Here are the changes needed in the proof. Only assign q in T when it divides at least one successor from S with z_p<a/2, and assign it to one such p. For those S rows the product of u_p is at most 2^I ∏_T(X_q/q). Indeed all copies sent to S cost exactly I, and at most v_q(n)−1 copies of each assigned q are left after its assignment. Thus the log of this product is at most E*+m. The full log of H is at most E*, so all preceding numerator, excess and denominator bounds apply. No estimate for u_p on unused S rows is required, since B≤a/2. In selecting B use **all** odd rows, not just T, for the third count. Its average bound is unchanged. This now accounts for every active row in (6), including members of S having no children even if t_p is large. The rest of the proof is unchanged. For the original seed choice, I≤log V by the valuation budget, so this recovers the first result as well.

### An obstruction involving two successive payments

Suppose along a hypothetical family with a→∞ we have

    m = o((log a)(log log a)/(log log log a)).

Then for *every* fixed ε in (0,1), eventually there are distinct odd bases p,q with

    z_p < a/2,    v_q(X_p+1) log q ≥ a^(1−ε),
                  log h_q ≥ a^(1−ε).                            (8)

Indeed choose S by log h_q≥a^(1−ε). If (8) fails then E*≤(m²+m)a^(1−ε) and D*≥(ε−o(1))log a. This contradicts the local theorem on any infinite failing subsequence. There is no self-payment since p does not divide X_p+1.

The second row q in (8) in turn sends at least a^(1−ε)/m bits to a single odd base, by factoring h_q among at most m recipients. This last base may be p. Furthermore the first payment already belongs to H if p is outside the original seed set, and is bounded by log V if both are seeds. If p is a seed and q is not, then h_q divides H. Thus in all cases log(VH)≥a^(1−ε), consistent with the size alternative. The location and two consecutive large payments in (8) are extra information beyond a lower bound on n.

### Distinct sources at separated scales

There is a quantitative refinement of (8). For any real 1≤A≤a/2, in the local version replace the cutoff a/2 in I by A and take D*=log(A/(1+E*)). The proof works verbatim with the dyadic choices (1+E*)2^(D*/2)≤B≤A, since the binary loss is still at most 2^(−B). In particular all constants are uniform in A. By inversion there is an absolute constant c such that for large m, at every cutoff,

    1+E* ≥ A 2^(−F),     F=c m log log m / log m.

Indeed when D*≤√m the bound is immediate, and otherwise log D*≥(log m)/2 while (1) gives D*=O(m). Increasing c handles bounded D* as well.

For A≥2^(2F) take the threshold T₀=A 2^(−2F). Choose S by log h_q≥T₀. If no payment of at least T₀ bits joins two such bases from a source with z_p<A, then 1+E*≤1+(m²+m)T₀<A 2^(−F) for large m. Hence some p,q satisfy

    A 2^(−2F) ≤ v_q(X_p+1) log q ≤ log h_p ≤ z_p < A,
    log h_q ≥ A 2^(−2F).

The intervals [A 2^(−2F),A) are disjoint for A=(a/2)2^(−2Fj), j=0,1,... until A<2^(2F). Thus there are at least floor(log(a/2)/(2F)) distinct first suppliers. Under the sparse support hypothesis of (8), F=o(log a), so this count tends to infinity. Here m→∞ already follows from the integer gap bound in [ScaleDensity](ScaleDensity.md), taking every row exceptional. Nothing in this argument requires the second recipients to be distinct.
