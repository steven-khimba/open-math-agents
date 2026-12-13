# Prime support of a putative solution

Let R = rad(abc) for a primitive positive solution a+b=c. Since the three terms are pairwise coprime, they are all 4-full exactly when R⁴ divides abc.

The [von Känel–Matschke S-unit tables](https://bmatschke.github.io/solving-classical-diophantine-equations/) give two exhaustive lists. The first covers R ≤ 10⁷ and the second covers prime factors at most 53. See also [their paper](https://arxiv.org/abs/1909.00480). Run python3 sunits.py to stream both tables. The counts, maxima and SHA-256 digests are recorded in sunits.log.

| Range | Rows | Maximum c | 4-full hits |
|---|---:|---:|---:|
| R ≤ 10⁷ | 432,408 | 8,251,953,408 | 0 |
| All primes ≤ 53 | 1,663,449 | 7,058,844,079,092,540,383 | 0 |

For each row the check verifies the sum, ordering and coprimality. It verifies squarefreeness of the reported R by sieve or divisibility into the product of the first 16 primes. It checks R divides abc and abc divides R raised to the bit length of abc. These two divisibilities give equality of the sets of prime divisors. The lists overlap.

Consequently any solution has **R > 10⁷ and a prime divisor at least 59**. These inferences use the authors' completeness results. We did not regenerate the tables. Both maxima are already below the independent height search bound, so the useful new information is the restriction on prime support at arbitrary height. A prime of exponent divisible by four need not appear in D, so the support restriction does not automatically improve the coefficient bound.
