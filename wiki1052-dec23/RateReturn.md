# A rational relation forced by a large third return

**Conditional written deduction.** Use the rational-point case of
[OpenAI's truncated Vojta inequality](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L265)
and the geometric arguments in [SaturatedPaths](SaturatedPaths.md),
[ReturnSurface](ReturnSurface.md) and [ThirdReturn](ThirdReturn.md).
The external proof and the geometric deductions have not been independently
verified. Logarithms are binary.

Take a sequence of paths 2 → q → y → r as in ThirdReturn, with
a=ν₂(n) tending to infinity, P=2^a, q^b and y^d the full powers
in n, log(q^b),log(y^d) ≤ Ca and ν₂(r+1) ≥ εa for fixed C,ε>0.
At **every** joint subsequential limit

    (u,v,w) = lim (log q, log y, log r)/a

we have

    v ∈ ℚ + ℚu,      w ∈ ℚ + ℚu.                                     (1)

Thus the possible limiting triples lie in a countable union of
rational affine lines. If u is rational, all three rates are rational.
There is no denominator bound here. In particular these lines are
dense in the ambient space and this is not a finite numerical sieve.

There is also a separate restriction. In the sequence field L, over
the field k of height o(a), **P,q,y must be algebraically independent**
along any nonprincipal ultrafilter on the sequence. So even an exact
algebraic relation with small varying coefficients eliminates a case
which the rate test alone could allow.

## Reduction and the surface case

Pass to an ultrafilter on a convergent subsequence. By the
[initial reduction](ThirdReturn.md#reduction-to-an-independent-penultimate-prime)
b,d can be fixed, all three rates are positive, y is transcendental
over k(P,q), and r is algebraic over k(P,q,y). That reduction uses
only the large return, before any use of a small radical. Write
s=(y^d+1)/r. The normalised 2-adic valuation has residue −1 at r
and the residue of y is transcendental over k.

If q is algebraic over k(P), take the smooth projective curve with
field k(P,q). Resolve and include the supports of P,P+1,q,q^b+1
as in SaturatedPaths. Take its product with the y-line, with the
two extra sections 0,∞. This is saturated since y divides q^b+1.
Resolve the extension adjoining r and s with reduced inverse
boundary D. The log discrepancy has normalised height zero.
On the resulting surface Y we still have μ(K_Y)<0. Indeed
h(K_Y+D)=N¹(D)+o(a) on the total models, while h(D) exceeds
N¹(D) by at least a/m+o(a) since the pole divisor of P is
bounded by mD for fixed m and its real local height is a+O(1).
As in [the height convention](ReturnSurface.md#a-height-convention-over-a-small-coefficient-field),
all vertical changes over the coefficient model cost o(a), including
in this comparison of local heights.

The [surface Euler argument](ReturnSurface.md#the-euler-derivative-of-an-integer)
now applies with δ=y∂/∂y. The derivation is tangent to the entire
old boundary on the curve times the line, since it fixes the curve
field. The two integers r,s have negligible denominator. Negativity
therefore gives finite-dimensional spans over k of their δ-iterates.
The [factor argument](ReturnSurface.md#algebraic-factors-of-qb1)
gives r,s in k[y] since their product is 1+y^d and y is a prime
of positive rate. This contradicts the residues at 2. Hence P,q,y
are independent.

## Two estimates at the real and finite places

Use the saturated product with coordinates P,q,y and boundary

    P q y = 0 or a coordinate infinite,   P+1=0,   q^b+1=0.

Small coefficient parameters are included as in ThirdReturn.
In particular the shift y^d+1 is absent. Write ρ(f)=lim log|f|/a,
so that −ρ is the real-place valuation on nonzero sequences.

First, the rate of every nonzero polynomial in P,q,y over k is
the largest rate of its monomials. To see this, expose the zeros
and poles of a nonzero f on a resolution, adding only components
E outside the old boundary. Saturation gives h(E)=ΔN¹+o(a).
Since the count omits infinity, λ_{E,∞}=o(a). The log discrepancy
for the resolution also has negligible local height. In top forms
replace a single dlog coordinate by dlog f. The original wedge of
dlog coordinates (including small independent parameters) has
additional zeros on the two shifts as a log section, but their
local costs at infinity are O(1) since P and q are large positive
integers. The ratio bound therefore gives

    ρ(z ∂f/∂z) ≤ ρ(f)        for z=P,q,y,

with the zero derivative allowed. Interpolating on the finite
monomial support with these three commuting Euler operators isolates
each term without increasing its rate. This proves the assertion,
including in the event of equal weights.

Second, every iterate δ^j x for x=r,s has denominator of log o(a).
In fact this holds for δf whenever f is a nonzero element of the
finite extension with negligible denominator. Resolve the map f
to the projective line on a finite cover. Expose all its zeros
and poles as above. Write R for the original log discrepancy and
E for the added reduced components. Locally on the old two-coordinate
base including the small parameters, use a frame θ of top log forms.
Comparing θ wedged with dlog f and with dlog y as in
[ThirdReturn](ThirdReturn.md#a-logarithmic-derivative) gives

    log⁺ |δf/f|_l ≤ λ_{R+E,l}+O_l(1)

with summable errors. Here h(R)=o(a) and h(E)=ΔN¹+o(a).
At good primes counted in ΔN¹ a new pole of f costs in total
at most log den(f)=o(a). At every other newly counted prime
the first log l of the local cost is cancelled in δf by the
zero of f. Indeed f is a morphism on this model and a new contact
lies over zero or infinity. The sum of excess costs after these
first contacts, including costs at old contacts and bad primes,
is o(a) by the height equality and local lower bounds. Adding
the original denominator of f proves the assertion. This argument
does not require negativity in dimension three.

## A series argument when the final weight is independent

Suppose v is outside ℚ+ℚu. We give details because a dense value
group alone does not justify discarding an infinite tail.

Set Γ=ℚ+ℚu+ℚv, with the usual ordering, and use the valuation −ρ.
Choose independent monomial coordinates for the lattice of P,q,y
by taking an integral basis of the kernel of the weight map and
extending it to a basis. This is possible since the quotient is
torsion free. All kernel monomials involve only P,q. Their residues
are algebraically independent over k by the maximum rule above.
Represent the zero-weight coordinates by independent constants
and the others by formal monomials T^γ with γ their valuations.
This embeds k(P,q,y) isometrically by the same rule.

Use series with exponents in Γ and coefficients in the algebraic
closure of the field generated over k by the zero-weight coordinates.
Require **finitely many** support elements below each real cutoff.
These series form a complete valued field. Multiplication is locally
finite, inversion after extracting the first term uses a geometric
series of strictly positive valuation, and Cauchy sequences stabilise
below each cutoff. The residue field is algebraically closed of
characteristic zero and the value group divisible. Consequently
the field is algebraically closed by henselianity and
[Ostrowski's defect theorem, §2.2](https://fvkuhlmann.de/COMPDEFS.pdf#page=8).
Indeed every finite extension has residue degree and ramification
index one, with a unique prolongation and no defect. To preserve
the specified valuation on k(P,q,y,r), first embed the completion
of the base by continuity. Inside the completion of the given
extension, adjoin r to that complete base. This finite extension
embeds in the series field and the embedding preserves the valuation
by uniqueness over a complete rank-one field.

On the series field let δ kill the coefficient field and multiply
T^γ by the rational coefficient of −v when γ is expressed in
(ℚ+ℚu) ⊕ ℚ(−v). This is a derivation by additivity, agrees with
y∂/∂y on the base, and thus agrees on r,s by separability.
For x=r or s, take the finite set J of multipliers occurring at
exponents γ≤0 in its series. Then

    ∏_{j∈J} (δ−j) x

is zero or has strictly positive valuation at infinity. Its
denominator has log o(a) by the finite-place estimate. A nonzero
rational sequence with such a denominator cannot have negative
rate. Thus the expression is zero. This proves finite-dimensionality
of both Euler spans even though the value group can be dense.

Finally expand at y=0 over an algebraic closure of k(P,q).
The annihilating polynomial forces finite Puiseux expansions.
Each term has negligible denominator by interpolation. The lowest
terms multiply to 1, so both belong to k and have exponent zero.
The roots of the product 1+y^d give coefficients algebraic over k
in the common fractional variable. As in ReturnSurface, taking
y-orders after clearing the fractional powers forces integral
exponents, and relative algebraic closure puts the coefficients
in k. Again r is a polynomial in y, impossible at 2.

This proves the claim on v. Since r is algebraic over k(P,q,y),
two terms of its minimal polynomial must tie at the maximum rate.
The coefficient rates lie in ℤ+ℤu+ℤv by the maximum rule. Taking
their difference and dividing by the difference in powers proves
the claim on w.

## Scope of verification

[Lean](RateReturn.lean) checks only elementary identities for a
trace comparison, annihilating a finite list of multipliers and
the affine line equation. [Output](RateReturn.log). The trace
comparison is an auxiliary check for the standard averaging argument
in an immediate extension. The proof above invokes defectlessness
directly. The arithmetic tests do not certify the geometry or the
series argument. A path with v in ℚ+ℚu remains possible under this test.
