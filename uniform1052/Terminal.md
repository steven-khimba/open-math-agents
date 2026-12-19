# A lower bound for repeated output from every odd-multiple sublayer

Let a = v₂(n) for a unitary perfect n. For an odd repeated prime q with e = v_q(n), take **any** divisor t of e with e/t odd. Start a virtual row at q^t and follow every simple odd child recursively. Here simple means exponent one in n. Stop each branch at repeated primes and let D(q,t) be the product of those repeated outputs with multiplicities, including returns to q. A pure tree means D=1. Use natural logs.

**Claim.** Except for O(Q/(log Q)^4) bases q in [Q,2Q), uniformly in n, every such t simultaneously satisfies

    D(q,t) (1 + log t + log log q) ≥ q / (log q)^7.          (1)

This has a consequence for the [same-scale supplier argument](Suppliers.md). Outside a uniformly vanishing reciprocal tail of simple rows p, every prime q > exp(h/(log h)^10) dividing p+1, with 2^h ≤ p < 2^(h+1), obeys (1). In particular the first layer t=2^s, s=v₂(e), must already pay a repeated product of size at least q/((log q)^7(1+s+log log q)). For a pure first layer we must have

    s ≫ q/(log q)^7,       a+1 > 2^s log₂ q.

Thus pure absorption at even one such q requires an exceptionally large binary exponent relative to q. This does not exclude it when a can grow arbitrarily.

## Terminal descriptions

Since q^t+1 divides q^e+1 the selected simple children are actual children of the original power. Every simple prime has a unique supplier and simple children decrease strictly. Thus for **distinct** repeated bases these forests are disjoint, even if a different t is chosen for every base. Different t at the same base can overlap, so we select just one violating t per exceptional base.

Let c be the sum of the 2-adic costs of the virtual row and all its simple descendants, and let A be the product of 1+1/x over those rows, the first x being q^t. Cancelling simple children as in the [compressed identity](../research/erdos1052/erdos1052-compressed-suppliers.md) gives

    1 < A = 2^c D / q^t,       c ≤ a+1.

For the cost bound, the initial 2-adic valuation equals that of q^e+1 because the quotient is odd. The product over the simple descendants alone is less than 2 by unitary perfection. Hence A < 3, including virtual rows with t<e, and c ≤ log₂(3q^t). In particular log(2c) ≪ 1+log t+log log q.

If there are no simple descendants, q^t+1 = 2^c D. For even t, c=1 and D ≥ q²/2. For odd t, c=v₂(q+1) and D ≥ (q^t+1)/(q+1). Only t=1 can violate (1) at large Q. Such a q is described by q+1 = 2^c D with c=O(log Q), D ≤ 2Q/(log Q)^7, giving O(Q/(log Q)^6) possibilities.

Otherwise the smallest row L is a simple leaf. Since the number of rows is at most c,

    (A−1)L ≤ A L log A ≤ 3c.

Use the [real multiplicative form of Matveev's theorem, Theorem 2.1](https://web.math.pmf.unizg.hr/glasnik/56.1/56%281%29-03.pdf#page=3) on 2^c D q^(−t)−1, which is positive. The field is rational, the bases are 2,D,q with D omitted when 1, and B=max(c,t,2). This gives

    −log(A−1) ≪ log q · log(2D) · (1 + log t + log log q).

Consequently L+1=2^u d with d | D and

    u ≪ log q · log(2D) · (1 + log t + log log q).

At a violation, D ≤ 2Q for large Q, so

    u d ≪ Q / (log Q)^5.

Distinct exceptional bases have different leaves and hence different pairs (u,d). There are at most Z(1+log Z) pairs of positive integers with ud ≤ Z by summing ⌊Z/u⌋. This proves (1), with no union loss over t.

## Returning to the suppliers

Let Y=exp(h/(log h)^10). Sum the reciprocal weights of exceptional q>Y over doubling intervals to obtain O((log Y)^(−3)). In the p band at most 2^(h+1)/q positive multiples of q can be p+1. Thus the loss of reciprocal weight from discarding every p hitting an exceptional repeated q>Y is O((log h)^30/h³), summable in h. Apply this deletion **before** the pruning in the supplier proof, so that all retained witnesses enjoy the conclusion too. The pruning gives at least two medium primes for large h and ensures every odd recipient is repeated.

For D=1 the strict inequality q^t < 2^c yields the stated cost bound. More generally, if D<q then t log q < (a+1)log 2 + log q. Thus for the same nonexceptional q and all its admissible t,

    D(q,t) ≫ q / ((log q)^7 (1+log(a+2)+log log q)).

The bound controls the product, not how much returns to q or how many distinct other repeated primes receive it. A large self-return alone is compatible with (1). No absolute bound on a follows.

## When the output has to reach another repeated prime

At t=1 all odd targets decrease strictly, so no return to q is possible. At t=2 a return forces q+1 to be a power of two. To see this, take a path from x₀=q² through simple rows x₁,…,xⱼ ending with q dividing xⱼ+1. A direct return is impossible. Write xᵢ₋₁+1=mᵢxᵢ and xⱼ+1=Mq. All multipliers are even. With Pᵢ=m₁⋯mᵢ, P₀=1 and P=Pⱼ, substitution gives

    q² + T = P M q,       T = ∑_{i=0}^j Pᵢ ≤ 2P−1.

Thus T=bq for an integer b≥1. Since PM=q+b and M≥2, we have bq ≤ 2P−1 ≤ q+b−1. This forces b=1, M=2 and T=2P−1. Equality in the geometric sum forces every multiplier mᵢ=2, so q+1=2P is a power of two.

There are O(1) such q per doubling interval. Discard these bases too at negligible reciprocal cost. For each of the remaining medium or larger q, if 4 does not divide e, its first layer therefore pays at least q/((log q)^7(2+log log q)) to repeated primes **other than q**. This says nothing about whether those other bases are larger or smaller.

## Checks

[Terminal.lean](Terminal.lean) isolates conversion of a multiplicative gap to a leaf height and counting distinct terminal pairs in a rectangle. The hyperbola sum, Matveev input and forest argument are on paper. [terminal_check.py](terminal_check.py) checks the finite identities on the five known examples. Only two repeated odd origins occur there, both with t=e, so those examples alone give no test of strict sublayers.

[Virtual tests](virtual_test.py) check 101 strict sublayers on 91 synthetic origins, including four cases with multiple leaves and 44 empty forests ([results](virtual_test.log)). They use artificial repeated boundaries and do not assume or establish unitary perfection.
