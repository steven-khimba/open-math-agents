# A quadratic counting bound for successor sizes

All logs are binary. For a unitary perfect n write a=v₂(n)≥6. Among the odd full powers X=p^e below 2^a, mark b arbitrary exceptions. Let m count the others, and let E be the ceiling of the sum of log oddpart(X+1) over these m rows. Then

    log a ≤ log(1+E) + O(b+1 + √((b+1)m)).                       (1)

This removes the logarithmic factor inside the square root in the earlier [block argument](../erdos1052-research/research/erdos1052/erdos1052-h2-block-cuts-2026-12-13.md). The new step is to charge every scale against a summable function of the actual successor sizes. In particular with boundedly many exceptions and E bounded one needs m ≫ (log a)². Constants in the O term are absolute.

A second application is to the [rational product in MovingPrefix](MovingPrefix.md). If ∏(1−2^(−t_i))=B₀/A₀ for infinitely many strictly increasing positive integer indices, then

    #{i : t_i < T} ≫ (log T)²                                    (2)

for sufficiently large T depending on A₀. This gives t_j ≤ 2^O(√j) asymptotically, stronger than a fixed exponential rate. It does not require the indices or Mersenne numbers to be prime. The local residue restriction in [TwoModuli](TwoModuli.md) still gives information on individual spacings.

## Scale lemma

Start with positive integers U₀,V₀ and a finite or locally finite list of successors D_i 2^t_i with D_i odd positive and t_i positive integers. Write z_i=log(D_i 2^t_i). Suppose the sum of log D_i is at most E, and K≥1. Put

    J = ceil(log U₀) + ceil(E) + ceil(log(2K)) + 2.
    B = J 2^d,    d an integer ≥32,    λ=d/B.

Assume that the rows with z_i<B satisfy

    0 < 1 − (U₀/V₀) ∏_{z_i<B} (1−2^(−z_i))^(−1) ≤ K 2^(−B).    (3)

Define f(x)=x for 0<x<1, and f(x)=2^(−x) for x≥1. Then

    Σ_{z_i<B} f(λ z_i) ≥ d/16.                                   (4)

Suppose the sum is smaller. Absorb the rows with λ z_i<1 into U₀,V₀ by multiplying by the successors and their predecessors, respectively. Call the resulting integers U=2^S H with H odd, and V. We have

    log U ≤ J+B/16,    log H ≤ J.

For the other rows in (3), called the large rows here, expand

    W = U ∏ (1−2^(−z_i))^(−1) = U Σ_v 2^(−v·z),

over nonnegative integer vectors. The following bounds use −log(1−x)≤2x on [0,1/2], by convexity and the chord between the endpoints.

    Σ_v 2^(−λ v·z) ≤ 2^(d/8),
    #{v : v·z ≤ B/2} ≤ 2^(5d/8).

Every vector in this last set has Σ v_i≤d/2. Put Q=(∏ D_i)^d over the large rows. Thus Q≤2^(dJ). For a shift j in [0,B/8] integral, the terms of Q 2^j W with v·z≤B/2 and v·t≤S+j are integers, since Q clears the odd denominators.

For each v with v·z≤B/2 forbid shifts satisfying

    0 < v·t−S−j ≤ (d+1)J+d+3.

There are at most 2^(5d/8)((d+1)J+d+3) forbidden shifts, fewer than B/8 since 8(2d+4)<2^(3d/8) for d≥32 (true at 32 and the right side grows faster at each step). Take any remaining shift. All nonintegral terms of degree v·z≤B/2 together contribute at most 2^(5d/8) 2^(−d−3), using QH≤2^((d+1)J). All other terms together contribute at most

    Q 2^j U 2^(−(1−λ)B/2) 2^(d/8)
       ≤ 2^((d+1)J−5B/16+5d/8) < 1/8.

Hence Q 2^j W is an integer plus a nonnegative remainder below 1/2. Since V>W, this yields V−W≥1/(2Q 2^j). Also W≤U 2^(d/8) by λ<1, and V≤2W by (3). Consequently

    B ≤ log(2K)+log Q+j+log V
      ≤ (d+2)J+3B/16+d/8+1 < B,

a contradiction. This proves (4).

## Summing the scales

At fixed J and fixed z>0 the arguments x_d=d z/(J 2^d) shrink by a factor at most 2/3 per step. Below 1 the sum of f is at most 3. Above or at 1 use 2^(−x)≤1/x for x≥1 and sum backwards, giving at most another 3. Thus if (3) holds for d=32 through D and at most l rows occur below the last scale, then

    D(D+1)−31·32 ≤ 192 l.                                       (5)

This applies also if D=31 with the empty sum. In particular for the rational product take U₀=B₀,V₀=A₀, successors 2^t_i, and K=2. The remaining factors have total loss at most Σ_{t≥B}2^(−t)=2^(1−B), strictly positive. Taking D=floor(log(T/J)) gives (2) directly. No subsequence selection is needed in this application.

## Iterating across exceptional rows

Order the rows by z=log(X+1) and process only those with z<a/2. Use a final sentinel at a/2. At any prefix with next value z (possibly the sentinel), the ratio U/V starts at 1/2 and multiplies by (X+1)/X on each processed row. It is strictly below one, and its deficit is at most K 2^(−z) for K=b+m+2. Indeed the remaining rows below 2^a each lose at most 2^(−z) in the reciprocal product. Those above contribute at most (a+1)2^(−a)≤2^(−a/2) by the total dyadic budget. The binary row loses at most 2^(−a). The integer gap also gives z≤log U+log(2K), by separating the case V>2U.

For a run of l ordinary rows take the current U,V as U₀,V₀ and use the same E,K throughout. If the run is nonempty let Z denote its last z. For every B=J 2^d≤Z the prefix stopping just before the first row at or above B satisfies (3). Thus (5) with D=floor(log(Z/J)) or the trivial case D<32 gives

    Z ≤ J 2^(33+14√l).

Across this run J increases by at most lZ+1. Therefore log J increases by O(1+√l), also for an empty run. Each exception at most doubles J by the integer gap bound, with ceiling absorbed because J is integral. Initially J=ceil(E)+ceil(log(2K))+2 and finally a/2≤J. Summing over at most b+1 runs and applying Cauchy–Schwarz proves (1), since the extra log log(2K) is absorbed by the error term.

## Exact size identity and a growth alternative

Let Y=2^a+1, S the set of its prime divisors, T the other odd primes of n and s=|S|. Put

    V = ∏_{r in S} X_r / Y,   C = Σ_{r in S} v₂(X_r+1),
    H = ∏_{q in T} oddpart(X_q+1),    A_S = ∏_{r in S}(1+1/X_r).

Then V is integral by unitary perfection and C≤2s by the [seed order observation](SparseComplement.md). The exact equality

    n/8^a = V 2^(−C) (Y/2^a)² A_S H                              (6)

follows from ∏_T(X_q+1)=2^(a+1−C)H and ∏_T(1+1/X_q)=2/((Y/2^a) A_S). Thus log H ≤ E₊+2s with E₊=max(0,log(n/8^a)). Every nonsimple-Mersenne row in T contributes at least log 3 to log H. Here the excluded type is precisely a Mersenne prime of exponent one, since a higher odd prime power cannot be one less than a power of two by the successor factorisation in [FareyTail](FareyTail.md).

Let M count simple Mersenne rows in T. Take the S rows as exceptions in (1). We have m≤M+(E₊+2s)/log 3 and E≤ceil(E₊+2s). Consequently

    (s+1)(M+E₊+s+1) ≫ (log a)².                                 (7)

Indeed log(2+E₊+2s)=O(√(1+E₊+s)). For bounded s this gives a dichotomy. Either M is at least a constant times (log a)², or n/8^a is at least 2 raised to a constant times (log a)². In particular with bounded s and bounded ratio, the Mersenne count has the quadratic lower bound. If s=o(log a) and E₊ is bounded then M ≫ (log a)²/(s+1).

There is an exact connection to the [denominator bound](FareyTail.md). For any set U of odd rows put R=(1/2)∏_U(1+1/X_p). When U is nonempty its reduced denominator is precisely

    ∏_{q in U} q^(v_q(Y) + Σ_{p odd outside U} v_q(X_p+1)).

Every internal copy cancels by the valuation identity, and there is no remaining factor of two below the line. In particular take U to consist of all rows except simple Mersenne primes. Those excluded rows have no odd outputs. Hence the denominator equals Y with just the seed powers on excluded bases removed. A Mersenne prime other than 3 has odd order for 2, so the only possible removal is 3, and if simple it has valuation one in Y. For this full choice the large denominator is automatic. The Farey bound is useful on *proper* subsets because it forces input across a cut before all the seed powers have been included. Formula (7) uses the scale argument and (6), independently of the Farey computation.

These estimates still permit a dense infinite Mersenne set and arbitrarily many seed primes. They do not prove finiteness.
