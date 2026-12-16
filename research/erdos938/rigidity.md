# A rigidity test for the degree-23 Pell parametrisation

**Local written proof with finite calculations.** Let P=P₂₃, with the normalisation
in [density.md](density.md). For fixed rational polynomials A,D with D monic of
positive degree, suppose

    Q=A²D³,       deg(Q−P²) ≤ 23.

Then deg D = 2. In particular no higher-degree polynomial of this form can give a
powerful intruder for infinitely many of the 23 parameters. Together with the
[quadratic calculation](density.md), this rules out every fixed expression of that
form taking integral values strictly inside the relevant interval infinitely often.
A constant D gives a rational polynomial square after leading-coefficient matching,
and integral values of a rational square are integer squares. Only the middle
square lies strictly between the endpoints. This does not classify varying
expressions, functions of other parameters, or individual powerful numbers.

## Moment identities

Write p=23, d=deg D and f=deg A=23−3d/2. Then d is even, 2≤d≤14.
Make A monic, calling the result F, and put H=P/2048, also monic. The top
23 coefficients of F²D³ and H² agree. Thus by Newton identities the roots of
F with weight 2 and D with weight 3, counted with multiplicities, satisfy

    Σ w_i r_i^j = 2p M_j,    0 ≤ j ≤ 22,
    M_j = 0 for odd j,   M_{2l} = binom(2l,l)/2^l.

Indeed the roots of H are √2 cos((2i+1)π/46), 0≤i<23. Symmetry gives odd
moments and expansion in exponentials gives the even ones by cancellation of
the nonconstant harmonics. In particular all M_j are p-integral.

## Denominators cannot evade reduction

Work in a finite extension of the p-adics splitting F and D. If any root has
absolute value greater than one, multiply all roots by the reciprocal λ of a
root of largest absolute value. Now all scaled roots are integral and one is 1.
For every integral polynomial U of degree ≤22 (coefficients in the valuation
ring), the moment identities give

    (Σ w_i U(λ r_i))/p ≡ 2U(0) modulo the maximal ideal.

Group the scaled roots by residue. For each group an integral polynomial of degree
less than f+d can select exactly that group, taking value 1 on it and 0 on all
others. Indeed the monic products of linear factors from different groups have
unit resultants, so use polynomial CRT and reduce modulo the monic total product.
If no root reduces to 0, include a further factor X and prescribe 0 there. This
still permits degree ≤ f+d ≤22. For each selector the group weight is a multiple
of p by the identity before reduction. For the group of 1, the quotient by p
is thus 1 or 2, whereas the displayed congruence makes it zero. Contradiction.

Hence F and D have p-integral coefficients. Applying the same selector argument
without scaling, using only divisibility by p, shows that each residue group has
weight divisible by p. There are either two groups of weight 23 or one of weight
46.

## Moment test modulo 23

Over a finite unramified extension containing the residue centres, lift each
centre α and factor each polynomial by residue group using Hensel's lemma.
Write f_α,d_α for the two multiplicities and m_α=max(f_α,d_α). For a monic
factor of degree n in a single group, shifting its centre to zero gives all
nonleading coefficients divisible by p. Newton identities then make all
positive power sums divisible by p and those of order greater than n divisible
by p². Therefore for

    L(X) = ∏ (X−α)^(1+m_α)

and every j≥0 with j+deg L≤22, the weighted sum of X^j L over the roots
vanishes modulo p² by expansion at the lifted centres. Dividing by 2p shows

    Σ_i L_i M_{i+j} = 0 mod p.

The complete search in [moments.py](moments.py) checks these linear conditions.
With two centres, 2f_α+3d_α=23 gives d_α in {1,3,5,7}. Enumerate distinct
elements of the prime field and, for equal multiplicities, all monic irreducible
quadratics for the conjugate pair. Frobenius leaves no other possibilities.
Only (1,1) survives, yielding d=2. A single centre belongs to the prime field.
For d≥4 the only possibilities are ±5 with d in {4,6,8,12,14}.

## The single-centre case modulo 23³

Shift by z=5 or −5 and reverse each monic polynomial, writing for example
C(Y)=Y²³ H(z+1/Y), and U,V likewise for F,D. Then U²V³=C² mod Y²³.
All three have constant term 1 and every positive-degree coefficient divisible
by p. Direct expansion in the script gives p² dividing C_j for 12≤j≤22,
and, modulo p³,

    C₂₂ = 529,   [Y²²] C^(2/3) = (6C₂₂−C₁₁²)/9 = 6877.

All truncated binomial coefficients used here are p-integral since orders are
less than p. For d≤8, U=C V^(−3/2) modulo Y²³. The coefficient of degree
22 on the right is C₂₂ modulo p³. Indeed terms with two nonconstant factors
from V have degree at most 16 unless multiplied by a positive-degree term of
C, and terms with one require C of degree at least 14. Three such factors
already vanish modulo p³. This contradicts deg U<22.

For d=12 or 14, V=C^(2/3) U^(−2/3) and deg U≤5. The same calculation applies
since C^(2/3) also has coefficients divisible by p² in degrees 12 through 22.
The nonzero residue 6877 contradicts deg V<22. This proves the claimed restriction.

## Scope of the obstruction

Any fixed rational polynomial agreeing with the required interval at infinitely
many unbounded t must differ from P² by a polynomial of degree at most 23,
since its discrepancy is bounded by 4P(t) there. The result does not force the
absence of an intruder for even one index. A witness depending on a different
subsequence parameter, as happens in the degree-7 and degree-15 constructions,
is outside its hypotheses.

## Extending to arbitrary fixed rational polynomials assuming abc

**Claim.** For any fixed rational polynomial Q, there can only be finitely many
k for which Q(t) is a powerful integer strictly between (P(t)−2)² and P(t)²−2
other than (P(t)−1)², where t=P_{2k+1}(5). This assumes the abc consequence
for radicals of separable polynomial values (Langevin's bound).

Suppose otherwise. As before Q has degree 46 and leading coefficient 2048².
Let R be any primitive irreducible integer polynomial occurring to exponent one
in Q, different up to associates from T=X²−2. All primes dividing R(t) outside
a fixed finite set occur with exponent at least two: by the resultant with the
remaining factors and by clearing denominators, they cannot receive extra
multiplicity elsewhere. Thus rad(R(t)) ≪ t^(deg R/2). Since T(t)=23s²,
rad(T(t)) ≪ t. But RT is separable, so Langevin's bound under abc yields

    t^(deg R+1−ε) ≪ rad(R(t)T(t)) ≪ t^(deg R/2+1),

a contradiction for ε<1/2. Every exponent at least two is a nonnegative
combination of 2 and 3. Factoring into monic irreducibles therefore gives
Q/2048²=F²D³ or T F²D³, with F,D monic rational polynomials. The first
case was handled above, including the constant-D square case.

### Exceptional factor T

Write G=U₂₂(X/√2)/2048 using the Chebyshev polynomial of the second kind,
so H²−2/2048²=T G² and G is monic of degree 22. Since
deg(Q−P²)≤23, we have deg(F²D³−G²)≤21. If D=1 this forces F=G by
factoring the difference of squares. That gives the endpoint, excluded by
hypothesis.

Otherwise d≥2 is even, f=22−3d/2. Apply the same weighted moment argument
to Q with the two roots of T now counted with weight one each. The selector
polynomials now need degree at most f+d+2−1=23−d/2≤22. In the denominator
argument no extra factor X is needed since both roots of T scale into the
zero group. Thus F,D are integral at 23. The two roots of T have distinct
reductions ±5, so each residue group weighs 23. At each sign we have
2f_±+3d_±=22, so d_± is even and at most 6.

Let F₀,D₀ denote the products of (X−5) and (X+5) to these multiplicities,
respectively. Write F=F₀+pF₁, D=D₀+pD₁ with integral coefficients at p.
The monic Laurent expansion at infinity of F D^(3/2) agrees with G through
its constant coefficient, since their squares differ by a polynomial of
degree at most 21. Modulo p² this expansion is

    F₀ D₀^(3/2) + p F₁ D₀^(3/2) + (3p/2) F₀ D₀^(1/2) D₁.

Indeed the monic square root at infinity is determined recursively by division
by 2. Because D₀ is a square the expression is polynomial, so G agrees with
it coefficientwise mod p². Choose a sign with d_± positive. All three terms
vanish at that signed 5. But G(±5) has valuation exactly one: T(±5)=23,
and P(±5)²−2 is congruent to 23³ modulo 23⁴. This is a contradiction.

### What changes in the search

The conclusion is pointwise in Q. Even a finite collection of polynomial
expressions in this parameter cannot obstruct all sufficiently large indices.
It leaves infinitely many possible varying expressions and it does not apply
to polynomials in a smaller parameter on a proper subsequence. It gives no
uniform threshold for an individual intruder chosen separately at each index.

### Rational functions and subsequences

The same result extends to fixed rational functions of t with arbitrary real
coefficients. In lowest terms with numerator and denominator degrees m,n,
choose m+n+1 distinct integer inputs giving integer outputs. Interpolation
gives homogeneous linear equations with integer coefficients for numerator
and denominator coefficients. Every nonzero solution gives the same function:
cross multiplication gives a polynomial of degree at most m+n with m+n+1
zeros, and a solution with zero denominator would be identically zero.
A nonzero rational solution exists by row reduction. Divide over the rationals
to write the function as a polynomial plus a proper fraction tending to zero.
At integer inputs the polynomial has a fixed common denominator, so integral
outputs along an unbounded sequence force the proper fraction to vanish
identically. The polynomial result applies.

In particular, on indices with 2k+1 a prime greater than 23, no fixed finite
list of rational functions in P_{2k+1}(5) supplies the intruder for all large
indices. This does not imply any of those indices is free of intruders: selecting
the next term of a square-times-cube sequence by rounding is not a rational
function.
