# A large row requires many distinct low-multiplicity edges on cycles

Let a = v₂(n), Y = 2ᵃ+1, m the number of odd prime divisors of a unitary perfect n. All logs below are natural unless indicated. Give each odd vertex p height Hₚ = log Xₚ where Xₚ = p^vₚ(n). Give the arrow p → q weight v_q(Xₚ+1) log q. There is only one arrow for a given ordered pair, regardless of multiplicity. Payments from 2 are external.

Fix any threshold t ≥ 0 and keep odd arrows of weight **greater** than t. Let D be the sum of the discarded odd weights, so D ≤ m²t. Let C be any strongly connected component of the retained graph. Put

    r = number of retained arrows within C − |C| + 1,
    d = min(r, |C|−1),       H = max_{p in C} Hₚ.

The first estimate is elementary. The second uses the same [rational abc input](Height.md), with error parameter η and additive log constant Z.

    H ≤ 2^d (log Y + D + log(2m)).                                      (1)

For integer K ≥ 2 let s count **distinct target primes** on retained internal arrows of multiplicity < K. Let B = log Y + D + log m + Z + log 2 + 1, α = η + 2/K and b = min(d,s)+1. Then

    H ≤ 4B exp(αd) [3(1+d/b)]^b.                                      (2)

The graph can have arbitrarily many paths and repeated visits to a target. Keeping one arrow for each distinct payment is essential in (1). In (2) a prime need only be counted once across the entire component, even if it is paid by many small-multiplicity arrows.

In particular suppose H ≥ exp(θa) for some fixed θ > 0 along a sequence with unbounded a. Take t = exp(θa/2). In the component containing the peak, (1) forces d ≥ (θ/(2 log 2)−o(1))a. Choose η and K fixed with α < θ/4. Since d ≤ m ≤ a+1, (2) requires **s ≫_θ a**. Indeed b log(3(1+d/b)) = o(a) if b = o(a). Thus linearly many different primes q satisfy

    q > exp(exp(θa/2)/K)

and each receives a payment of fewer than K copies on a cycle all of whose arrows have weight > exp(θa/2). This strengthens [the height estimate](Height.md), which by itself gives large prime bases without ensuring those cycles or multiplicity constraints. This does not exclude that configuration.

## Inventory and deletion

For any set S of odd vertices, I and O are the integer products of the incoming and outgoing factors across the cut, with incoming supplies from 2 included. Put c = ∑_{p in S} v₂(Xₚ+1). For S nonempty,

    2^c O / I = ∏_{p in S} (1+1/Xₚ) ∈ (1,2),    O < I.

In logarithms every vertex has positive loss between incoming and outgoing odd weight. Temporarily remove each discarded arrow and replace it by an external source paying its target, and an external sink taking its payment from its origin. This preserves incoming and outgoing totals. External supply is now log Y + D. Sending the available weight along the components in topological order cannot increase its total. Thus the incoming log weight of any retained component is at most log Y + D. When we speak of incoming weight in this modified graph we include all replacement supplies. In particular it always dominates the original log I for the corresponding subset.

Starting with C, track a vertex of maximum height. In a nonsingleton component S delete a vertex v of minimum height. If it is the tracked vertex, stop. Otherwise continue with the component containing the tracked vertex in the induced retained graph after deletion. Denote by Bᵢ an upper bound on the modified incoming weight at step i. Processing all components before the tracked child topologically shows we may use

    Bᵢ₊₁ = Bᵢ + H_v.

Indeed the outgoing weight of v is strictly less than H_v and its former incoming arrows can simply be sent to a sink. The external supply to the child never needs to exceed the sum of the old supply and the new supply from v.

There are at most d deletions. The ordinary undirected cycle-space dimension of a strongly connected directed graph, keeping opposite arrows as parallel undirected edges, is r. A directed cycle through v is independent of every cycle supported on the child. Thus the dimension drops by at least one, and the vertex count drops too.

If y is the minimum height in S then

    1/(2I) ≤ (2^c O−I)/(2^c O) ≤ |S| exp(−y).

Consequently y ≤ log I + log(2m).

At a singleton all incoming weight equals its height. At any earlier stop y=H. The update therefore at most doubles Bᵢ + log(2m), establishing (1) with that constant.

## Charging each light target once

The [cut estimate](Cuts.md) applied to the original graph gives

    y ≤ log m + Z + log rad(2IO) + η log(2^c O).

Here log(2^c O) < log I + log 2. Boundary arrows with multiplicity at least K contribute at most 2 log I / K to the log radical, since log O < log I. Across the entire deletion process all crossing payments other than retained internal arrows of the original C come from the original boundary of C or from discarded arrows. Their total distinct log radical is bounded by 2(log Y + D) + D. This uses the original cut for C, and counts all discarded arrows inside C once.

Set R initially to log m + Z + (1+η)log 2 + 2(log Y+D)+D. At each step add log q for any previously uncounted target q of a retained internal arrow of C that now crosses the current cut with multiplicity < K. For a given step the total increase is at most log I + log O ≤ 2Bᵢ, and at most s steps can have a positive increase. We have

    y ≤ α Bᵢ + R,       Bᵢ₊₁ ≤ (1+α) Bᵢ + R.

For the last step use the singleton observation instead of introducing new charges. If the peak itself would be deleted in a nonsingleton component, all heights are equal there. Distinct full powers of distinct primes cannot coincide, so that case never occurs.

Track Bᵢ + R. At a positive increase this grows by a factor at most 3. During l consecutive deletions with R unchanged the factor is at most (1+α)^l (1+l), by summing the geometric recurrence. With j increases there are at most j+1 such stretches, splitting immediately before each increase. Their lengths sum to at most d. The arithmetic-geometric mean bounds the product of their linear factors by (1+d/(j+1))^(j+1), increasing in j. At the start B₀+R ≤ 4B. This proves (2) with prefactor 4B.

## Limits

The fixed-η consequence uses no effective value of Z. The local argument is a written proof. See [Lean](Feedback.lean) for the recurrence checks. It is still possible that the maximal height is subexponential in a, or that many low-multiplicity cyclic arrows occur at every large scale. Neither the global bound on a nor an exclusion of all large components follows here.

## Replay and precise scope

[Feedback.lean](Feedback.lean) checks a one-step bound, the geometric recurrence between charges and the cost of a new charge. [Receipts](Feedback.log) report only the standard axioms. The number-theoretic and graph arguments are written proofs. Run `python3 check_feedback.py` from this directory for the [finite tests](feedback_controls.log). The 1,200 synthetic directed integer flows use random paths and superposed circulations with positive loss. They test the modified source budgets, successive rank drops, new-charge accounting and the peak bound by the final budget. The 2,047 binary patterns test every charge schedule through ten steps. The synthetic graphs need not satisfy the arithmetic cut identity, so these checks do not claim (1) or (2) for artificial data.
