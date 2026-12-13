# The interval from 701 through 800

Run python3 interval800.py > replay800.log and python3 coverage800.py. The independent enumeration agrees on 778 local survivors with a prime above 11 through 800. The batch rank calculation agrees on the 301 remaining cases. Of these counts, 116 and 50 respectively are new. All new cases close. The incomplete interval800.log is superseded. Earlier ranges require [the separate checks through 700](through700.md).

The auxiliary split sometimes drops required divisibilities at 11 and 13, enlarging the sets tested. Three cases merit detail.

* For (706,−1,1) the [unrestricted descent](descent.md) puts 353 in W and gives m=a⁴, n=2ᵏb⁴ with k even, k≥2. Thus (a²)⁴+(2^(k/2)b²)⁴=353z⁴. The even term comes first in (1,−353,1). Its quotient with coefficient −353 has rank upper bound zero by PARI ellrank on y²=x³−353x. This can be reproduced with beyond.rankzero((1,-353,1)) after setting beyond.T.rank to an empty dictionary. The earlier difference case at 353 is a different equation.
* For (2,−353,1) the [paired sieve](coefficient-bound.md) uses quotients 1 and 2, with saturation at 2 via 3 and 7 and at 353 via 5647 and 9883. The four intersections at 3413, 6301, 18089 and 5647 leave 14368, 960, 192 and zero pairs.
* For (1,−259,3) use triple777.py. On each of the three rank-three quotients the cusp condition at 37 leaves 37² free coefficient vectors modulo 37. At each good q use multiplication by #E(Fq)/37 on each active quotient. This kills torsion and retains the correlated images of a single quartic point. At 443 and 739 the paired map has 1369, 1369 and 37 distinct images respectively. Retaining every vector in each fibre gives 327228 candidate triples. Further intersections at 887, 1193, 1627, 1877, 2069, 2663, 2833, 3529 and 3557 leave 5776, 3948, 104, 76, 64, 8, 4, 4 and zero. See triple777.log for saturation primes.

This gives the computer-assisted bound **D ≥ 801**, hence c³/R⁴ > 3204. The enumeration cross-check verifies coverage only. The individual elliptic calculations are not formalised.
