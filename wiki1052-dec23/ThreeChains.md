# Two forced primes and a restriction on the exponent of 3

Suppose n is unitary perfect and a=v₂(n) is odd and at least 9. Write X_p=p^v_p(n). A split prime is an odd prime dividing at least two of the rows X_p+1, counting the binary row.

**If 3 is the only split prime**, then e=v₃(n)≥5 and 5 and 7 each occur exactly once. Moreover

    e ≡ 6 (mod 12)    implies    6·73^31·293 | e,    hence e > 10^61.

A periodic sieve excludes at least 638328 parts per million of all positive integers as values of e. This is a density of integer indices, with no probabilistic assertion about solutions. The lower bound leaves the progression open. No abc assumption is used.

**With arbitrary splitting**, retain the weight T of [SharedOdd](SharedOdd.md) outside any one split prime q. If T≤1/3000, then 5 divides n and 7 occurs exactly once. In particular if either fails, the sum of reciprocals of split primes other than q exceeds 1/3000 for every choice of q. This uses the no-split classification of [WholeGap](WholeGap.md). Only the forcing of 5 and 7 and the lower bound e≥5 in the q=3 case are asserted under the relaxed hypothesis.

## Forcing 5 and 7

By SharedOdd, q=5 already gives the claimed factors. Otherwise q=3 and e≥4. Delete all odd suppliers of other split primes and their ancestors along whole edges, as there. The retained abundance A is at least

    (2·512/513)(1−9/2999) > 2·994/1000,

since the deleted reciprocal sum is at most 9T/(1−T). Every surviving odd successor has odd part a power of 3 times a product of surviving whole powers of other primes, each whole power used at most once. Drop the row at 3 with allowance 1+3^(−e) even when it was already deleted.

As in [FiveChains](FiveChains.md), link each remaining power to its smallest whole child if one exists. A chain beginning at x has abundance at most 1+2/(x−1), since the next y≥2x−1. For H=100000 maximise the chain recursively up to H, allowing a factor 1+2/H thereafter. A next y must satisfy 2x|y+1 and every full odd factor of (y+1)/x other than powers of 3 must exceed x. Here those factors are the exact prime powers in the factorisation. The test allows incompatible choices between chains, giving an upper bound.

Multiply the maxima for all allowed minima 2^t 3^j−1 through H, t≥1 and j≥0. For fixed d=3^j let k be the first 2^t d>H+1. The sum of reciprocal costs of larger chains with these minima is at most 8/k by geometric summation of 4/(2^t d). When k=2d the bound for this and all later d is 6/d. For total cost C use the factor 1/(1−C). The [exact search](check_three_chains.py) gives these upper bounds rounded upwards.

| Forbidden full powers | Minimum e | Upper bound |
|---|---:|---:|
|5 and 7|4|1.53246575|
|5 and 49|4|1.97731781|
|7 and 11|5|1.79800209|
|7 and 121|5|1.97863451|

If 5 were missing from the retained collection, either 7 or 49 would be missing as well. This proves that 5 survives. Once e≥5, similarly use the incompatibility of 11 and 121 to force 7.

### Excluding e=4

The row 81 supplies 41 once, hence 41 cannot be split because that would give T≥1/42. Its successor supplies 7 once, likewise unsplit. The closure 81,41,7 survives deletion and returns one copy of 3. Remove it and put L=2/∏(1+1/x) over the closure. The remainder has abundance in (0.994 L,L). It contains 5, which supplies a 3. The binary row supplies at least one further 3, so at most one copy can be supplied by the remaining rows.

Start with visible unused power 5. At any prefix with abundance P<0.994 L, unused set R and h copies of 3 left, the next power must be at most

    floor((2(|R|+h)+8)/(1−P/(0.994 L)))+1.

Indeed above this cutoff each chain using a visible child or a copy of 3 contributes at most twice the reciprocal cutoff, counting each resource once. The other minima are Mersenne numbers, with total cost at most eight times that reciprocal by geometric summation. Link to an unseen whole child first for this argument. Enumerate successors equal to a power of 2 times a subset product of R and at most h copies of 3. Reject reused bases and abundance reaching L. All 62 prefixes remain below 0.994 L, with largest cutoff 215 ([log](three_bounds.log)). This excludes e=4.

## The progression 6 modulo 12

Now assume only 3 is split. If e=6t with t odd, then 3^e+1 supplies 5 and also 73 with valuation k=1+v₇₃(t), by lifting from 3^6+1=2·5·73. Thus the full power at 73 is 73^k. For k<32 the following forced paths contradict uniqueness. Each arrow follows an exact prime power dividing the preceding successor, except that at the last arrow divisibility suffices.

* For k odd the path is 73^k → 37 → 19 → 5. The 37 valuation stays one since k<37.
* For k≡2 modulo 4 the successor pays 5 directly.
* For k≡4 modulo 8 the path is 73^k → 14199121 → 49, contradicting the simple 7.
* For k≡8 modulo 16 the path is 73^k → 113 → 19 → 5.
* For k=16 the successor pays the prime r=325188939908904785521061417281 once. Both r and its child 1110085633 supply 7.

Consequently 73^31 divides t. Since 438 divides e with odd quotient, the factor 293 occurring once in 3^438+1 must receive extra copies, as 293+1 is divisible by 49. Thus 293 divides t too.

## Checking the other progressions

Each [certificate row](three_paths.txt) starts with d and then gives one or two comma-separated paths from 3^d. For e/d odd, the first prime on each path has unchanged valuation unless it divides e/d. Thus every intermediate full power stays forced except in those residue classes. A one-edge path needs no exception since the final valuation can only increase. Each single path ends with excess at 5 or 7. A pair ends with two distinct suppliers to the same prime. If two proposed suppliers have the same base but different powers this is already impossible.

Condition on v₂(e)=s, of relative density 2^(−s−1). Keep divisibility-minimal odd indices u=d/2^s. Compute the union of multiples of u among odd integers by enumeration modulo the lcm for 3,5,7 and their listed composite products, then independence for distinct larger primes. Subtract an upper bound ∑1/(u r) for the exceptions at first primes r. Use the stronger allowance proved above at d=6. At d=8 the 193 valuation must be at least four, since valuations one and three force 97 → 49, and valuation two forces excess at 5. At d=9 the path through 37 forces 37|e/9. Then 223 occurs in 3^333+1 and must receive extra copies since 223+1 supplies 7 already paid by 3. This gives the additional factor 223. The calculation uses only s≤9.

The [sieve checker](check_three_sieve.py) verifies the 101 rows and the extra paths with integer valuations and recursive primality certificates. For each distinct prime divisor of p−1 it checks a witness forcing the full corresponding prime power into the order modulo every prime divisor of p. [Output](three_sieve.log) gives the density by class. [Lean](ThreeChains.lean) checks only the retained abundance comparison, case partition and final magnitude ([axioms](ThreeChains.log)). Neither search is a fully formalised proof.
