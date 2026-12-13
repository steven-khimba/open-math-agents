# A four-prime exclusion and a linear test for arbitrary support

**Computer-assisted result.** If the product of a primitive 4-full triple a+b=c has exactly four distinct prime factors, its largest prime factor exceeds 500. There is no upper bound on the exponents. The [S-unit data](support.md) handle radical at most 10⁷. The calculation below handles the 67,362 remaining supports of this size with all primes at most 500.

## A linear lift for any number of primes

Fix an assignment of distinct primes pᵢ to three signed terms with signs s₀,s₁,s₂. Let gᵢ denote the term containing pᵢ, and write its exponent as eᵢ + M wᵢ. We seek the digits wᵢ modulo an odd prime r. Write Zⱼ for the signed product of the fixed powers pᵢ^eᵢ in term j.

Choose a prime ℓ outside the support with r dividing ℓ−1 and ℓ−1 dividing Mr. In the field modulo ℓ let γ generate the subgroup of order r. Write pᵢ^M = γ^dᵢ. This is possible since every M-th power has order dividing r. Put uⱼ = ∑ dᵢwᵢ over the primes in term j. After dividing by γ^u₂ the required relation is

    Z₀ γ^(u₀−u₂) + Z₁ γ^(u₁−u₂) + Z₂ = 0.

Tabulate all powers of γ and their indices. For each of r choices of the first power, the second is uniquely specified as a field element. A lookup either rejects it or gives its index. An empty list excludes the class. A singleton gives two linear equations over the field of r elements, regardless of the number of primes in the original problem. For multiple choices take the union of the corresponding linear systems. Intersect the constraints from different ℓ using the same w vector, although the dᵢ generally change. A different generator for each ℓ is harmless.

When r itself divides the product, the [Fermat quotient relation](three-prime-support.md) supplies one more linear equation modulo r. This is valid for any M. For the two terms not containing r, multiply the exponent of each base by its Fermat quotient, sum within each term, and equate the sums modulo r. All primes in the term containing r are omitted. The sign has Fermat quotient zero.

The linear test involves no bound on support size. Its success depends on whether enough independent equations are available and whether alternative pairs survive.

## Initial enumeration

Let P=(2,q,p,h) with q<p<h odd primes at most 500 and 2qph>10⁷. The even term is positive in the signed equation. Label it 0 and label the odd terms 1 and 2 in order of first occurrence among the remaining primes. At least one odd term must occur since two units cannot sum or differ to give a multiple of 16. The 26 nonconstant assignments of the three odd primes to labelled terms pair under swapping terms 1 and 2. This gives 13 placements and three choices of signs for each.

As in [the three-prime enumeration](three-prime-support.md), use representatives from 4 through M+3. Begin with M=12 and modulus 65520. For fixed first three powers solve the linear congruence in the final power h^e, retaining every root before lookup. For each refinement enumerate every possible lift and check the new prime powers from four.cpp. The component exponents are at most four, so nonunit powers are already zero on their own component. The program checks periodicity on all residues. At every odd prime pᵢ of the support the two surviving signed terms U,V must satisfy Uⁿ=(−V)ⁿ modulo pᵢ with n=(pᵢ−1)/gcd(M,pᵢ−1), since changes to their ratio are M-th powers.

| Period | After addition tests | After support tests |
|---:|---:|---:|
| 12 | 975453 | 38358 |
| 36 | 12760 | 10856 |
| 180 | 6127 | 4643 |
| 360 | 19636 | 16982 |
| 720 | 22988 | 22002 |
| 5040 | 7684 | 6932 |

The number can increase when an exponent class splits. Apply the linear lift at M=5040, trying odd support primes r with auxiliary primes ℓ=kr+1 for k dividing 5040 outside the support. All these supports have q≥23. There were 6126 exclusions by inconsistent singleton constraints together with the Fermat equation, 660 by branching and 144 by empty lists. Two rows remained.

## The last two classes

Both rows have the equation

    2ᵃ 331ᵈ = 151ᵇ + 251ᶜ.

The exponents (a,b,c,d) are (5,3,2,2) or (2525,3,2,2) modulo 5040. The small identity 32·331²=151³+251² explains the difficulty. The odd exponents there are too small for 4-fullness.

For r=331 the following pairs of auxiliary primes each give two singleton lists and a combined system of rank four.

| M | Auxiliary primes |
|---:|---|
| 5040 | 1668241 and 278041 |
| 5040·331 | 276093721 and 92031241 |

Thus both rows force b≡3 and c≡2 modulo 331². Since the even term must vanish modulo 331³, the powers 151^(330b) and 251^(330c) must agree there. Euler's theorem permits reducing b,c modulo 331². The residues are 6109930 and 851002 respectively, a contradiction.

## Replay and scope of verification

    c++ -std=c++17 -O3 -Wall four.cpp -o /tmp/four939
    /tmp/four939 500 10000000 > four500.log 2> four500.count
    python3 log_lift.py four500.log > four500.left 2> four500.result
    python3 four_last.py > four_last.log
    python3 four_verify.py > four_verify.log

Run with assertions enabled. The last script independently counts supports, checks the 6932 rows for distinctness and the addition congruences, then recomputes all final exclusions. It divides by the even term's multiplier, uses inverse generators, constructs the Fermat equation from the ratio, and uses Gauss-Jordan elimination. It does not independently regenerate the full list of exponent classes from scratch. The calculation is not formalised in Lean. No conclusion for larger supports follows solely from this finite enumeration.
