# Seven independent ways of forcing divisors of the exponent at 3

Suppose n is unitary perfect, a=v₂(n), e=v₃(n) and e≡6 modulo 12. A split prime receives factors from at least two distinct rows X_p+1, where X_p=p^v_p(n). The row at 2 counts as a supplier. No parity restriction on a is needed.

**At least one of the following holds.**

1. One of 5, 19, 37, 73 is split.
2. There are at least seven distinct split primes outside {2,3,5,19,37,73}, one in each of seven explicit disjoint sets below 2^608.
3. The exponent e has at least 1212 distinct odd prime factors and a≥2^1199.

This is elementary. It replaces the single set of 1224 possible interruptions in [ShortThree](ShortThree.md) by four common exceptions and seven separate tests. The new lists extend beyond 2^128, so the two results are complementary.

More generally, exclude alternative 1 and suppose g of the seven sets have no split prime, 1≤g≤7. Then e has at least 1210g+2 distinct odd prime factors and a≥2^(1200g−1). Using Matveev's theorem as in [ThreeCascade](ThreeCascade.md), we also have

    min(a,e) > 2^(2^(600g−40))    or    U > 2^(1200g−1),

where U counts supplier and destination pairs reaching split primes other than 3 from the group of 3, defined below. In particular with only 3 split, g=7 and U=0, giving min(a,e)>2^(2^4160). None of these lower bounds excludes all solutions.

## Common steps

Write e=2u. The number u is odd and divisible by 3. Since 5 divides 3^e+1 and is unsplit, every other row must avoid 5. The prime 73 occurs once in 3^6+1. As it is unsplit, its full power in n is 73^k with k=1+v₇₃(u) by lifting. If k=1 or 3 the successor supplies 37 once, then 37 supplies 19 once, and 19 supplies 5. If k=2 the successor pays 5 directly. Hence 3·73³ divides u. No claim about 7 is needed in this step.

For any d|u and unsplit prime p with v_p(3^(2d)+1)=1, its full exponent is 1+v_p(u/d). If a simple p would force a second supplier of 5 or 73 then p|u. The intermediate steps in each application use only unsplit primes. This is the induction rule.

## Seven starting primes

Each row lists the test index d and the forced prime p, then any additional full powers on the path from a hypothetical simple p. The last power shown, or p itself for an empty path, supplies 5.

| d | p | Subsequent powers |
|---|---:|---|
|73|293|49|
|73²|21317|19|
|73³|1556069|none|
|3·73|1753|877, 439|
|3·73³|756249049|none|
|3·73³|65298837553|16300259|
|3·73³|141371889937|530743, 66343, 8293, 29|

For example 293+1=6·7², so when 7 is unsplit this forces 49, whose successor supplies 5. This use of 7 belongs only to the first set.

## Certificate format and proof

Each set starts with its row of the table and has its own ordered list initially [3,73,p]. A line of [the certificate](independent_three.txt) contains the starting prime identifying the list, a positive multiplier h, a comma-separated sequence of zero-based indices, and optional intermediate primes. Multiply the indexed entries of that list to obtain d. Set r=4dh+1. The entry 73 may occur up to three times, all others at most once. Thus d|u if all earlier steps for this list hold.

The [checker](check_independent_three.py) verifies r is new, proves primality from the complete factorisation of r−1 and checks 3^(2d) modulo r and r². For each distinct prime factor of r−1 a modular witness forces its entire prime power into the order modulo every prime divisor of r. The smaller primes used in this proof are checked recursively. SymPy supplies factorisations whose factors and product are checked. Python integer powers can replace the optional gmpy2 modular powering routine.

If r were simple, follow the listed intermediate primes, each supplied exactly once by the preceding successor. A final 73 contradicts its existing supply from 3. At 37 continue to 19. In every remaining case the last successor pays 5. Append r to this list by the induction rule.

The set for a list contains every starting, derived and intermediate prime used by that list except the four common primes. It does not include auxiliary prime divisors of r−1 used only to establish primality. The checker verifies pairwise disjointness of these seven sets and checks the common steps separately. Therefore every set missed by the split primes independently forces 1210 distinct odd primes in u besides 3 and 73. A split prime in one set cannot invalidate another list.

## Consequences of the count

For each successful list put the first 1200 forced primes in c and reserve the last ten. Here c denotes the squarefree product across all successful lists. Set k=1200g and b=e/c. The reserved products give b>2^(640g). Among the 2^k cyclotomic groups of 3^e+1 at most 2k groups are changed when extra copies are moved back to first occurrence, as in [ShortThree](ShortThree.md). After dropping those and index 1, each remaining group has a prime of its own. Hence a+1≥2^k−2k−1 by the binary valuation budget, yielding the elementary bound.

Follow payments from 3 through unsplit odd primes, stopping on reaching 2, 3 or any other split prime. U counts distinct supplier and target pairs ending at such other split primes, including direct payments from 3. If min(a,e)≤2^(2^(600g−40)), the separation parameter S=2^37 log₂(min(a,e)+2) is at most 2^(600g−2). Thus b≥2S. The squarefree inequality in ThreeCascade, with 3 designated as a stop even if unsplit, gives

    2^k ≤ 1 + 2k + U + 4S².

The seven integer comparisons force U>2^(k−1). This last count permits repeated destinations.

## Verification

Run `python3 check_independent_three.py` here with assertions enabled. [Output](independent_checks.log) records the disjoint set sizes and numerical comparisons. [Lean](IndependentThree.lean) checks the general disjoint-set injection and the seven numerical gaps ([axioms](IndependentThree.log)). The argument combining the certificates, cyclotomic groups and external separation theorem is a written proof.
