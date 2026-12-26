# A finite set of possible interruptions to the forcing argument

Let n be unitary perfect, X_p=p^v_p(n), a=v₂(n), e=v₃(n), and assume e≡6 modulo 12. A supplier of an odd prime r is a prime p|n with r|X_p+1. A prime is split if it has at least two suppliers, including the row at 2 where applicable.

There is an [explicit set P](short_three_primes.txt) of 1224 primes strictly between 3 and 2^128 with the following property. **Unless a member of P is split**, all of the following hold.

* The exponent e has at least 1212 distinct odd prime factors and e>2^131410.
* The number 3^e+1 has more than 2^1193 distinct odd prime factors. Hence a≥2^1193.
* At least 859 distinct odd primes congruent to 2 modulo 3 divide 3^e+1 to odd valuation. Each is split or supplies 3. If 3 is unsplit, all 859 must be split.
* Either min(a,e)>2^(2^550), or there are more than 2^1193 distinct supplier and target pairs paying split primes other than 3 in the group starting at 3 defined below.

The first three assertions are elementary. Only the last uses Matveev's theorem. Neither the parity of a nor the number of split primes outside P is restricted. In particular with 3 as the only split prime, both exponents exceed 2^(2^550) in this progression, strengthening [ThreeCascade](ThreeCascade.md). A split within P is an alternative, not a contradiction.

## Starting without abundance estimates

Write e=2u. The odd number u is divisible by 3. Since 3^e+1 is divisible by 5, no other row may supply 5 under the hypothesis. This includes the case where the 5 valuation of 3^e+1 exceeds one. A prime in P dividing any row receives its entire power from that row.

The valuation of 73 in 3^e+1 is k=1+v₇₃(u), by lifting from 3^6+1. For odd k≤7, the row 73^k supplies 37 once, then 37 supplies 19 once, and 19 supplies 5. For k=2,6 the first row itself supplies 5. For k=4 the path runs through 14199121 and 49, and for k=8 through 113 and 19. Both end at 5. Hence 73^8 divides u. Next 3^146+1 contains 293 once. Unless 293|u, the row 293 supplies 49, which again pays 5. Thus 3·73^8·293 divides u.

For any d|u and prime r with v_r(3^(2d)+1)=1 the exact valuation at e is 1+v_r(u/d). The nine initial paths in [the checker](check_short_three.py) start with d dividing 3·73^8·293. If the first prime on such a path did not divide u, its simple row and the ensuing exact prime powers would force another payment to 5. This gives twelve known odd primes in u.

## A bounded list of required primes

Each [certificate line](short_three.txt) gives d,h,p with p=4dh+1, p≡4 modulo 5 and v_p(3^(2d)+1)=1. The factorisation of d uses earlier forced primes at most once each, except for up to eight copies of 73. Thus d|u. If p did not divide u its simple row would supply 5. This forces 1200 more factors into u. Here h need not be 1, which allows the primes to stay small. In fact v_p(u) is odd, since an odd full exponent at p would pay 5.

The checker verifies the exact valuation by modular powering modulo p and p². It proves primality by factoring p−1 and finding, for each prime divisor, a witness forcing the corresponding full prime power into the multiplicative order modulo every prime divisor of p. The witnesses imply each such divisor is at least p. The initial arithmetic uses trial division. The product of the 1212 odd primes has 131411 bits.

## Odd valuations that cannot disappear

Apply [LayerParity](LayerParity.md) at x=9. For odd j>1 let C_j=Φ_(2j)(9). It is odd and 1 modulo 3. Call an odd prime r≡2 modulo 3 new at index j if j is the first odd index for which r divides 9^j+1. After its initial occurrence at i it occurs once more in each C_(i r^k), k≥1, by lifting. Such a returning prime must be the largest prime divisor of the index since i|r−1. Thus there is at most one return per index. A return requires at least one new prime to odd valuation by parity, so its possible cost of one lost odd valuation is always covered. Without a return, one new prime to odd valuation forces at least two. These net changes sum over all j|u by telescoping at each prime.

Among the certificate primes 431 are 2 modulo 3. They have 431 different first indices j>1, computed by removing redundant factors from d in the relation 9^d≡−1 modulo p. Each is simple at its first index. For 429 of these indices the largest prime divisor r either is not 2 modulo 3 or fails 9^(j/r)≡−1 modulo r. There is no return at these indices. The other indices have nonnegative net change. The initial 9+1 supplies 5, giving 1+2·429=859.

An unsplit r counted here has odd full exponent and therefore pays 3. Since X_r≤(3^e+1)/2<3^e, it cannot be the sole supplier of 3. This proves the claimed alternative even when a is even.

## Many groups, or many payments to other split primes

Use c equal to the product of the first 1194 certificate primes and b=e/c. The remaining six have product greater than 2^600. Form the 2^1194 factors Φ_(2d)(3^b) for d|c. After ignoring index 1 and at most 2388 indices affected by moving lifted copies as in [ThreeCascade](ThreeCascade.md), each remaining factor exceeds one and has odd prime support disjoint from the other remaining factors. Indeed its ratio to 3^(bφ(d)) differs from 1 by at most 2·3^(−b). Each resulting odd prime requires at least one dyadic payment in the product identity, whose total valuation at 2 is a+1.

Start from 3, following odd payments through unsplit vertices and stopping on reaching 2, 3 or another split prime. Let U count distinct supplier and target pairs in this group ending at split primes other than 3. The squarefree divisor inequality (1) of ThreeCascade works whether 3 is split or designated as a stopping point. It uses only unique supply for the internal vertices. If min(a,e)≤2^(2^550), then S=2^37 log₂(min(a,e)+2)≤2^588 and b≥2S. Thus

    2^1194 ≤ 2389 + U + 4 S²,

forcing U>2^1193. This is a count of pairs. A single split prime may be paid by many suppliers.

## Verification

Run `python3 check_short_three.py` in this directory. The [results](short_three_checks.log) include the two exceptional indices. [Lean](ShortThree.lean) checks three local inequalities ([axioms](ShortThree.log)). The layer arguments and use of the earlier Matveev estimate are written proofs. There is no requirement to run the earlier abundance searches for this result.
