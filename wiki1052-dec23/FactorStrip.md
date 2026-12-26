# A bound for each fixed polynomial factor and a reciprocal tail

This is a research draft building on [DigitStripBound](DigitStripBound.md)
and [ReciprocalStripCase](ReciprocalStripCase.md). The latter removes
the reciprocal exceptions. Here we can use **only the polynomial factor
containing a given prime**, even when other factors are large.

Fix D and a residue s of a modulo D. Factor 1+2^s U^D over ℚ
into primitive integral irreducibles, positive at zero. Let B be
one factor, U=2^floor(a/D), β=deg(B)/D. Suppose Z is a prime
power dividing V(2^a+1), log₂ V=o(a), log₂ Z/a→z>0, with its
prime dividing B(U) and tending to infinity. For distinct primes
q_i=b_i·2^t_i−1 dividing Z+1 with odd b_i of log size o(a)
and t_i/a→τ_i>0, the proposed bound for any fixed list is

    Σ τ_i ≤ z(1−z/β) ≤ β/4.                                  (1)

No other factor can contain the growing prime by the fixed nonzero
pairwise resultants. Thus Z divides V B(U), and z≤β.

## Changes to the strip proof

Include 1/D in the weight group of DigitStripBound. In its basis
write the rational generator as 1/d, so d is a multiple of D.
Fix a modulo d and write T=2^floor(a/d). On replacing U by
2^floor((a mod d)/D) T^(d/D), take the irreducible factor A(T)
containing the prime, extracting a subsequence. Again the resultants
give Z dividing V A(T). Put γ=deg(A)/d≤β. Assume strict failure
of (1), hence strict failure with γ in place of β.

Use I=(A(T),Z). Its normalised jet cost is γ k(k+1)/2 by summing
over its simple roots, and the gain is still kz. Writing S=Στ_i,
take k,l just above D' (z/γ)/(z²/γ+S), D'/(z²/γ+S) for strip
width D'. The cost is D'²/(2(z²/γ+S))+O(D'), strictly less than
D'²/(2z) eventually. Hence Z is algebraic. In the quotient jet
comparison define μ as the sum of orders at the roots of A
divided by d, **not** by deg(A). The same comparison gives
D₀≤μ≤D₀, since each root contributes 1/d in normalised dimension.
For higher rank use the other Laurent variables as parameters
as in the last section of DigitStripBound. Equality exhausts the
weight range of P₀. More explicitly the required root factors
divide it over the parameter ring after scalar extension, and the
remaining Laurent polynomial has weight range zero, hence is a
monomial. Least weight zero forces that monomial constant.

Inversion with A/Z now gives (γ−z)m≤γm−D₀ for z<γ.
When z=γ the child comparison gives D₀≤mz directly. Thus again
D₀=mz, the leading coefficient is constant, and after making P
monic we have P₀=c A^j for some j>0 by irreducibility over the
small rational sequence field (factorisation would specialise over
ℚ). Each child fibre still specialises to (Z+1)^m. Irrational rates
are excluded as before.

## Removing the extra rational denominator

Write q_i+1=v_i T^h_i. A fixed v_i fixes all v_i by the common
value of P₀ at the positive evaluation points, so the fixed-curve
argument of DigitStripBound applies using A for the first ideal.
All ideals then have rational coefficients. The final divisibility
can still use 2^a+1 itself, so the sign contradiction is unchanged.

Otherwise the monic normalisation of P₀ is invariant under every
h_i-th root of unity by the moving evaluation points. Its root
set is exactly that of A, so the monic normalisation of A is
also invariant, since A is squarefree with nonzero constant term.
Thus H=lcm(h_i) divides d by containment of the roots in the
d roots of −2^(−(a mod d)), and A(T)=A₁(T^H).

For one child restart the strict dimension count with T'=T^H,
d'=d/H and A₁. The weight γ is unchanged, A₁ is irreducible,
and the child exponent is one. The single-child discriminant proof
in ReciprocalStripCase applies with n=d'mz. In its sum of squares
there are only γd' available roots, so

    Δ ≥ n²/(γd') + m² − mn = m²(1−d'z(1−z/γ)) > 0.

The genus and real sign contradiction require only that these
roots avoid the positive axis, which holds.

For several children use the equal-values curve in ReciprocalStripCase
through its conclusion B_odd=1+2^k for the common odd denominator.
Thus every h_i=H. Here d need not be least, so retain H. Reflection
gives at most two roots in the variable T^H, each of multiplicity
at most m. Consequently dmz≤2Hm while z≥Στ_i≥2H/d.
Equality makes (Z+1)/(q₁q₂) a small integer in the coefficient
field, forcing m=1 and the same sign contradiction. This proves (1)
subject to the cited strip and curve arguments.

## Consequences for unitary perfect numbers

Assume a=ν₂(n)→∞ and log₂ n=3a+o(a). Use the assignments in
[TwinStrip](TwinStrip.md). Fixed seed primes have negligible rate
by lifting and log₂ V=o(a). For the k largest contributions
extract limiting rates and group the positive ones by their assigned
seed powers. Let r≤k be the number of these groups, z_i their
seed rates and β_i the rates of their respective factors. Then

    S_k ≤ Σ z_i − Σ z_i²/β_i ≤ x − x²/(Σ β_i),   x=Σ z_i≤1.

If there are no groups then S_k=0. In particular with D=1,
for k≥2 the right side is at most 1−1/k by monotonicity of
x−x²/k on [0,1]. Thus outside the largest k the limiting lower
share is **at least 1/k**. For k=1 it is at least 3/4.
These are fixed-k asymptotics, with no uniform error in k.

If 3 divides a, take D=3. The factors have rates 1/3 and 2/3,
so every individual share is at most 1/6 and the first three
together at most 1/2. If a≡2 mod 4 use D=4 and
1+4U⁴=(2U²+2U+1)(2U²−2U+1), obtaining at most 1/8
individually and at most 1/2 for the first four combined.

More generally if a is eventually divisible by each fixed initial
product D of a list of distinct odd primes with divergent reciprocal
sum, all individual contributions are o(a). Indeed U^D+1 has
cyclotomic factors Φ_(2e) for e dividing D, of degrees φ(e)≤φ(D).
Hence max β≤φ(D)/D, arbitrarily small. This last qualitative
conclusion already follows from the sizes of the factors alone.

None of these bounds excludes growing numbers of small contributions
or handles arbitrary excess above 3a.
