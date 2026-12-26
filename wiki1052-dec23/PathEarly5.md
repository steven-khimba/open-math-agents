# Audit of the short route in Path4 through genus one

**Finding.** I found no substantive gap through the genus-zero and
genus-one contradictions, conditional on the rational-point inequality
and the saturation machinery in the referenced notes. The proof can
avoid the index-one test, the torus-divisor detection argument and
surface negativity. This audit does not verify the higher-genus
pluricanonical argument or the proof of the external inequality.

I checked the statement of [Theorem A, lines 239–249](https://raw.githubusercontent.com/openai/math/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L239-L249).
It allows a smooth proper integral variety, a reduced geometric
normal crossings boundary, a big bundle and a proper exceptional
set for each rational error. Use the fixed models over the rationals,
rational points, and an ample bundle. The discriminant contribution
is zero. Genericity along the ultrafilter allows each fixed error
separately. This is a check of the stated hypotheses only.

## Models and reduction to large primes

Let k and a have the meaning of [Path4](Path4.md). Rational
sequences of height O(a) form a field, and a rational root of a
fixed nonzero polynomial over k has height o(a) by clearing its
coefficients and applying the rational root bound. Therefore k
is relatively algebraically closed there.

For the last unbounded exponent the starting power has log size
comparable with a by backward propagation from the terminal prime.
Every later full power divides a uniformly bounded power of the
preceding shift, with exponent one at the end. Thus the starting
prime is odd and [SaturatedPaths (2)](SaturatedPaths.md) applies
with the fixed set {2}. This also works for ultrafilter limits by
restriction to a witnessing subsequence if necessary. After excluding
this case, every internal exponent is fixed along the ultrafilter.
All path primes have log size comparable with a, including the
terminal prime by the preceding divisibility or by x₁|P+1.

At any one step choose a finitely generated coefficient field
k₀ inside k containing all needed small coefficients. A projective
model of k₀ has ample height o(a) at the evaluated generic point,
so is saturated with empty boundary. Adjoin T with its two axes,
then expose each covering polynomial *before* adjoining the
corresponding independent prime. The axes of T cost only log 2,
and at later steps the new prime's support is already counted,
up to bad primes. Each product has the old log canonical class
pulled back. Finite extensions and resolutions preserve saturation
with the reduced inverse boundary by the log determinant comparison.
The genericity, pullback and boundary arguments use the actual
total models as in [SaturatedPaths](SaturatedPaths.md). Enlarging
the finite small coefficient list first causes no genericity
problem, since the independent coordinates are independent over k.

For the algebraic step use Y for the newest independent coordinate,
F for the older coordinate field over k, M=F(Y,x) and H the relative
algebraic closure of F in M. Then H/F is finite since M/F is
finitely generated. Y is transcendental over H. To descend any fixed
list in H, include the coefficients of their algebraic equations
over F in the choice of k₀. They then generate a finite extension
H₀ of the older coordinate field over k₀. For a curve argument
include generators and equations of the curve and finite map,
the marked subschemes, functions and divisor identities as well.
After scalar extension to H one recovers the generic smooth
geometrically integral curve, so these conditions can be imposed
before spreading out. All the descended function fields used for
the height comparisons lie in the rational sequence field.

An important distinction is that corrections supported above the
**older H₀-model** need not have height o(a). One must expose the
discarded locus in its boundary first. Path4 does this explicitly.
Only corrections pulled back from a fixed small k₀-model can be
discarded on the basis of small base height alone.

## Cancellation on the product

Suppose M=H(z) and z^m=cY with c in H*. Expose c, the polynomial
covering Y, and the finite list of nonzero coefficients and resultants
needed for the rational functions in z on the older model. The
product with z and its axes is saturated, since any prime of z
is a prime of c or of Y. Let S consist of infinity, the old product
boundary contacts and the finitely many bad primes. All nonzero
terms of the chosen polynomials are units outside S.

Keep S fixed when resolving the zeros and poles of the finitely
many functions used in differentiation. This is essential because
S itself may have log size comparable with a. On a common resolution
write R for the log discrepancy with reduced old inverse boundary
and E for the further reduced components. Then h(R)=o(a), and
h(E) equals the truncated count increment up to o(a). At every
good prime contributing to this increment the point is outside S
and the E-height covers at least the counted log prime. Therefore

    Σ_{p∈S} λ_{R+E,p}=o(a)

up to summable lower bounds. Extra coefficient bad primes of total
log o(a) cost at most this much **in the truncated count**. Their
local heights are included in S. There is no assumption that
the individual local heights at bad primes are bounded.

Take δ=z∂/∂z fixing H₀. For a nonzero function g with δg≠0 the
ratio of the two top log forms in Path4 has pole divisor bounded
by R+E. Comparing the two sections on the resolution therefore
gives Σ_{p∈S} log⁺|δg/g|_p=o(a). This calculation is local on
the older model, whose frame cancels in the ratio. If B has n
distinct nonzero terms u_i=b_i z^{e_i}, the vectors
B,δB,…,δ^{n−1}B are obtained from the u_i by the invertible
Vandermonde matrix (e_i^j), with e_i distinct integers.
For multiple terms the derivatives in this list are nonzero by
transcendence. For a single term no derivative is needed.
Successive ratios telescope, and inversion of the fixed rational
matrix costs O(1) over all places. Thus

    Σ_{p∈S} log(max_i |u_i|_p / |B|_p)=o(a).

The negative part costs at most log n, since it vanishes at every
finite place. Outside S every u_i is a unit. By the product formula
the log numerator of B outside S equals the projective height of
the list (u_i), up to o(a). With at least two terms this is bounded
below by the height of any ratio of distinct terms. Such a ratio
cannot be in k, as z is transcendental over H. Its height therefore
has positive normalised ultralimit.

## Recovery of the prime

Write x and f(Y)/x separately as quotients of coprime polynomials
over H in z. Both values have denominator height o(a). For the
second this follows by cancelling x against the numerator of f(Y)
before taking the quotient. A nonzero resultant exposed on the
older model rules out simultaneous numerator and denominator zeros
outside S. Hence the previous paragraph forces each denominator
polynomial to be a monomial. The two factors are Laurent polynomials.

The same cancellation estimate bounds the denominator cost of each
term by that of its Laurent polynomial plus o(a), using the positive
part of the local cancellation sum. The two lowest terms multiply
to f(0) in k*. They therefore have small numerator costs as well,
and each belongs to k*. Since z is transcendental over H their
exponents are zero. With t^m=Y, substitute z=c^{1/m}t in an
algebraic closure of H(t). The two polynomials in t have product
f(t^m) and nonzero constant terms in k. Factoring that product
over an algebraic closure of k shows both polynomials have coefficients
algebraic over k. For a nonzero term u=b t^i, the term itself is
in the rational sequence field because it is an original Laurent
term in z. Thus b^m=u^m/Y^i is in that field and algebraic over k,
hence in k*. At the moving prime Y its valuation is exactly zero
along the ultrafilter since log Y is comparable with a. This forces
m|i, and b=u/Y^(i/m) lies in k. Hence x is in k[Y].

The torus description used here also follows directly by
Riemann–Hurwitz. A geometrically integral smooth curve over H
unramified off zero and infinity in the Y-line has genus zero and
exactly one geometric point over each of zero and infinity.
Both points are H-rational by uniqueness. A coordinate with those
points as zero and pole gives z^m=cY. No Galois hypothesis is needed.

## The T-line and the induction

With no independent odd coordinate, take H=k, Y=T for the
geometric step only. Every effective nonzero discrepancy divisor
on the generic curve has positive normalised height. Indeed some
multiple minus the pole divisor of T has a section by Riemann–Roch.
The vertical corrections here are over the small coefficient base,
so that this would contradict height o(a). Thus the cover is
unramified off the axes. With z^m=cT the ratio of z to
2^floor(a/(Nm)) has m-th power in k and therefore lies in k.
This gives a subdivision T′=2^floor(a/(Nm)).

There is an elementary alternative to the rational-prime argument
on that subdivision. Write either x or its complementary factor as
A(T′)/B(T′) with coprime polynomials over k. Both rational values
have small denominator height. Clearing the small coefficients,
a nonconstant B would have numerator log size comparable with a
by leading-term dominance at the growing integer T′, whereas its
gcd with A costs o(a) by a polynomial Bézout identity. Thus both
factors are polynomials over k in T′. This avoids any requirement
to treat T′ as a prime in the last valuation step.

The recovered prime polynomial divides the preceding shift,
whatever the newest coordinate. In the T case substitute the
positive monomial giving the old T in the refined T′. The shift
has no zero on the nonnegative axis and the prime polynomial is
positive at the evaluated point, so it is positive on that axis.
This assertion is preserved at the next shift 1+x^e. A new
transcendental coordinate has residue at 2 transcendental over
the older residues by the single-boundary-component argument of
SaturatedPaths. A nonconstant polynomial in the newest such
coordinate still has transcendental residue. In the T case
the residue is the positive small constant term. Neither can
equal −1. The endpoint reasoning uses the positive valuation
of x_L+1, not merely its parity.

## Horizontal ramification in genus zero or one

Assume a branch away from the axes. On the smooth generic curve
write A for the reduced inverse axes and B for the ramification
divisor away from A. For u with divisor supported on A∪supp B
choose the older boundary to include the discarded base locus
as above. In the resolved generically finite total model the
horizontal ramification components have positive log discrepancy
R, and components over the discarded locus are in the boundary.
On resolving further the discrepancy is the pullback of R plus
an effective term. Hence every new component of div(u) outside
the old inverse boundary still belongs to the support of the new
discrepancy. Its reduced union E satisfies E≤R on this final model.

Comparing the wedge with dlog u to that with dlog Y bounds the
poles of δu/u by R+E, now for δ=Y∂/∂Y fixing H. This time the
**whole** height is o(a), so δu/u is in k. If δu=0 directly then
u∈H. Otherwise write n=[M:H(Y)] and take the norm. The identity
δ log Norm(u)=n δu/u follows by separability. The Laurent leading
term at Y=0 makes the constant on the right an integer j. Therefore
u^n/Y^j is annihilated by δ and lies in H, since the constants of
the one-variable function field are precisely H. No principal
divisor supported on A∪supp B can then involve B.

In genus zero, for H-closed points Q in B and W in A, the divisor
(deg W)Q−(deg Q)W is defined over H and is principal by
Riemann–Roch in degree zero. In genus one a nonzero H-regular
differential ω has no zeros. At a point over an axis the leading
term of dY/Y is ±e dt/t for a local parameter t, with e nonzero
in characteristic zero. At a point off the axes its order is e−1.
Hence the divisor of (dY/Y)/ω is B−A. Both contradictions apply
without any splitting hypothesis on the points of the curve.

This leaves only the separate genus-at-least-two step for the
short route. The argument here is an audit on paper.
