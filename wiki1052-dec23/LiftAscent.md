# A restriction on exponent lifting and a count for arbitrary splitting

Use the prime-power rows of [Ascent](Ascent.md). A supplier p sends v_r(p^f+1) copies to r, where f=v_p(n). A split base receives from at least two distinct suppliers. All primes in the following count are odd.

**Main consequence for the branch where only 5 is split and a=v₂(n) is odd, a≥9.** For every odd p dividing n,

    gcd(f,p^f+1) has no odd prime divisor that is 2 modulo 3.

Thus for d dividing f with f/d odd, **every** prime r>5 congruent to 2 modulo 3 in p^d+1 has even valuation there. It cannot be made even by an extra factor of r in f/d. For example this rules out every odd multiple of 8 for f at p=5 by the single factor 17. The combined sieve below rules out all v₂(f) from 3 through 7 at p=5, and a periodic set covering at least 83.9549% of even f. This concerns that branch only.

## Short proof of the obstruction

Let p^f be 1 modulo 3. Suppose r ≡ 2 modulo 3 is an odd prime dividing both f and p^f+1. Write x=p^(f/r). Then x ≡ 1 modulo 3, and x ≡ −1 modulo r by Fermat. The quotient

    Q=(x^r+1)/(x+1)

is odd, is 1 modulo 3, and contains exactly one factor r by lifting the exponent. Thus Q/r is 2 modulo 3, so there is another prime s ≡ 2 modulo 3 to odd exponent in Q. It cannot divide x+1 since evaluating the alternating quotient at −1 gives r. Consequently x has order 2r modulo s, and s≥2r+1>5. It occurs to odd exponent in p^f+1.

In the stated branch s is unsplit, so its full power is 2 modulo 3 and supplies 3. This contradicts the unique payment to 3 from 2. Every odd row except 3 is 1 modulo 3 and the row at 3 is 3 itself, proving the gcd claim. For the subpower claim r divides p^f+1, so r does not divide f and its valuation is unchanged from p^d+1. The unique supplier gives an even valuation since an odd one would pay 3.

[Lean](LiftAscent.lean) verifies extraction of an odd-valuation prime from an integer 2 modulo 3 and the distinct-prime step for Q, including the lifting calculation. See [axioms](LiftAscent.log). The order and graph arguments are written proofs.

## Counting the cost with no assumption on splitting or a

For every odd row with p^f ≡ 1 modulo 3 put

    R_p = {odd primes r ≡ 2 modulo 3 dividing gcd(f,p^f+1)},
    k_p = |R_p|,    m_p = ∑_{r in R_p} v_r(f).

Write t_s for the number of suppliers of s including 2, and D for the number of odd rows paying 3. Then

    ∑_{p:k_p>0} (m_p−k_p+1) ≤ D + ∑_{split s>5, s ≡ 2 mod 3} t_s.      (1)

There is a stronger version with m_p−k_p+1 replaced by the maximum of this term and k_p/log₂(1+log₂ f). In particular all these costs are bounded by v₃(n)−v₃(2^a+1) plus the indicated split count weighted by supplier numbers.

For a fixed p and r in R_p put d=ord_r(p)/2. Then d divides f with odd quotient and 2d≤r−1. For 1≤i≤v_r(f) take j=d r^i. The quotient

    Q_j=(p^j+1)/(p^(j/r)+1)

has valuation one at r. We use its factor C_j=Φ_(2j)(p) to ensure **exact** order. The entire Q_j need not have this property. Here are the details.

* Write d=2^b u with u odd. For each v dividing u put l=2^b v r^i. The quotient Q_l is 1 modulo 3 since both powers in it are 1 modulo 3. By factoring the sums of powers, Q_l is the product of C_(2^b w r^i) over w dividing v. Induction over v gives C_j ≡ 1 modulo 3. All factors with w<u avoid r by the order 2d. Hence v_r(C_j)=1.
* Choose s ≡ 2 modulo 3 of odd valuation in C_j/r. Since s divides Q_j and differs from r, it does not divide p^(j/r)+1. Thus the order of p modulo s divides 2j and contains r^i, giving s>r. All prime factors of 2j are ≤r. Consequently the polynomial X^(2j)−1 is squarefree modulo s and its cyclotomic factors have disjoint roots. This proves ord_s(p)=2j. In particular its valuation in p^j+1 equals its valuation in C_j.
* The indices j are distinct since their largest prime factor is r and its valuation is i. The selected s are therefore distinct for this p. If s divides f, it belongs to R_p and is larger than r. Otherwise the odd valuation persists in p^f+1 by lifting. Call the latter an exit.

At most k_p−1 selections stay in R_p since the smallest member cannot be selected. This gives m_p−k_p+1 exits. Counting only first layers gives disjoint increasing paths on R_p, each ending in an exit. Along a path r₁,...,r_l we have d_(h+1)=d_h r_h and r_h≥2d_h+1. Thus d_(l+1)≥2^(2^l−1) by induction, including the last step to the exit. It divides f, proving the second bound.

An exit to an unsplit s forces its row to pay 3. Those rows are distinct globally by uniqueness of the supplier. Exits to a split s can occur at most once per supplier. This proves (1).

## Combining the new restriction with the earlier exponent sieve

Now put e=v₅(n) under the single split 5 assumptions. Use [FiveChains](FiveChains.md), including the exact exclusion through 100. Write s=v₂(e). The following witnesses r occur exactly once in 5^(2^s)+1 and are 2 modulo 3.

|s|3|5|7|9|11|13|
|---|---|---|---|---|---|---|
|r|17|641|257|19457|1503233|163841|

For s=4 the factor 2593 of 5^16+1 occurs once. If it stays simple, its successor supplies 1297, whose successor supplies 11 to odd exponent, impossible. Otherwise 2593 divides e/16. But 5^(16·2593)+1 contains 259548929 exactly once, again forbidden. For s=6 the earlier path from 769 forces 769 to divide e/64, and 5^(64·769)+1 has the forbidden factor 142824833. For s=8 the factor 1655809 of 5^256+1 must receive extra copies, since its successor pays 47 exactly once. Thus 1655809 divides e/256.

The [modular witnesses](lift_factors.txt) are triples s,q,r. For q an odd prime, r>5 prime and 2 modulo 3, the checker verifies v_r(5^(2^s q)+1)=1 by modular powering. Hence q cannot divide the odd part in this class. For example, the old d=14 path forced 234750601 to divide e/14. At the resulting index 14·234750601 the factor 105168269249 now rules out that entire case. The checker uses similar follow-up witnesses and retains the earlier allowance 1/(q r) where only the first forced multiplier r is available.

At fixed s the fraction divisible by at least one of the distinct listed prime indices q is 1−∏(1−1/q) by the Chinese remainder theorem. Subtract the sum of the allowances, weight by 2^(−s) among even e, and use only s≤13. The [exact check](check_lift_ascent.py) gives [839549 parts per million rounded down](lift_ascent.log). The checker verifies the certificates directly using recursive primality checks. Its separate synthetic tests exercise the order and path calculation, including an internal selection at 19^55. Run python3 check_lift_ascent.py with SymPy. The finite sieve gives no upper bound on the remaining exponents.
