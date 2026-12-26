# A height bound that keeps track of the largest odd prime powers

For a unitary perfect n let a = v₂(n), m be the number of distinct odd prime factors and f(q) = v_q(n). Put

    H(q) = ln(q^f(q)),    λ(q) = ln q,    H* = max H(q).

Using the same external abc input as [the earlier estimate](../uniform1052/RadicalLadder.md), I obtain

    ∑ log₂ f(q) ≤ (1/4 + o(1)) a².

This improves the previous 2/7 coefficient. More importantly the estimate depends on how high the largest row actually gets. Along sequences with a → ∞, set L = log₂ H*. Then

    ∑ log₂ f(q) ≤ L(m−L) + o(a²).                              (1)

Thus if L/a → θ and m/a → μ, the upper coefficient is θ(μ−θ). In particular growth of the exponent product at any positive quadratic rate requires both positive height growth and a positive gap from maximal growth. This bounds the physical determinant because each rooted tree chooses one of f(q) incoming copies at each q. It does not bound a.

## Input and scope

The only external mathematical input needed here is that for each fixed 0 < η < 1/2 there is Z ≥ 1 such that, for coprime positive x+y=z,

    (1−η) ln z ≤ ln rad(xyz) + Z.

This follows from the numerical version of [OpenAI's abc result](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean). The rational specialisation of the [Alpöge–Anonymous–Claude abc statements](https://math.uwaterloo.ca/~mrubinst/alpoge_41_statements/) is another possible source. The argument needs no uniformity in η and no moving-field input. I have not independently rebuilt either external proof. This is a written deduction with limited Lean checks.

## Two bounds at each scale

Write the m full odd powers in increasing order as X₁,…,Xₘ, with Hᵢ = ln Xᵢ. The unitary identity gives m ≤ a+1, by taking valuations at 2. At cut i < m define

    Aᵢ = (2^a+1) ∏_{j≤i}(Xⱼ+1),    Bᵢ = 2^(a+1) ∏_{j≤i} Xⱼ.

Then Aᵢ/Bᵢ = ∏_{j>i} Xⱼ/(Xⱼ+1), so 0 < (Bᵢ−Aᵢ)/Bᵢ ≤ m exp(−Hᵢ₊₁). The integer gap gives

    Hᵢ₊₁ ≤ ln m + (a+1) ln 2 + ∑_{j≤i} Hⱼ.                    (2)

Applying abc after dividing Aᵢ, Bᵢ−Aᵢ and Bᵢ by gcd(Aᵢ,Bᵢ) gives

    Hᵢ₊₁ ≤ ln m + Z + η ln Bᵢ + ln rad(Aᵢ Bᵢ).              (3)

Indeed the radical of the reduced triple is at most rad(Aᵢ Bᵢ) times the reduced difference.

Set U = Z + ln m + 3(a+2) and T = max(0, log₂(H*/U)). For 0 ≤ t < T put B = U·2^t. Count

* l rows with H(q) ≤ B,
* r bases with λ(q) > B.

These sets are disjoint. Equation (2), iterated from the first row, gives Hᵢ₊₁ ≤ U·2^i. The first row above B therefore gives **l > t**.

For the other direction, prepay all small bases by allowing mB in an upper bound. Let Pᵢ consist of odd q with λ(q) > B already dividing Aᵢ Bᵢ. All belong to n by the product identity. P₀ is empty since ln(2^a+1) < U. Define

    Vᵢ = U + mB + η ∑_{j≤i} Hⱼ + ∑_{q∈Pᵢ} λ(q).

By (3), Hᵢ₊₁ ≤ Vᵢ. Each new large prime at step i+1 divides Xᵢ₊₁ or Xᵢ₊₁+1. In the latter case it is odd and hence at most (Xᵢ₊₁+1)/2 < Xᵢ₊₁. So each new λ is at most Hᵢ₊₁. With k new primes,

    Vᵢ₊₁ ≤ (1+η+k)Vᵢ ≤ (1+η)·2^k Vᵢ.

This is where using the same support for all cuts saves a factor. Each of the r large primes enters at most once. Consequently

    H* ≤ (m+1)B (1+η)^m 2^r,
    r ≥ T−t−E,        E = log₂(m+1) + m log₂(1+η).

## Integration

At every scale t the number of rows with λ(q) ≤ U·2^t < H(q) is exactly m−l−r, hence at most m−T+E. A row contributes log₂ f(q) to the integral over all real scales. Below zero its contribution is at most log₂ U since λ(q) ≥ ln 3 > 1. Above T the contribution vanishes. Thus

    ∑ log₂ f(q) ≤ m log₂ U + T(m−T+E)
                 ≤ m log₂ U + (m+E)²/4.

For any selected s rows the first bound improves to s log₂ U + T min(s,m−T+E). Also T ≤ m by (2). For fixed η, log₂ U = O_η(log(2a)), so replacing T by L costs O_η(a log(2a)). First let a tend to infinity and then η tend to zero to obtain (1). The same proof gives a bound of (1/4+ε)m² + O_ε(m log(2a)) for every fixed ε > 0.

[Lean checks](Height.lean) cover the multiplicative jump, a relaxed overlap inequality and the quadratic maximum. They do not check the number-theoretic argument. The overlap lemma allows error on both counts, while the proof here needs it only on r.

## Quantitative use of the Claude collaboration's constant

The [December description of AbcInequalityRationals, §4](https://math.uwaterloo.ca/~mrubinst/alpoge_41_statements/) gives, with integer parameter j ≥ 0,

    z ≤ 2^(2^(2^(12j+90))) · rad(xyz)^(1+1/(j+1)).

Take η = 1/(j+2), Z = 2^(2^(12j+90)). Multiplying the logged statement by 1−η gives exactly the input above with slack. For large a choose j = floor(log₂(a)/24)−8. Then 12j+90 ≤ (log₂ a)/2−6, so log₂ Z ≤ √a/64. This yields the explicit-order remainder O(a²/log a) in (1), including in the quarter bound. In particular with any B ≥ U,

    # {q odd dividing n : ln q > B} ≥ log₂(H*/B) − O(a/log a).

If H* ≥ 2^(θa) for fixed θ>0, at least (θ/2−o(1))a different odd prime bases must exceed exp(2^(θa/2)). This uses the stated external inequality and is a necessary condition only.

## Localisation to strongly connected components

The same argument gives a stronger bound when the graph splits. Use one vertex for each odd prime and an arrow p → q with multiplicity v_q(X_p+1). For each strongly connected component C put m_C = |C| and L_C = log₂ max_{q∈C} H(q). Then

    ∑ log₂ f(q) ≤ ∑_C L_C(m_C−L_C) + O(a²/log a)
                 ≤ (1/4) ∑_C m_C² + O(a²/log a).              (4)

The remainder shown uses the explicit rational abc constant above. With only fixed-parameter abc the error is o(a²). Here are the details ensuring uniformity when the number of components grows.

Order components topologically with the binary vertex first. Start with the factor inventory Y = 2^a+1. When processing a component remove the odd prime powers it takes from this inventory and add its outgoing odd factors. If I denotes these incoming factors, O the outgoing ones and c the total valuation at 2 in C, cancellation gives

    (2^c O)/I = ∏_{q∈C} (1+1/X_q) < 2.

Thus O < I since c ≥ 1 and the odd product is strictly below two. There are enough factors in the inventory to remove I by the individual prime balances. In particular I ≤ Y and 2^c O < 2Y. No unbounded outside factor enters the proof.

Run the sorted argument inside C with Aᵢ = I ∏_{j≤i}(Xⱼ+1) and Bᵢ = 2^c O ∏_{j≤i} Xⱼ. For simplicity use the common starting allowance U' = Z + ln m + 6(a+2). It covers both initial radicals and η ln(2^c O). New odd primes outside C that occur in a later numerator already divide O, since they are outgoing. They were covered initially. All remaining new prime bases belong to C. Thus both scale counts hold within C, with m_C in the jump count and E_C = log₂(m_C+1)+m_C log₂(1+η). In passing from T_C to L_C, both are O(m_C + log₂ U'). For small components use the original bound m_C log₂ U' + T_C(m_C−T_C+E_C), and note that replacing T_C by L_C costs O(m_C log₂ U' + (log₂ U')²) per component if done crudely.

To avoid the squared error for tiny components in the first inequality of (4), use j = floor(log₂(a)/36)−8 instead. Now log₂ U' = O(a^(1/3)+log a). Even summing the squared error over a+1 components costs O(a^(5/3)), absorbed by the displayed remainder. This proves (4). In particular, if log₂ of the determinant is at least δa² for a fixed δ>0, some component must contain at least (4δ−o(1))a odd primes. This is stronger than merely forcing unbounded component size in that regime.

[Finite controls](check_height.py) check all sorted global ratios on the five known examples and 47,100 synthetic scale comparisons. See [output](check_height.log) and [Lean axiom receipts](Height.log).

[Component controls](check_components.py) use exact integer factor payments and rational ratios for every sorted component cut on those same five examples. All 16 components [passed](components.log). This verifies the bookkeeping on those inputs only.
