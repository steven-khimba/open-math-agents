# The classes at 257 and beyond

This extends [the earlier bound](coefficient-bound.md) without a height cutoff. The computations are local and use PARI/GP and exact Python arithmetic.

## Difference cases at 257

The only locally viable triples at 257 are (257,−1,1), (1,−1,257) and (1,−257,1). The first two would give positive rank on E: Y² = X³ + 257X by [the nonintegral quotient argument](twists.md). Here PARI's ellrank gives an upper bound of two. We can prove rank zero by another method.

Exact conductor and root number calculations with ellglobalred and ellrootno give N=4227136=2056² and sign +1. Write aₙ for the coefficients of the elliptic L-series and t=exp(−2π/2056). Splitting the Mellin integral at the fixed point of the Fricke involution gives

    L(E,1) = 2 ∑_{n≥1} aₙ tⁿ / n.

See [Cremona, Algorithms for Modular Elliptic Curves, §§2.8 and 2.13](https://johncremona.github.io/book/fulltext/index.html). The sign only justifies this expansion. For prime powers the Hasse bound and Euler factors give |a_{p^k}| ≤ (k+1)p^(k/2), including the bad-prime bounds. Since k+1 ≤ 2^k ≤ p^k, multiplicativity gives |aₙ| ≤ n². At cutoff K an absolute bound on the omitted part is

    2 tᴷ ( K t/(1−t) + t/(1−t)² ).

Run python3 central.py 257. At K=10280 the rational outward-rounded calculation in central.log gives 7.4090737 < L(E,1) < 7.4090741. It bounds π by Machin's identity with alternating arctangent series, then bounds t by alternating exponential series. All subsequent operations use a scale of 10²², rounding each power and each term outwards. No numerical analytic rank estimate enters.

Run python3 check257.py for a second evaluation. It recomputes all 10280 coefficients by counting points at the good primes (pairing x and −x when p is 3 modulo 4), using zero at the two additive primes and the Hecke recurrence. All agree with PARI. With the weaker 3.14159 < π < 3.14160, Taylor bounds of degrees three and two and backwards evaluation starting at the negative tail bound, it gives L(E,1)>7. The conductor and sign calculations are shared inputs.

The curve has j=1728 and complex multiplication by the Gaussian integers. By [Coates and Wiles (1977)](https://doi.org/10.1007/BF01402975), nonvanishing gives algebraic rank zero. This argument also provides a test for other nonzero d in Y²=X³+dX whenever the sign is positive and the computed lower bound is positive.

## The sum cases

For x⁴+z⁴=p y⁴, the 4-full condition forces p to divide y. Use the first two cyclic quotient maps of (1,−p,1). Both target Y²=X³−pX, with independent choices of representatives for their two images. Apply [the paired sieve](coefficient-bound.md) with modulus 2p. For p=257 the same group is saturated at 2 using 3 and 11 and at 257 using 3083 and 4111. The intersections at 2477, 4241 and 5197 contain 5184, 64 and 0 pairs. Thus the remaining case at 257 is excluded. Run python3 sum257.py. The control for the older case 226 still reproduces its earlier log.

For p=337 the same argument uses saturation primes 3 and 7, then 8087 and 20219. Intersections at 5521, 6217 and 6733 contain 40584, 386 and 0 pairs. Run python3 sum337.py.

## Further range

The command python3 beyond.py 320 258 gives 59 local survivors, 22 after the rank tests, and no unresolved cases. See beyond320.log. Together these steps give D ≥ 321.

## Completing the interval through 400

Run python3 interval400.py and python3 check382.py. The first reruns 258 through 400 in one calculation. Its 142 locally viable patterns agree with the enumeration in excess.py. The 59 survivors of the rank tests agree exactly with the corresponding list in excess.log. Of these, 39 pass through the splitting argument, 17 are excluded by the ordinary joint sieve, one by the paired calculation for 337, and one by the following three-curve calculation. The last pattern (2,−191,−1) at 382 is resolved separately by check382.py, adding 4583 and 5347 to the saturation primes and finding an empty common image at 4583. The older beyond400.log was stopped during the slower test of 377 and is not used.

At (1,−29,13) the three curves have coefficients −4901, −377 and 10933, all of rank three. The script triple377.py checks saturation at 29 and retains the free coefficients modulo 29 subject to the additive condition at 29. Each curve retains 841 vectors. At each good q use the curves where 29 divides the group order N. Multiply by N/29, which kills rational torsion since it is even. Each common quartic point gives a tuple of images. At 347 and 463 all three curves participate. For each curve the pair of images distinguishes the 841 vectors. Join the tuples for those primes in every possible way, giving 156975 triples of vectors. Retain the same triple across the subsequent primes, testing only the active components. At 811, 2087, 2203, 2551 and 293 the surviving counts are 5177, 429, 25, 5 and 0. See triple377.log. This retains correlations between the three rational points, even when individual projections would pass.

Run python3 controls400.py for positive controls at 257, 337 and 377. The identities 4⁴+1=257, 4⁴+3⁴=337 and 2⁴+13=29 survive as quartic points at all tested good primes. Their quotient images are checked exactly in the computed bases. In each case the middle root 1 fails the required coefficient-prime condition, as witnessed by the nonzero smooth reduction of the quadrupled image.

This gives **D ≥ 401**, so c³/R⁴ > 1604. These are computer-assisted restrictions, separate from the Lean finiteness proof.
