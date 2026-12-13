# The fourth-power-free coefficient product exceeds 1302

Together with [the earlier intervals](through800.md), the computer-assisted calculation gives **D ≥ 1303** for any primitive 4-full solution. Here D is the product of the absolute fourth-power-free coefficients in the signed quartic, or equivalently the product of p raised to the remainder of its valuation in abc modulo four. This is separate from Lean.

## Coverage

Run python3 interval1302.py for the full interval. In the saved run interval1302.log supplies the completed result lines through 1130. The calculation was paused during 1131 and resume1302.py starts afresh at 1131. The replay uses the completed result lines only. To reproduce the two-file layout retain just the first 355 result lines of the first calculation, and run python3 resume1302.py > resume1302.log.

Run python3 coverage1302.py. The independent enumeration agrees with the local list and the rank survivors match the batch calculation in excess.log. Of 559 new local patterns, 346 fail the rank test, 134 close by [splitting the odd fourth powers](coefficient-bound.md), 63 close by the [joint sieve](extension11.md), and 16 need more work. For a fresh two-file run preserve the earlier logs or work in a separate directory.

## The 16 residuals

Run python3 replay1302.py with assertions enabled and GP on PATH. The replay requires the coverage logs and the saved rational point in heegner1103.log. It checks the point equation directly. See replay1302.log for all witnesses and counts.

For an odd prime p dividing D, use the [cusp equation](cusp.md) on each selected curve. The quadrupled generators reduce to smooth points, giving a nonzero row of additive parameters modulo p. For rank one this forces the free coefficient to vanish modulo p. For rank two a row (a,b) leaves precisely the multiples of (b,−a). The code uses only curves with torsion of exponent two and enough independent points to attain the GP rank upper bound.

At good primes q with group order N divisible by p exactly once, multiplication by N/p kills rational torsion and factors through the quotient modulo p. The common kernel on generator coefficients is checked to be zero by testing all projective directions. This proves independence modulo p and index prime to p. Thus the rational point has consistent coefficients modulo p across the cusp and all good reductions, by multiplying by the subgroup index and inverting it modulo p. Where the kernel line has nonzero image, a table gives its scalar from the projected point. Intersect the tuples of scalars obtained from common projective quartic points modulo successive q. Empty intersections close nine rows at 862, 881, 904, 943, 946, 1016, 1271, 1297 and 1298.

Three further rows leave only the zero tuple. Hence N/p must kill each selected image at **every** good prime with p dividing N, including primes where only some curves participate. For (2,−593,1) the second curve fails at 4621 with N=4744. For (2,−1,593) and (2,−3,211) restrict the projective points by this condition before applying the ordinary joint sieve. The intersections are empty at 2281 and 2531 respectively. The earlier False results from the line test alone are inconclusive and are superseded by these combined checks.

At 1045 use triple1045.py and [the rank-three construction](after257.md) at p=19. At 151 and 227 the pair of projections distinguishes all 361 vectors on each kernel plane. The 31,161 joint triples reduce to 1,660, 112, 12 and zero at 379, 607, 683 and 911. At 1103 an additional point on the curve with coefficient −1103 permits a joint exclusion at 19. At 1201 and 1217 the cyclic quotient with coefficient +1201 or +1217 has rank zero by the [central value argument](after257.md). Both rigorous lower bounds exceed 5.

## Relation to abc

Writing R=rad(abc), we have abc ≥ D R⁴ and ab < c²/4, so c³/R⁴ > 5212. This clears the particular comparison 2 + 3¹⁰·109 = 23⁵, whose ratio is about 5208.29. The comparison supplies no universal upper bound. With the earlier search through 10²¹ we also have (c/R^(6/5))¹⁰ > 10²¹ · 5212³ > 1640¹⁰. No effective estimate this sharp is proved here.
