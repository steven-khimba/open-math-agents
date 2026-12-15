# Combining experiments 1 and 9 with the abc input

The unconditional collision estimate in test 9 has a complementary consequence using the [constant form of abc employed in the quotient reduction](../research/erdos1052/erdos1052-h2-fixed-quotient-2026-12-13.md). This is a deduction on paper. Put S=2^a+1, R=rad(S), and let U be the product of primes occurring exactly once in S and not dividing a.

    S/U ≤ a (S/R)^2.

Indeed, primes of exponent e≥2 contribute at most q^(2(e−1)), while discarded simple primes multiply to a divisor of a. Applying abc to 2^a+1=S gives log₂(S/R)=o(a), since the radical of the triple is 2R. Consequently log₂ U=a−o(a). Each such prime occurs in a single cyclotomic layer. Thus even requiring a single occurrence and excluding every possible overlap preserves asymptotically all the binary logarithmic mass with this input. This alone imposes no lower bound tending to infinity on the number of receivers. A single prime seed passes this test. Nor is the receiver necessarily simple in n.

For a general X=p^e, with L the product of odd primes occurring once or twice in X+1, rad(X(X+1)) ≤ 2p (X+1)^(1/3) L^(2/3) by factoring prime by prime. The same input yields log L ≥ (1−3/(2e)−o(1))log X. Test 1 accounts for shared receivers.

Run `python3 ten/09_clean.py` to check the integer inequalities. The asymptotic assertion uses the cited mathematical input independently of this check.
