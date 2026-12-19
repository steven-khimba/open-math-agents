# A global bound for the reduced denominators, including cycles

Use the [odd matrix and rational coordinates](Pool.md) T=diag(f)−M and z=T⁻¹c. Write E_i=z_i log 2−log i>0, w_i=E_i/log i, X_i=i^f_i and g_i=log(1+1/X_i). Here i is an odd prime dividing n. The reduced denominator of z_i is h_i. All estimates below are uniform over unitary perfect n. The proof uses no external radical bound.

## 1. Threshold identity

For t>0 put S={i:w_i≥t}, y_i=E_i−t log i, C=∑_{i∈S}c_i. Since TE=g and T(log i)=c log 2−g, summing Ty over S gives

    (1+t) ∑_{i∈S} g_i − t C log 2
      = ∑_{incoming edges to S} y_target − ∑_{outgoing edges from S} y_target ≥ 0.    (1)

The first sum counts copies from the binary source too. Internal edges cancel by column balance. Both signed contributions are nonnegative by the choice of S. Consequently

    |S| ≤ C < 1 + 1/t,

since the entire odd abundance is less than 2. This applies to every vertex, including those with no incoming edge from outside their strongly connected component.

## 2. Direct sparsity for small reduced denominators

For Q≥3 and K≥1 the number of present primes q in [Q,2Q) with h_q≤K is

    O(K² + K √(Q log Q)).                                         (2)

Indeed E_q>ε costs at most 1+log(2Q)/ε bases by (1). For the rest, the rational z_q must lie in an interval of bounded length for 0<ε≤1. At most O(K²) fractions are available, and each covers at most 1+2Qε integers q by logarithmic spacing. Take ε=√(log Q/Q)/K. If all denominators divide a common H, use O(H) grid points and ε=√(log Q/(QH)) to obtain O(H+√(HQ log Q)).

In particular the sum of 1/q over present q≥Y with h_q≤√q/(log q)^4 is O((log Y)^(−5/2)) by summing doubling bands. This removes the single large component alternative in [Pool](Pool.md) for the small denominators. In its window J=(exp(b^0.1),exp(b^0.9)], small-denominator primes have reciprocal mass O(b^(−1/4)). The same two-residue sieve there, applied just to absent primes when their mass exceeds 6 log log b, shows that outside bands with summably small simple-row contribution, present primes with h_q>√q/(log q)^4 carry all but O(log log b) of the window's (0.8+o(1))log b prime reciprocal mass.

A direct consequence independent of the sieve is that all but a uniformly vanishing reciprocal tail of simple rows p have h_p>√p/(log p)^4. For common H fixed the entire sum of 1/q over present q≥Y is O(H/Y+√(H log Y/Y)). These are bounds on the reduced fractions themselves, irrespective of how much cancellation occurred in the determinant.

## 3. Large relative errors occur on a fixed finite set of full powers

Fix 0<δ≤1. There are fewer than 1+2/δ vertices with w_i≥δ/2. Between δ/2 and δ choose the midpoint t of a longest gap in these values, including the endpoints in the partition. Every w_i is at distance at least

    ρ = δ/(4(2+2/δ))

from t. For S at this threshold each edge on the right of (1) contributes at least ρ times the log of its prime. Therefore, for the input and output products I,V,

    log(IV) ≤ 2 log 2 / ρ,        |S| ≤ C < 1+2/δ.

Every vertex with w_i≥δ belongs to S. For nonempty S the [exact cut identity](Cuts.md) fixes its abundance at the rational 2^C V/I. Only finitely many triples C,V,I are possible. Given a fixed rational abundance greater than one and a fixed number of rows there are only finitely many choices of their full powers. In increasing order the first power x satisfies (1+1/x)^|S|≥2^C V/I. Divide out its factor and repeat.

Quantitatively, with m=|S| and P the product of a proper prefix of the sorted powers, the remaining abundance is at least 1+1/(2IP) since the prefix abundance is less than 2. Its log is at most m/x for the next power x, so x≤4mIP. Iteration gives log ∏X_i over S at most (2^m−1)log(4mI). Hence w_i tends uniformly to zero as X_i tends to infinity, with w_i=O(1/log log X_i) for large X_i.

For a fixed base q and bounded h_q, the relative error has a positive lower bound because log₂ q is irrational and z_q is rational on finitely many grids above it. Thus **f_q cannot escape at a fixed base with bounded reduced denominator**. This applies even to a single bounded coordinate with unbounded denominators elsewhere.

## 4. Consequences and limits

For a sequence with a=v₂(n) tending to infinity and bounded common H, (2) ensures uniform tightness of odd abundance. After diagonal extraction every fixed base has a finite limiting exponent by section 3, with zero allowed. The limiting odd product equals 2. It must have infinite support, since a finite product already equal to 2 would eventually occur inside an actual n along with a binary factor greater than one. This scenario still requires an exclusion argument. An unbounded H also remains possible.

[Level.lean](Level.lean) checks the finite matrix sign inequality. The [exact replay](level_check.py) checks (1) and the cost bound for distinct sets observed on a grid of 1,024 thresholds for each known example, comparing rational powers after clearing denominators. The [results](level_check.log) are finite tests. Spacing, the cut argument and the limiting consequences remain paper proofs.

## 5. A pointwise bound from distinct suppliers

If N≥2 distinct simple odd primes p≤B pay q, then E_p=g_p+∑ M_pj E_j≥E_q. All N of them lie in the threshold set at t=E_q/log B. Thus

    E_q < log B / (N−1).

This counts suppliers inside cycles as well. If z_q=m/h in lowest terms, the integer 2^m−q^h is positive, so h E_q ≥ log(1+q^(−h)) ≥ 1/(2q^h). Consequently

    N−1 < 2h q^h log B.

In particular for the medium targets of the [retained supplier bands](Suppliers.md), N>2^b/(q b⁴), B=2^(b+1) and q≤exp(b/log b). It follows uniformly that h≥(log 2−o(1))b/log q. To see this take logs of the preceding bound, treating h>b separately, and use log q=o(b). This weaker pointwise conclusion permits no exceptional target. It complements the stronger distributional bound in section 2.
