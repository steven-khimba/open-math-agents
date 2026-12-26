# The step after two large prime introductions

Assume the fixed-parameter rational abc inequality stated in [Height](Height.md), without claiming independent verification of its external proof. Use binary logs. Let n be unitary perfect, a=v₂(n), and X_i=q_i^e_i the m odd full powers in increasing order. Write H_i=log X_i, h_i=log q_i, L=log H_m, Q=∑ log e_i. As a grows,

    L ≤ 0.937049 m + o(a),
    Q ≤ 0.241876 m² + o(a²).

This improves [GrowthPrice](GrowthPrice.md) while allowing every pattern of sharing. It bounds growth in terms of m and a. Both can still tend to infinity.

## The two counts

Use the suffix quantities, labels A,F,B and small abc parameter η from GrowthPrice. In particular b=log I+C, f=2b−b′, p=f/b, W=b/(a+2)^3, and H≥b−f+log K−1. A prime is introduced at first occurrence in X_i(X_i+1), with 2 and divisors of 2^a+1 already seen. A step B introduces at least two primes with log above W. Write δ=log(4/3), γ=0.15, ρ=0.081.

Discount a B step if p≥1/8 or the next step introduces no prime above its own log threshold W′. Discount the last B if it has no successor. Assign weights w=1 to other B steps, w=0.118/0.162 to discounted B steps and zero otherwise. The following two estimates use **the same weights**.

1. For a contiguous interval of n₀ sufficiently high steps,

       ∑ −log(1−p/2) + 2ρ∑w ≥ ρ n₀ − O(1).                         (1)

2. At any scale y above the initial polynomial range, let R(y) count h_i>2^y. Then

       R(y) ≥ L−y−O_η(log(a+2))−m log(1+η)
                + (δ+γ) ∑_{i: W_i≥2^y} w_i.                        (2)

In (2) use only sufficiently high steps in the sum. The constants determining this cutoff can depend on η.

## Why a discount costs growth

At any high step with no introduction above W, the label is A. Its base either divides J or has log at most W. The primes of U above threshold divide I since they were already seen and are paid to later rows. They therefore divide D+K D′, by D A U=I+D+K D′. In particular

    log rad(X(X+1)) ≤ log K + (m+1)W + 1 + f + f′.

Applying abc to X+1 and using the lower bound on H yields (1−10^−5)b≤2f+f′ for sufficiently small fixed η and large a. We use the weaker consequence 0.99999≤3p+2p′. This applies at the step **after** a B when it has no large introduction.

The [integer certificate](check_follow.py) uses the same states, bin endpoints, lower prices and AA, AF, FA, FF rules as [GrowthPrice](GrowthPrice.md). It verifies the old transitions and two additional transitions with the B price reduced by 44000 millionths. The first is allowed for an A successor when the upper endpoints P,Q,R for p,p′,p″ satisfy P≥1/8 or 3Q+2R≥0.99999. The second allows any successor for P≥1/8. The unit penalty in the latter array outside this range only imposes redundant inequalities. Every actual discount is covered. Summing the potential inequalities proves (1), with bounded endpoint losses.

## Why the high count pays more

Use the [Height potential](Height.md) in bits. Prepay all bases with h≤2^y. Before a step its value V dominates H, and with k newly introduced primes above this global threshold,

    V′ ≤ V+(k+η)H,    z=V′/((1+η)V) ≤ 1+k.

This follows also directly by taking V equal to a sufficiently large initial O_η((a+2)2^y) plus η times past heights and the sum of logs of previously introduced large bases. The abc prefix bound gives H≤V. Define the nonnegative surplus

    s = k−log z−δ 1_{k≥2}.

Each B counted in (2) has k≥2, paying δ already. For discounted B this suffices since 0.118(δ+γ)≤0.162δ.

At an undiscounted B we have p<1/8 and H≥300, so

    H′ ≤ b′=(2−p)b ≤ (15/7)(H+1) ≤ cH,      c=43/20.

Also W′≥W so k′≥1. Thus z′≤1+k′ min(1,c/z). Use half of s at the B, and half of s′ if k′≥2 or all of s′ if k′=1. These allocations are disjoint in total, since a k=1 step cannot itself be a B at the scale counted. They give at least γ per undiscounted B as follows.

* If k≥3 then s≥1−δ>2γ. The minimum occurs at k=3.
* For k=2, k′≥2 we have zz′≤3+k′c. Hence 2^(s+s′)≥3·2^(k′−2)·3/(3+k′c)≥9/(3+2c)>2^(2γ).
* For k=2, k′=1 and z≤c, we already have 2^s≥3/c>2^(2γ). For c≤z≤3 we have 2^(s+2s′)≥12z/(z+c)²≥36/(3+c)²>2^(2γ).

Summing k−log z telescopes the potential and gives (2), allowing the final step in the sum since the potential after it still dominates H_m.

## Integration and checks

In the final section of GrowthPrice substitute ∑w for N and β=(δ+γ)/2. Indeed at scale x=log H_i the threshold has log W_i≥x−3 log(a+2). Thus (2) pays each weighted step over the required interval up to O_η(log(a+2)) lost length. The argument using the starting scale distribution is linear in these weights. With α=ρ/(1−ρ) and κ=αβ/(2(α+β)), it gives L≤m/(1+2κ)+o(a) and Q≤m²/(4(1+κ))+o(a²), as claimed.

The [certificate output](follow_states.log) covers 196,608 states and the rational constant comparisons. [Lean](Follow.lean) checks three local inequalities ([axioms](Follow.log)). The growth estimates, arithmetic input and integration are outside those Lean checks.
