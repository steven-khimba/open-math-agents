# A larger share of simple seed primes

Let n be unitary perfect, a=v₂(n), w=v₂(a)≥2. Write S for the s prime divisors of Y=2^a+1, called seeds, and T for all other odd primes of n. For each odd prime divisor put X_q=q^v_q(n), h_q=oddpart(X_q+1). A seed p is good if every prime divisor of h_p is a Mersenne prime greater than 3 occurring just once in n. Write g for their number. Put

    B=min(2^(w+1)−1,25),      C=∏_{3≤q<127 prime}(q+1) < 2^156.

Then

    n / 8^a > B^(s−g)/(C 2^s).                                  (1)

**Every good seed occurs exactly once in n**, by [UnitExponent](UnitExponent.md). Each has p=2∏(2^j−1)−1 with a positive even number of factors, and all their indices are distinct across all good seeds. Thus at least 2g distinct simple Mersenne primes occur as well. This result uses neither abc nor a table of Mersenne primes.

For example, when n/8^a stays bounded and s tends to infinity, the liminf of g/s on each indicated subsequence is at least

| condition | B | lower bound, rounded down |
|---|---:|---:|
| 4 divides a | 7 or more | 64.37% |
| 8 divides a | 15 or more | 74.40% |
| 16 divides a | 25 | 78.46% |

More generally log₂(n/8^a)≤ηs gives g≥(1−(1+η)/log₂ B)s−log_B C. The estimates concern a possible infinite family. They do not give an upper bound on a.

## Multiplicative weights

Use the completely multiplicative weight f defined on primes q as follows (set f(2)=1). Values may depend on n.

* For odd q<25 set f(q)=q.
* For q≥25 in T occurring once, use f(q)=1 when h_q=1 and f(q)=9 when h_q=3.
* For every other q≥25 set f(q)=25.

In particular f(d)≤d and f(d)=d for odd d<25. Write V=∏_{S}X_p/Y and H=∏_{T}h_q. By the odd prime valuations in the unitary perfect identity,

    ∏_{S} f(h_p) = f(V) ∏_{T} f(q)^v_q(n)/f(h_q) ≤ C V H.        (2)

To see the inequality, let e=v_q(n). At q<127 use f(q)^e≤q^e≤(q+1)h_q, since the binary part of q^e+1 is at most q+1. For q≥127 and e≥2, h_q≥25^e. Indeed for even e use q^e/2 and for odd e≥3 use q^e/(q+1), checking at q=127,e=3 and increasing the ratio. For q≥127 and e=1, the three possibilities h_q=1, h_q=3 and h_q≥5 give f(q)≤h_q f(h_q) directly. In the last case use f(h_q)=h_q for h_q<25. This is the extra cost missing if the destination's odd successor is ignored.

## Minimum weight of a bad seed

The order of 2 modulo each seed p has dyadic part 2^(w+1). In particular p≡1 mod 8, so 2 is a quadratic residue by the supplementary law and the order divides (p−1)/2. Hence p≡1 mod 2^(w+2), and

    h_p=(X_p+1)/2 ≡ 1 mod 2^(w+1).

Put N=min(2^(w+1),32). Weight-one prime factors are simple Mersenne primes at least 31, hence −1 mod N and 1 mod 3.

Suppose f(h_p)<B. No prime of weight 25 occurs. If no large prime of weight 9 occurs either, h_p is a product of weight-one primes and an odd integer x=f(h_p) consisting of small primes. Thus x≡±1 mod N. Since x<B≤N−1, x=1. The seed is good.

If a large prime of weight 9 occurs, it occurs alone apart from weight-one primes, since 3·9>25. Such a q satisfies q+1=3·2^t, hence q≡−1 mod 3. Consequently h_p≡−1 mod 3, forcing X_p=2h_p−1≡0 mod 3. This contradicts p≡1 mod 8. Therefore every bad seed has weight at least B.

Combining this with (2) gives B^(s−g)≤CVH. The [size identity](ScaleDensity.md) yields n/8^a>VH/2^s as all seed successors have binary valuation one. This proves (1). Disjointness for the final index count follows from the unitary perfect identity, since one odd prime copy cannot be supplied twice.

## Verification

[Lean](SeedWeights.lean) checks the small-residue exclusion, the contradiction modulo 3 and two power bounds ([axioms](SeedWeights.log)). The [integer controls](check_unit_exponent.py) check 9,352 local weight bounds and evaluate C ([output](unit_exponent.log)). The general argument is a written proof.
