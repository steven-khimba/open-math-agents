# Binary exponents for sole repeated odd components 3¹¹ and 3¹³

**Local computer-assisted reduction.** In both families the binary
exponent A must be an odd prime or a power of two. This uses the
[finite and phase exclusions](erdos1052-h2-3e11-3e13-probe-2026-12-10.md)
and the existing [prime-power layer obstruction](erdos1052-pure-prime-square.md#consequences-for-transfer-and-the-k2-branch).
The computations await independent review and Lean verification.

## Budget and a gap in the possible abundances

Cancel the fixed trees rooted in the factors of \(3^e+1\). The
remaining simple primes have product of \((p+1)/p\) equal to
\(T/(1+2^{-A})\). The seed \(2^A+1\) and remaining successors
together supply b copies of 3. Factoring each successor gives

| e | fixed simple primes | b | T |
|---|---|---|---|
| 11 | 7, 17, 67, 83, 331, 661 | 8 | 6561/4096 |
| 13 | 5, 7, 13, 17, 19, 103, 617, 398581 | 9 | 19683/16384 |

Partition the seed into two coprime factors (after removing all copies
of 3), assigning each root and all its descendants to the same part.
A simple prime cannot be supplied twice, so the two forests are disjoint.
For a factor originally of size \(2^d u\), count the copies of 3
removed from it together with its forest charge as i. Cancelling
children gives abundance \(2^{K-d}3^i/u\), where K is the dyadic
cost of its forest. Write \(C_i=3^i/2^{\lfloor\log_2(3^i)\rfloor}\).
When both u and its inverse are within a factor \(1+2^{-63}\) of 1
for each part, positive i forces the numerator after dyadic scaling
to equal \(C_i\), since abundance lies between 1 and T. This follows
by checking i from 1 through b. For two positive parts only the
following unordered pairs can occur, as both centres must be at most
\(T(1+2^{-63})\).

* For e = 11 the pairs are (1,7), (2,6), (4,4).
* For e = 13 the only pair is (2,7).

The [small forest replay](../../experiments/h2_low_layers.py) excludes
the following intervals \([C_i/(1+2^{-s}),C_i(1+2^{-s}))\)
with charge at most i. In the equal split at least one forest omits 5,
so that restriction is imposed only in its row. In all applications
the perturbations are strictly inside the upper endpoint.

| e | i | s | additional omission | visits |
|---|---|---|---|---|
| 11 | 1 | 32 | none | 60 |
| 11 | 2 | 32 | none | 160 |
| 11 | 4 | 63 | 5 | 89,037 |
| 13 | 2 | 32 | none | 160 |

The replay enumerates every admissible prefix through 127. At current
abundance a below target L with r unused charges plus free endpoints,
the next prime p satisfies \(p+1\le (2r+4)L/(L-a)\) by the
[reciprocal loss argument](erdos1052-h2-3e19-odd-layers-2026-12-12.md#exact-replay).
The upper endpoint U requires \(p>a/(U-a)\). It tests all possible
successors in that interval, keeping even composite candidates above
the deterministic primality range. Reaching L fails the check.
Thus two positive parts are impossible under the stated error bound.

## Odd A

We have \(A\ge257\). If composite let d be its largest proper
divisor, so \(d\ge17\) and \(d\cdot\operatorname{lpf}(d)\ge257\),
where lpf denotes the least prime factor. For d below 63, the replay
finds a repeated simple prime in the closure of \(2^d+1\) with
the fixed trees for all 14 eligible indices, including 49 and 55.
For larger d take the factors \(2^d+1\) and the complementary
quotient. Their normalised sizes are \(1+2^{-d}\) and
\((1+2^{-A})/(1+2^{-d})\). The first uses at least one 3,
so the second is pure. Its abundance is
\((1+2^{-d})/(1+2^{-A})\). Indeed its dyadic numerator must be
the adjacent power of two by the bound T. As d is odd and
\(A\ge3d\), the [Mersenne path bound](erdos1052-h2-3e19-odd-layers-2026-12-12.md#no-higher-power)
rules this out. Equivalently, writing \(x=2^d\), all vertices
exceed x and the possible Mersenne starts have exponents
\(d+2,d+4,\ldots\). Their total reciprocal loss is at most
\(2/(3x)\), below the required \((1-x2^{-A})/(x+1)\).

## Even A

Write \(A=2^t m\) with m odd. If \(t\ge7\), split off the first
seed factor \(2^{2^t}+1\). It is 2 modulo 3 and therefore has
a root congruent to 2 modulo 3, which pays a copy. Both normalised
errors satisfy the preceding gap condition. For \(m>1\) any prime
divisor of m indexes a second charged layer by the existing prime-power
layer obstruction, a contradiction. Hence m is one. The phases 4, 5
and 6 are excluded in the earlier probe, and phase 2 forces a second
supply at 17.

For phase 1 write \(A=2m\), \(B=(m-1)/2\ge64\), \(x=2^B\).
The two coprime odd factors of \(4^m+1\) are \(2x^2\pm2x+1\).
Normalising by \(2^m\) gives \(1\pm1/x+1/(2x^2)\), with both
ratios and inverses strictly below \(1+2^{-63}\). Thus one half
is pure. The plus half cannot be pure because its abundance would
be at least \(2/(1+2^{-63})>T\). For the minus half use the
[existing pure chain obstruction](erdos1052-signed-layer-transfer-lower-bound.md#every-prime-index-layer-at-least-seven-spends-both-units).
Its proof uses only the minus factor and the size of B, so applies
also to composite m. Explicitly, its cost must be \(2B+1\) and
its abundance is less than \(1+1/(x-1)\). Each leaf costs at
least \(B+1\), forcing one unary chain. Its successive primes are
\((2x-2)2^i+1\) for \(0\le i\le B\), since the reverse cumulative
costs give the distinct binary digits of \(2x-1\). Modulo 11 the
first ten terms force \(10\mid B\), making the penultimate term
\(x^2-x+1\) divisible by \(y^2-y+1\) with \(x=y^5\).

For phase 3 remove the forced tree \(257\to43\to11\).
Its successor product cancels to \(2^5 3^2/257\) in abundance.
The new targets are \(T'=257T/288\), with b reduced by two.
The [specialised replay](../../experiments/h2_low_forest.py) checks
the entire interval \([T'/(1+2^{-257}),T')\) by the
[path cover](erdos1052-h2-3e19-4mod8-replay-2026-12-12.md), with
cutoff 127, the corresponding fixed omissions and no prior supply
bounds. There is no width or vertex limit assumed. A guard hit would
be unresolved.

| e | T' | prefixes | visits | unresolved |
|---|---|---|---|---|
| 11 | 187353/131072 | 914 | 9,267,837 | 0 |
| 13 | 562059/524288 | 62 | 5,113,010 | 0 |

## Reproduction

~~~sh
python3 -B experiments/h2_3e11_13_probe.py --last-a 256 --timeout 1 --retry-timeout 30
python3 -B experiments/h2_low_layers.py
python3 -B experiments/h2_low_forest.py 11 --phase 3
python3 -B experiments/h2_low_forest.py 13 --phase 3
python3 -B experiments/h2_low_controls.py
~~~

The [controls](../../experiments/h2_low_controls.py) independently
reconstruct prefixes by disjoint whole trees and test reachable targets.
They matched both phase-three lists and recovered 20 positive
controls for each family.
