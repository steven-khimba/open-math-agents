# The interval from 601 through 700

Run python3 interval700.py, saving the output in interval700.log, then python3 residual700.py and python3 coverage700.py. The replay recorded 104 locally viable patterns, 34 after rank bounds. The independent enumeration agrees on all 662 local survivors and the batch rank calculation on all 251 surviving patterns through 700 with a prime above 11. The earlier intervals, separate tests and prime restriction are required as described in [factor-descent.md](factor-descent.md). The present check is computational and separate from the Lean proof of finiteness.

For 641 the sum case uses [the paired sieve](coefficient-bound.md) at modulus 1282, saturation at 2 via 3 and 5 and at 641 via 7691 and 15383. Intersections at 10457, 12637 and 12689 give 78280, 2304 and zero pairs. The first run omits forced divisibility at primes at least 11 in the auxiliary equations, which only enlarges the sets under consideration. It leaves three rows.

* At (629,−1,1) restore all forced divisibilities in the usual split. The auxiliary (4,−629,1) is excluded at 53, with forced divisors 17 and 37 in the middle root.
* At (1,−3,227) include 907 for saturation and reduction. The three rank-one quotients have empty joint image after the test at 907.
* At (689,−1,1), the nine allocations of 13 and 53 among m,h,W and the two parities of the first auxiliary root leave only (4,−689,1) with first root even after local and rank checks. In [the descent notation](descent.md), m,h are fourth powers, W=689z⁴ and k=v₂(n) is 1 modulo 4 with k≥5.

For the last row put m=u² and n=2v². Here u,v are squares, u is odd and 4 divides v. The two coprime odd factors of W are

    F₊=(u+v)²+v²,    F₋=(u−v)²+v².

Both are 1 modulo 8. Neither can be a fourth power w⁴, since then w⁴−v² would be a nonzero square, contradicting Fermat's right triangle theorem as v is square. Each must therefore contain one of the two exceptional primes 13 and 53, to exponent 1 modulo 4, with all other exponents multiples of four. Each would be 5 modulo 8, a contradiction.

This last argument excludes the same auxiliary configuration for any two distinct primes 5 modulo 8 of odd valuation. With these rows closed, **D ≥ 701**, so c³/rad(abc)⁴ > 2804. No upper bound on D is asserted.
