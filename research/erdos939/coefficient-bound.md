# A bound independent of the height

Write R = rad(abc), L = abc/R⁴ and D = ∏ p^(vₚ(abc) mod 4) for a positive primitive 4-full identity a+b=c. Then D divides L. The following computer-assisted argument gives **D ≥ 257**. The unrestricted existence question remains open.

## Coverage

First apply [the exclusion through 11](extension11.md). It requires a prime at least 13 dividing D. Run the following in this directory with PARI/GP on the path.

    python3 beyond.py 123
    python3 beyond.py 200 124
    python3 beyond.py 256 201
    python3 paired.py

The ranges are inclusive. The enumeration in excess.py uses each fourth-power-free D, assigns whole odd prime powers to one of three terms, and places the full 2-part in the even term. For the signs and local tests see [the first restricted computation](restricted.md). After the local tests the three intervals have 78, 68 and 54 patterns respectively. Of these 27, 28 and 21 survive the three [rank bounds](twists.md). The positive bounds give no exclusion by themselves.

For each remaining pattern except those with two odd fourth powers, apply the simultaneous elliptic sieve of [the extension](extension11.md) with the additional [additive reduction test](cusp.md). The prime divisors of each coefficient must divide the corresponding root, and the even term has even root. These are the only required divisors supplied to the sieve. Only an empty intersection excludes a pattern at this sieve step. Curves without adequate subgroup information can be omitted.

## The auxiliary equations

If the signed coefficients are (D,−1,1), use [the factorisation](descent.md) E = 8mnW, W = m²+n², with m odd and n even. For just one exceptional odd prime apply the necessary conditions there first. Write e = v₂(D) and j in {0,1,2,3} for the residue e−3 modulo 4. Every odd prime power of D belongs to exactly one of M,H,F in

    m = M u⁴,    n = 2ʲ H v⁴,    W = F z⁴.

Only primes 1 modulo 4 can divide F. For each allocation, test the quartic

    (2ʲH)² (v²)⁴ − F z⁴ + M² (u²)⁴ = 0.

Each odd coefficient prime divides its own root because the original odd valuations are at least four. If j = 0 the first root is even. For j > 0 the two possible parities are tested separately, with no forced divisor 2 when the first root is odd. The other roots are odd. Allowing roots that are not squares only enlarges the candidate set.

For the rank argument at least two roots exceed one. Indeed W > 1 is odd and 4-full so z > 1. If u = v = 1 then M = H = 1 and j ≥ 1, giving W in {5,17,65}, impossible. Thus for any pair of roots a denominator greater than one can be chosen. Coprimality with the other two terms gives the required nonintegral X before scaling. The same local, rank and simultaneous sieve exclusions now apply.

## Two further sieve exclusions

The final range leaves (2,−113,1) and (1,−239,−1). See paired.py and paired-final.log. For the latter the two rank-one curves with coefficients −239 and 239 suffice once the good prime 3823 is included for saturation and reduction.

For the former the identity 2·2⁴+3⁴=113 shows why local solubility of the diagonal alone cannot suffice. Use the curves with coefficients −452 and 25538. Each has rank two. Use M=226 and keep both generator coefficients modulo M and the torsion choice on each curve. Saturation at 2 uses 3 and 7 or 3 and 11 respectively. Saturation at 113 uses 2711 and 3163 on both. Lift each admissible pair of generator coefficients modulo 113 from the additive test in all four ways modulo 226, retaining the torsion choice and testing the condition at 2.

At each good prime q used for the paired sieve at D = 226, the code checks M divides each group size N. For each curve multiply by N/M after reduction, so changing a representative by M times a point cannot affect this image. Equivalently a subgroup of index coprime to M represents every rational point modulo M times the full group, with the same representative working at every q. For each common quartic point modulo q take the Cartesian product of the two sets of matching representatives. Union these products over the quartic points, then intersect the resulting **sets of pairs** over the primes. Every hypothetical rational solution supplies a fixed pair surviving all intersections. In the order of paired-final.log, the first prime 14797 gives 33,696 pairs, 11299 leaves 32 and 12203 leaves none.

## The remaining quartic

The sole undecided pattern in these computations is (1,−97,1). By [Pădurariu's result, stated as Theorem 2.2 in this survey](https://arxiv.org/pdf/2412.11933#page=9), every positive primitive solution of x⁴+y⁴=97z⁴ has z=1. Here 97 must divide z, a contradiction.

Consequently c³/R⁴ = Lc²/(ab) > 4L ≥ 1028. The strict inequality uses unequal summands. As explained in [the earlier bound](excess.md), an available universal abc multiplier is far too large to close the remaining gap. These calculations are separate from the Lean proof of finiteness.

## Positive control

For the specific ordered bases returned in this run, the point (2,1,3) on (2,−113,1) projects to G₁+T on the first selected curve and −G₁ on the second. The control in paired.py checks these equalities at every good prime used, checks both representatives pass their 2-adic tests, and checks they fail the required condition at 113. This is expected since 113 does not divide the middle root 1. The control run paired-control.log agrees byte for byte with paired-final.log. A change of basis in a different PARI version may require updating this control.
