# A simultaneous lower bound on every incoming and outgoing cut

Let n be unitary perfect. Label each vertex by a prime p dividing n and put X_p=p^e_p for the full power. For every odd prime r draw v_r(X_p+1) edges p→r, each weighted by the integer r. The [product identity](lean-base/Core.lean) gives exactly e_r incoming edges. The binary vertex always stays outside our cuts.

**Paper theorem.** Except for O(Q/(log Q)^4) odd primes q in [Q,2Q), uniformly in n, the following holds for **every** set S of odd vertices containing q that receives d≥1 copies of q from outside. Let B be the product of all other incoming edges, and V the product of all outgoing edges. Then

    B V d² ≥ Q/(log Q)^12.                                     (1)

All products count multiplicities. There is no restriction on the number of repeated primes, internal cycles, or size of the set. In particular S can absorb the whole downstream graph, provided q still receives some external supply. This goes beyond a [single origin's simple forest](Net.md). An internal payment cancels even if it is passed around arbitrarily many times.

## 1. Small witnesses

Write L=log Q and Z=Q/L^12. Work at sufficiently large Q. For each q violating (1), choose one violating d and then, with that d fixed, minimise BV over all eligible S, breaking ties by smallest cardinality. Write S_q for this choice. By the [exact cut identity](../research/erdos1052/erdos1052-cut-integer-gap.md),

    2^c V = q^d B A,       A=∏_{p in S_q}(1+1/X_p),       1<A<2,

where c is the sum of the 2-adic costs of S_q. Hence

    |S_q| ≤ c ≤ 1 + d log₂(2Q) + log₂ B = O(d L).

## 2. Intersections force one tag inside the other set

Suppose q≠r, q outside S_r and r outside S_q. Put I=S_q∩S_r. No edge can go from I to q, since that would contribute at least Q to the outgoing product of S_r, contradicting its choice. Likewise none goes from I to r. Thus deleting I from both sets leaves each chosen d unchanged.

For the product P(S) of all edges crossing in either direction,

    P(S_q) P(S_r) = P(S_q ∖ I) P(S_r ∖ I) W²,

where W is the product of all edges between I and the complement of the union. This follows by checking edges between the four regions. Since P=q^d BV on a q-cut and both tagged powers are unchanged, the product of the two BV scores cannot increase on deletion. By minimality neither can decrease, so both remain equal. The tie break now forces I empty.

## 3. Controlling overlaps by scale

Group the chosen witnesses by D ≤ d < 2D for powers of two D ≤ √Z. Join two witnesses if they intersect. By step 2 each adjacency can be oriented from a set to a tag it contains. Each outdegree is O(DL) by step 1. The same bound holds on every induced subgraph, so each has a vertex of degree O(DL) by averaging. Deleting these vertices and colouring in reverse gives O(DL) colours, with pairwise disjoint sets in each colour.

The sum of log A within each colour is at most log 2 by unitary perfection. Thus at most O(Q/L^5) witnesses in this band have log A > D L^6/Q. There are O(L) bands, so all these exceptions together cost O(Q/L^4). The factor D in the threshold is important when nested cuts are allowed.

## 4. Counting the rest

For each remaining witness put ε=D L^6/Q. Then

    0 < c log 2 + log(V/B) − d log q ≤ ε.

For fixed d,B,V the range of c has length at most d+ε/log 2, hence O(D) integer possibilities. At each c the possible q lie in an interval of length at most 2Qε/d ≤ 2 L^6 by the [spacing inequality](Spacing.lean). There are O(D) choices for d and at most (Z/D²)(1+log Z) pairs B,V by summing the integer hyperbola. Thus the number of candidates in one band is O(Z L^7). Across all bands this is O(Q/L^4), proving (1).

## 5. The global binary budget

A set is closed if V=1. For disjoint closed sets S_i, every input comes from outside their union. Writing I_i for its incoming product and C_i for its binary cost, we have

    ∑ log I_i < (∑ C_i) log 2 ≤ (a+1) log 2,    a=v₂(n).

For a nonexceptional q in (1) supplying such a set, if d=1 then I_i≥Q²/L^12. For d≥2 already I_i≥Q². If I_i=q^d alone then d≥√Q/L^6, giving log I_i≥√Q/L^5.

**A bound without exceptional primes.** Consider any family of disjoint closed sets with I_i=q_i^d_i for distinct q_i in [Q,2Q). Write F=(a+1)log 2/L. Then for any integer K≥1 the family size is

    O(K² + √(KQ) + F/K).                                      (2)

Indeed d>K costs at least K L in log input. For d≤K discard sets with log A>ε, at most (log 2)/ε by disjointness. For each d the remaining sets have O(d) choices of c and O(1+Qε/d) candidate bases per c by spacing. Summing and taking ε=(KQ)^(−1/2) proves (2). For example when Q=a is large, taking K=⌈a^(1/3)/(log a)^(2/3)⌉ gives O(a^(2/3)/(log a)^(1/3)) such sets. This also applies to distinct sink components with single-base input, selecting one per distinct input base.

For a sink receiving several primes the first estimate still applies, but (2) requires the single-base condition. A large incoming product may also be paid into one common sink. Summing over overlapping closures without correcting for multiplicity would charge the same binary cost repeatedly. These estimates do not rule out either concentration or large cycles.

## Verification

[Finite replay](cuts_check.py) checks the exact balance for every odd cut of the five examples, the four-region identity for every unordered pair of distinct cuts, and the disjointness test for minimum witnesses ([results](cuts_check.log)). [Isolation.lean](Isolation.lean) checks a related product inequality even when deletion adds i and j tagged copies, using (d+i)²≤d² q^i for q≥4. In step 2 above both increments vanish. [Spacing.lean](Spacing.lean) checks the real interval bound. The graph and asymptotic arguments remain paper proofs.
