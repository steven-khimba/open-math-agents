# Forced prime powers and an exponent sieve when only 5 is split

Suppose n is unitary perfect, a=v₂(n) is odd and at least 9, and 5 is the only odd prime supplied by more than one row. Write e=v₅(n). Then **e is even and exceeds 100**. The exclusions below also rule out a periodic set of relative density at least **0.762826 among even e**. This density measures integers excluded in this branch only.

In addition to 3, 7, 13, 19, 31 the full powers must include

    37, 61, 73, 79.

If e ≡ 2 mod 4 they must also include

    121, 127, 157, 199, 241, 313, 397, 499, 997, 1279.

These are computer-assisted paper results. They use [SharedOdd](SharedOdd.md) and [Ascent](Ascent.md), including the finite check that the largest prime divisor of a is at least 103. Thus a≥103. The odd abundance B is 2/(1+2^(-a)). Each odd full power except 3 is 1 modulo 3 since 2 supplies the only 3. The exponent e is even. A seed prime r≥207 congruent to 19 modulo 120 has odd exponent and supplies 5. Its full power is also 19 modulo 120 because 19² ≡ 1 modulo 120.

## Removing the small closures

Every payment to an odd prime other than 5 supplies its full power. For e=2 the closure starting from 25 runs through 13 and 7, with product of abundance factors 32/25. For e=4 it runs from 625 through 313, 157 and 79, paying one copy back to 5, with product 128/125. These statements follow by factoring the successors. Delete that closure. The surviving product is strictly below L=25/16 or 125/64 respectively and exceeds G=L(1−2^(-100)).

The surviving powers through 31 are exactly 3,19,31 or 3,7,13,19,31 respectively by the residue modulo 3 and the forced powers. After the 19 payment the remaining allowance h of copies of 5 is 1 or 2 respectively. In increasing order the next power y satisfies

    y+1 = 2^t 5^i ∏ S,    t≥1, 0≤i≤h,

where S is any subset of the unused visible powers R, excluding 3. Remove S and add y as available, except that in the e=2 case the remaining payment must come from the seed power above, already supplied by 2. In both cases the last payment cannot be below 207. With e=4 the search permits a double payment, and leaves even a possible seed available as a child, which only relaxes the test.

For prefix abundance A<G use cutoff

    H = floor((2(|R|+h)+8)/(1−A/G))+1.

If all remaining powers exceed H, link each to one whole child when possible, preferring unseen children. This gives chains since no whole child is used twice. Above a minimum x, the excess over one at least doubles at each step. Each chain costs at most 2/(x−1) in reciprocal sum. At most |R|+h minima use a visible child or a copy of 5. The remaining Mersenne minima cost at most 8/H together by geometric summation. The total is less than 1−A/G, impossible by expanding the loss in the reciprocal product. The search discards A≥L and finds every other visited prefix below G. The two counts are 62 and 269 with maximal cutoffs 26134 and 23188.

## Maximising each chain separately

Now e≥6. Remove just the row at 5. Assign every remaining row with any whole child other than 5 to its **smallest** such child. This gives disjoint chains with minima 2^t 5^h−1. For a chain beginning at x its product is at most 1+2/(x−1), by backwards induction using

    (1+1/x)(1+2/(y−1)) ≤ 1+2/(x−1)    for y≥2x−1.

Use H=10^6. For each eligible x≤H maximise the continuation over y≤H with 2x dividing y+1 and all odd full factors of (y+1)/x other than powers of 5 larger than x. Allow 1+2/H for a continuation beyond H. At 3 no continuation is allowed since 2 already pays it. If e ≡ 2 mod 4 the same holds at 13 since 5² ≡ −1 modulo 13. The recursion ignores conflicts between separate chains. It can stop scanning increasing y once the chain majorant cannot improve the maximum.

Multiply the bounds for every possible minimum through H and allow 1+5^(-6) for the removed row. For fixed d=5^h, let k be the first 2^t d>H+1 with t positive. The reciprocal cost for unseen chains of this type is at most 8/k by summing 4/(2^t d). Once k=2d the remaining sum over this and all larger h is at most 5/d. For total cost C this adds a factor at most 1/(1−C). In turn omit each claimed forced value from all chains. Every resulting upper bound is below 2−10^(-9), contradicting B. The closest bound is below 1.999897 when omitting 1279 with 13 unavailable.

[Exact search](check_five_chains.py) and [results](five_chains.log) use the trial division and prime-power routine from WholeGap. [Lean](FiveChains.lean) checks the chain inequality and two local counts only ([output](FiveChains.log)).

## Propagation to odd multiples

For each even d from 6 to 100 the [table](five_paths.txt) gives d followed by a path of prime bases. Start with x=5^d. At each prime p take the exact p-part of x+1 as the new x. As p≠5 this is forced. The path ends either with x ≡ 2 modulo 3, an excess at 13, or a second supplier to an already occupied prime. For example d=6 forces 601, whose successor pays 7 already paid by 13. For d=18 the initial payment to 37 conflicts with 73.

Take e=dk with k odd. The forced lists remain the same for this test since e and d have the same dyadic valuation. If the first prime r does not divide k its valuation in 5^e+1 is unchanged by factoring the odd power sum (the quotient is k modulo r). Thus the entire contradiction persists. Initial conflicts at 37 or excess at 13 persist even when r divides k. For d=8 both 17 and 11489 have initial valuation one and are 2 modulo 3, so both must divide k. Similarly d=10 requires 41 and 9161.

For the density calculation condition on v₂(e)=s, of relative weight 2^(-s) among even integers. Each matching d excludes multiples of u=d/2^s among odd parts, except possibly multiples of u times the required multiplier divisor. Compute the union of the former by inclusion-exclusion using least common multiples, subtract a union bound for the exceptions, and sum over 1≤s≤6. Redundant multiples can be skipped. All these conditions are periodic. The calculation does not assume that exponents of actual solutions have any statistical distribution.

[Certificate checker](check_five_paths.py) verifies the exact valuations, forced conflicts, recursive primality certificates as in Ascent and rational density bound ([output](five_paths.log)). Run both Python files from this directory with assertions enabled and SymPy installed. Exponents outside the sieve and the other split configurations remain open.
