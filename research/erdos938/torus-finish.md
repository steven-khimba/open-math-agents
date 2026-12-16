# Finishing the fixed two-coordinate test

This is a continuation of [torus.md](torus.md), with the same abc assumption and notation. The claim concerns a single rational function on the Pell conic. It makes no uniform assertion about varying witnesses. The finite computations are exact, and the proof is written, not Lean-verified.

Normalise the variable by writing Z=αz, where α is the 23-adic square root of 2 congruent to 5 modulo 23 (or its negative for a single negative centre). Substitute in W,F,D and divide each by the appropriate leading coefficient. Now W has leading and constant coefficients 1, W=F²D³, and the two gaps are unchanged. Put π=√23. Valuations v are normalised by v(23)=1. The ground field at 23 has valuation group (1/2)ℤ and residue field 𝔽₂₃.

The [enumeration](torus.log) leaves, for d≥4, exactly the following types: a single centre, a pure F centre of weight 46 with other centres of total weight 46, or four centres of weight 23 each having one D root apiece.

## A single residue centre

Choose the sign of α so the centre is 1. Set w=1/(z−1) and write
A(w)=w^f F(1+1/w), B(w)=w^d D(1+1/w). Both have constant coefficient 1 and both reduce to 1 modulo π. The two gaps give

    A²B³ ≡ H mod w²³(w+1)²³,

where H is the unique polynomial of degree <46 congruent to (w+1)^92 mod w²³ and to w^92 mod (w+1)²³. The existence of integral H follows from the unit resultant. [slope.py](slope.py) verifies deg H=44, v(H_i)≥i/22 and equality at i=0,22,44 with reductions H_i/23^(i/22) equal to 1,4,6 respectively. For indices 23 through 43 the script explicitly checks divisibility by 23². Strictness outside multiples of 22 follows from the integer valuations of the rational coefficients.

Let r be the smaller of 1/22 and the minimum v(c_i)/i for nonzero positive-index coefficients of A and B. Scale w=y/λ with v(λ)=r in a finite extension. Multiplying the congruence modulus by λ^46 yields the monic y²³(y+λ)²³. The scaled difference is integral, so monic division gives an integral quotient. Reduction gives a congruence modulo y^46.

If r<1/22, the reduced product a²b³ equals 1 mod y^46. Differentiating gives 2a'b+3ab'=0 mod y^45. This polynomial has degree at most f+d−1<45, so the product has zero derivative identically. It is a polynomial in y^23. But any nonzero positive index surviving in a or b is a multiple of the denominator of 2r in lowest terms, at least 12 and at most 43. If that denominator is 23, the following additional argument is needed. Otherwise the least common multiple with 23 exceeds 92, impossible since the product has degree at most 92 and is nonconstant.

For denominator 23, r=1/46 or 1/23. In fact 2r has numerator 1 or 2. Only index 23 can survive in either a or b. At most one of f,d is at least 23, since 2f+3d=92. Its nonconstant term would contribute a nonzero coefficient at y^23 in a²b³, contradicting the original congruence. This also covers any multiple of 23 in the possible denominator range.

Consequently r=1/22. Choose λ^11=π. Only powers of Y=y^11 survive, with coefficients in 𝔽₂₃. Thus

    a(Y)² b(Y)³ ≡ 1+4Y²+6Y⁴ mod Y⁵.

Here a,b have constant 1 and degrees at most floor(f/11), floor(d/11). The code loops over every possible b (at most 23²), solves the four equations successively for the unique a modulo Y⁵ by division by 2, and checks its degree. No d survives.

## A pure F centre

Write β for a lift of the centre containing 23 F roots and no D root. On the other groups the sum of the m+1 from the earlier argument is ≤22: one mixed group has m≤20, or two groups have m≤10 each. Work in a finite unramified extension splitting the reductions. First-order Taylor interpolation works with 23 conditions at β and at most 22 elsewhere. Indeed at β centred sums of orders >23 vanish modulo π² by Newton identities, and that of order 23 vanishes too because its linear term has coefficient 23. Thus all order 1 through 22 sums there are zero mod π² by interpolation. The elementary symmetric coefficients at these orders also vanish mod π². The reverse polynomial of the centred factor is therefore 1+cT²³ mod π², where π divides c. In the logarithmic derivative modulo π³ the terms of degrees corresponding to orders ≥23 vanish: linear order 23 has factor 23, and the only possible quadratic contribution at 46 also has factor 23. This proves that Taylor terms from order 23 onwards vanish modulo π³ at β.

At the other groups the first-order argument in torus.md gives the stated vanishing for orders above m. Choose a polynomial V of degree ≤21 by CRT so that

    U(z)=z^(−22)(z−β)^23 V(z)

is 1 through Taylor order m at each other lifted centre. This is possible over the valuation ring since these centres and their differences from β are units. The weighted evaluation of U is 46 mod π³. Yet its constant coefficient is divisible by 23. Since deg V≤21, only powers 1 through 22 of z in (z−β)^23 contribute, and each binomial coefficient binom(23,j) for 1≤j≤22 is an integer multiple of 23. The moment identity gives 92 times that coefficient, zero mod π³. Contradiction.

## Four distinct residue centres

Here d=4, f=40. Write h for the monic reciprocal quartic of centres. Then D reduces to h and F to h^10. Use positions 0 through 22 and 70 through 91, a total of 45 coefficients, with targets 1 in position zero and zero elsewhere.

The linear map taking a polynomial of degree <40 to these positions of h^13 times it has rank 40 for every candidate, checked in [lift.py](lift.py). Since D^23 meets the targets modulo π², expanding F²D³ to first order around F=D^10 shows F−D^10 is divisible by π². Put F=D^10+(23/2)B. Subtract the targets and divide by 23. In these positions the equations become

    (D^23−1)/23 + D^13 B + (23/4)D³ B² = 0.

For nonconstant selected positions the first term has integral coefficients by Frobenius, since the positions avoid multiples of 23. In the constant position use D₀=1+u with π|u. The coefficients binom(23,j)/23 for 1≤j≤22 are integral. The corresponding terms vanish modulo π and only the linear term contributes to their divided differences modulo π, giving derivative 1 there. The term u^23/23 vanishes modulo π and its divided differences also vanish there since 22 factors are divisible by π. Thus the reduction depends only on h and the residue of B, and the divided-difference matrix reduces to the Jacobian with columns given by the selected shifts of h^13 for B and of h^22+13h^12 B for D.

Of the quartics exactly 13 admit a residual B. Each B is unique and the displayed Jacobian has rank 44 in all 13 cases. Two lifts in the same residue class cannot differ: divide their equation difference by the smallest power of π occurring in their coordinate differences and reduce to obtain a nonzero kernel vector. The reciprocal polynomial z^92 W(1/z) also satisfies the gaps and has the same reduced D since h is reciprocal. Its monic factors are obtained by reversing F,D and dividing by their nonzero constant terms. Uniqueness forces W to equal its reciprocal. In the original variable this means R(Z)=R(2/Z), reducing to the one-coordinate result exactly as for d=2.

## Scope

Together these exclude a fixed rational function in the two Pell coordinates supplying an extra powerful term at infinitely many indices, assuming the radical input in torus.md. They do not exclude an index-dependent choice of function, or fixed functions in a smaller parameter on a proper subsequence. In particular this is compatible with both of the explicit subsequences in density.md and does not resolve #938.
