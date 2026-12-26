# A strict supplier entropy gap for arbitrary numbers of recipients

Assume only the fixed-parameter rational abc inequality stated in [Height](Height.md), in addition to the unitary perfect identity. Use the [entropy notation](Entropy.md). There are absolute constants δ>0 and K such that for every unitary perfect number with a=v₂(n)>0 and peak log height A≥Ka,

    E ≥ (2+δ)A.

Neither constant is computed here. The corresponding flow statement is false by the equality examples in Entropy. The additional ingredient is that an almost complete payment along a path gives an integer relation between its endpoints. This argument allows arbitrarily many prime powers and suppliers. It does not bound a.

## 1. What equality would force

Otherwise take a sequence with A/a tending to infinity and E/A tending to 2, using the lower bound in Entropy. Divide all log heights, payment weights and the cut function by A. Write h_i=H_i/A, w_ij=x_ij/A and F(t) for the old F(At)/A. Thus h_m=1, F(1)=1+o(1), F(t)≥t on (0,1]. For **every** nonempty subset of rows its incoming weight is at least its minimum height minus o(1), by the same integer cut bound. Total binary source weight and total losses at the odd vertices are o(1). The latter follows by summing the balances. All asymptotic errors below are in these normalised units unless stated otherwise.

Here are three consequences of the nonnegative errors in the entropy proof.

1. For every fixed b>0,
   ∫_b^1 (floor(F(t)/t)−1) dt tends to zero. On [b,1) the sum of distances of the jumps divided by their row heights to the integers tends to zero. Indeed the jump at i is u_i−J_i in normalised units, and the chord bound there applies.
2. On any upward edge of weight bounded below, the supplier height minus the payment tends to zero. At any vertex of height bounded below with two incoming weights bounded below, all downward input has total weight o(1). To see the first assertion, the entropy proof leaves a positive fraction of the full sum of w log₂(h_supplier/w) on upward edges from rows above B/A. Grouping by supplier spends at most 60 percent of the grouped cost on the jump and leaves the entire grouping difference unused. The second assertion follows the same way for downward inputs grouped at their recipients, including the peak where there is no downward input. Thus any downward payment of positive limiting weight fills its recipient up to o(1). If their total stays positive but individual weights vanish the entropy bound itself fails.
3. For targets of height at least b, all inputs of weight at most ε<b together weigh at most (2+o(1))/log₂(b/ε). This is immediate from the definition of E. In particular any family of individually vanishing payments into these rows has vanishing total if the maximum vanishes. We use this also after passing to subsequences.

### Shape of the cuts

After passage to a subsequence, for almost every t in (2^(−j−1),2^(−j)) we have

    F(t) → 2^(−j),     j=0,1,2,...

Here are details to handle possibly many near-coincident jumps. On [b,1] put f=F/t. The integral of (f−2)₊ tends to zero by item 1 since (x−2)₊≤floor(x)−1 for x≥1. Put W(t)=F(1)+∫_t^1 f(s)/s ds. Between jumps f' = −f/t, so f−W is uniformly within o(1) of an integer by item 1. The W converge along a subsequence uniformly to a continuous function w, since clipping f at 2 changes W uniformly by o(1) and the clipped integrals are uniformly Lipschitz. Also w(1)=1 and w(t)−w(u)≥ln(u/t) for t<u.

Extract again to have (f−2)₊→0 almost everywhere. Except at the countably many t where w is integral, f must converge to 1+{w}, the unique representative in [1,2] modulo integers. Convergence holds in L¹ by clipping. Hence w'=−(1+{w})/t almost everywhere, with w absolutely continuous. From w(1)=1, on its first interval between integers w=1/t, reaching 2 at t=1/2. On each succeeding interval w−j=2^(−j)/t by integrating the same equation. This proves the claim, taking a diagonal subsequence as b decreases. Call points of this convergence good, excluding dyadic endpoints and all actual row heights in the sequence.

## 2. No large upward edge across the interior of the top interval

We first rule out an edge with limiting source height s and limiting target height r satisfying

    1/2 < s < r ≤ 1,     limiting weight s.

Choose good cuts t between s and r approaching s from above. By diagonal choice use one per example with t→s, F(t)→1 and the edge still crossing. Starting at the source, trace parents backwards as long as a single parent pays the *whole* current power. Stop at the first split, or upon reaching the upper set of height ≥t. Heights increase strictly when following a whole payment backwards. The binary source cannot provide a whole power at these heights.

Reaching the upper set is impossible. Adding the traced rows to that set removes the weight s+o(1) from its input and creates no new input. The remaining 1−s+o(1) is below the minimum height. So a split at a prime p of exponent e≥2 occurs with height tending to s. Let the original payment be q^k to the target prime q. Then k≥2 eventually, since one copy would require at least two such copies in the target, exceeding peak height. Along the whole chain the successor equations compose to

    p^e + R = M q^k,     1≤R<M,     log₂ M=o(A).

Indeed start with X_source+1=M₀ q^k. Prepending X_parent+1=d X_child changes (R,M) to (dR+1,dM), with d≥2. The bound on M follows from M(q^k−1)<p^e and the endpoint heights.

After reducing by the common gcd the radical is at most p q M R. The gcd divides R. Thus the rational abc inequality gives, for any fixed η>0 sufficiently small,

    (1−η)s ≤ s/e + s/k + o(1).

Consequently e=k=2 eventually. Both incoming payments at p must then weigh s/2+o(1). They are upward by item 2 and their source heights tend to s/2. A good cut between s/2 and 1/2, in (1/4,1/2), receives at least s+o(1), contradicting its limit 1/2. This is the only use of abc.

## 3. Identifying the top receiver

We can choose a dense set of good cuts in (1/2,1) at which *every* crossing payment is at most 1/2+o(1). To justify this, a crossing of weight >1/2 with source and target converging to the same point above 1/2 must be almost a whole input by item 2. The union of intervals crossed by edges of weight >1/2 and length ≤ε has length tending uniformly to zero as ε decreases, in the following sense. Their target shortfall h_target−w is ≤ε+o(1) uniformly by item 2. Each target occurs at most once and all its other payments are at most ε+o(1). Item 3 bounds the sum of these shortfalls by O(1/log(1/ε)) for small fixed ε and sufficiently large examples. For lengths ≥ε, any crossing with weight ≥1/2+γ for fixed γ>0 is excluded eventually by compactness and section 2. Thus the measure of cuts with a crossing of weight ≥1/2+γ tends to zero. Extract almost everywhere convergence of the positive excess of the maximum over 1/2.

At each such cut the total crossing weight tends to 1. At two such cuts t<u the entire weight crossing u comes from below t up to o(1). Indeed any positive limiting edge from [t,u) would exceed 1/2 by item 2, and item 3 controls the rest. Hence the same holds for the weight crossing t that ends below u. In particular at a fixed such cut all positive limiting crossings have targets tending to height 1.

There is just one target up to o(1) total crossing weight. Pick a largest crossing, bounded below by item 3. Its target q tends to height 1 and has a second input bounded below by items 2 and 3 and the half bound. All significant inputs there are upward. None can start above the chosen cut, since it would fill the target if its source height tends to 1, or violate section 2 otherwise. Thus this column takes 1−o(1) from across the cut. In particular the same q takes 1−o(1) across each fixed cut of our dense set.

At least one input to q tends to 1/2. Indeed the total from below any good cut just below 1/2 is at most 1/2+o(1). The rest must include a substantial payment by item 3, with weight approaching 1/2 by item 2 and the half bound. More formally pass to a subsequence on which the sorted shares into q converge coordinatewise. Item 3 makes their limits sum to 1. All positive limits are ≤1/2 and those strictly below 1/2 total at most 1/2 by applying the lower cuts to finite sublists. Hence either one or two shares equal 1/2.

## 4. A half payment must return along a path from q

Choose good cuts l tending to 1/2 from below sufficiently slowly that F(l)→1/2 and the one or two half suppliers are above l. If there is just one, the other inputs to q crossing l total 1/2+o(1), by the finite sublist argument. Call rows of height ≥l high for this paragraph.

Any high row other than q whose second largest incoming weight stays bounded below must, along a convergent subsequence, have limiting height 1/2 and receive all but o(1) from below l. Indeed it has no significant downward input. Each positive limiting input is strictly smaller than its target's limiting height and its source height tends to that input weight. If the limiting height exceeds 1/2, every such input would cross some fixed cut of section 3 below the target and above the source, already exhausted by q. If the limiting height is 1/2, all these suppliers are below l and item 3 controls the tail.

Thus in the one-half-supplier case there is no such other row. In the two-half-supplier case there is at most one since each would use the entire lower cut. Precisely, choose an exceptional high row other than q maximising the second input if that maximum has a positive limit along the chosen subsequence. Otherwise take none. Pass to subsequences to make this choice. At all remaining high rows except q, the sum of all inputs other than the largest, over all these rows together, tends to zero by item 3.

From each half supplier trace largest parents backwards until q, the exceptional row or the first edge entering from below l. There is no cycle before stopping, as the total outside input to such a cycle would be o(1), contradicting the subset cut bound. If a trace exits below l its exit edge has weight at least l−o(1) and uses the entire lower cut. This cannot happen when that cut already supplies q or the exceptional row.

In the two-supplier case, if neither trace reaches q, both must reach the same exceptional row or use the same exit edge. They cannot do so. Their common starting vertex in forward order would have height 1/2+o(1), using the exit weight and negligible other inputs in the exit case. All its descendants on these traces have height at most 1/2+o(1), since height increases are paid by the omitted inputs, whose total is o(1). At divergence two outgoing payments of weight at least 1/2−o(1) would be required. This includes the case where one route ends earlier by paying q. Thus a trace reaches q in all cases.

## 5. The return path cannot dispose of its other half

Return temporarily to unnormalised binary logs. Let q^e be the full power at the common receiver and q^h the half payment just found. Thus e log q=A+o(A), h log q=A/2+o(A). The forward path from q to the supplier is simple and all its vertices have log height at least A/2−o(A). At each nonroot vertex v write X_v=I_v y_v where y_v is the actual payment from its parent. We proved log T=o(A) for T=∏ I_v.

List the nonroot vertices from bottom to top as 1,...,d. Write X_1+1=a₁ q^h, X_j+1=a_j y_{j−1} for 2≤j≤d, and q^e+1=C₀ y_d. Here all multipliers are even. Set A_j=∏_{i≤j}a_i, T_j=∏_{i≤j}I_i, R_j=Σ_{i≤j} T_{i−1}/A_i with empty products one. The one-payment case of [the return computation](MergeGap.md) reads

    L=C₀ A_d=T q^(e−h)+D,          1≤D≤2^o(A),
    T(q^e+1)=L(q^h−R_d).

Indeed the first ratio L/(T q^(e−h)) is the path abundance, at most 1+2^(−A/2+o(A)) since m≤a+1. The second identity follows by composing the row equations. Hence

    θ=D q^(2h−e)/T,     0<θ−R_d=(T+D R_d)/(T q^(e−h))≤2^(−A/2+o(A)).

Here R_d<T and θ has reduced denominator at most 2^o(A). Since R_j has denominator dividing A_j, for every j<d,

    2^(−o(A))/A_j ≤ θ−R_j ≤ 2T/A_{j+1} + 2^(−A/2+o(A)).

The last upper bound holds without the tail at j=d. Therefore log A_d≥A/2−o(A), forcing log C₀=o(A) as log L=A/2+o(A). If any a_{j+1} has log at least εA for fixed ε>0, the tail is less than half the lower bound and likewise log A_j≥A/2−o(A), impossible. Thus every multiplier has log o(A) uniformly.

The incoming weight to the path including q is at least 1/2−o(1) in normalised units, from the other inputs to q. Indeed any additional internal payments to q are contained in the multipliers. To exclude their accumulation, note that **all multipliers together** can contain only o(1) weight in payments to vertices of height above a fixed positive threshold. Each such payment is individually o(1), so item 3 applies, including to q. Total outgoing weight to the complement is at least incoming weight minus o(1) by the total loss bound. All but o(1) of it must go below any fixed positive threshold, again by item 3. Choose a good threshold in (1/8,1/4). The suffix above it thus pays at least 1/2−o(1) out, whereas its input tends to 1/4 and odd output is smaller than input. This contradiction proves the claim.

## Scope and checks

The proof requires the rational inequality (1−η)log z≤log rad(xyz)+Z for coprime positive x+y=z, at just one fixed η<1/6, for instance 1/12. The input is external and has not been rebuilt in this workspace for this result. See [Height](Height.md) for the source references. In section 2 the gap between 1 and 1/2+1/3 absorbs the fixed η and all vanishing errors.

[Lean](EntropyGap.lean) checks path composition, the cut comparison, the split estimate, the final path identity and the final balance comparison. [Output](EntropyGap.log) lists their axioms. The [exact replay](check_entropy_gap.py) uses the tree generator from check_merge.py to test the path identities and separation on partial factorizations. It also checks the integrated phase formula on the ideal staircase. [Counts](entropy_gap.log) include only two exact half payments. These are arithmetic controls, not further unitary perfect numbers. The compactness argument, parent tracing, arithmetic input and full theorem have not been formalised.
