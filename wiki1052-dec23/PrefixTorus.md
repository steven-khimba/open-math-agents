# Algebraic elements with small denominator radical

This supplies the geometric input to [the prefix argument](PrefixPaths.md).
Use the rational-point case of [OpenAI, Theorem A, lines 238–249](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L249)
and the [generic-sequence convention](VojtaTwoSteps.md#working-with-generic-sequences).
The external statement was checked against the source. Its proof
has not been rebuilt here.

Fix H→∞ and a nonprincipal ultrafilter. Write L for rational sequences
of height O(H), k for those of height o(H). The height of a rational
is the binary log of the larger absolute entry in a reduced fraction.
Let U be the multiplicative group of nonzero elements of L for which
the sum of log primes in the numerator or denominator is o(H).
It contains k*. Define ρ(x) = lim log₂|x|/H along the ultrafilter,
with ρ(0)=−∞. The rate vanishes on k*.

1. If C∈L is transcendental over k(U) and 0≠F∈k(U), then
   −ρ(C/F−1) ≤ lim 2h(C)/H, independently of F.
2. If C∈L is algebraic over k(U) and the reduced denominator
   of C has log radical o(H), then C is a finite sum of members of U.
3. If a finite sum of members of U has rate below b, then the
   terms of each rate ≥b sum to zero separately.

## Heights on fixed models

On a smooth projective model of any fixed finitely generated sequence
field over Q, the points are generic along the ultrafilter. A fixed
ample height is O(H) by rational expressions, so Theorem A for all
fixed positive errors gives

    h(K+D) ≤ N¹(D)+o(H)                                              (1)

for every fixed reduced normal crossings boundary. Rational points
have zero logarithmic root discriminant. Resolve all maps and
divisors when needed. The count on a reduced union of zeros and
poles is at most the sum of log primes in the supports of the
corresponding coordinates plus O(1), by properness and spreading
out away from finitely many primes. Effective divisor heights have
local lower bounds with summable errors. Ratios of two nonzero
sections of one line bundle have height bounded above by its
height plus O(1), by the section norm inequality.

For any finite list of small parameters take a transcendence
basis s over Q of their generated field. They cost o(H) in height.
Include coefficients of witnessing polynomial relations, preserving
transcendence degrees by keeping an independent subset over k.

## 1. Approximation by a rational function

Take a finite tuple from U generating F over small coefficients
and a transcendence basis u from this tuple over k. Include the
small coefficients needed for dependence of the remaining entries.
On the resulting field with C adjoined use as log boundary the
zeros and poles of s,u,C and the **zeros only** of f−1, where f=C/F.

Write Ω for the wedge of dlog s and dlog u. The two forms

    Ω ∧ dlog C,          (f/(f−1)) Ω ∧ dlog C

are nonzero top log forms. Indeed Ω∧dlog F=0 by algebraicity,
so the second is Ω∧dlog(f−1). At a pole of f−1 outside the old
boundary it is regular by the expression using f/(f−1).
Checking codimension one suffices on the smooth resolved model.
The first is nonzero by independence. Consequently
h(f−1)=h(f/(f−1))+O(1) ≤ h(K+D)+O(1).

The old count is at most 2h(C)+o(H). For |f−1|<1 the new
count is at most the log of the absolute reduced numerator of f−1,
namely h(f−1)+log₂|f−1|. Inserting these in (1) proves fact 1.
For nonnegative rate the claim is immediate.

## 2. Finite covers of the torus

Take a transcendence basis u from a finite tuple in U over which
C is algebraic over k. The empty basis case follows from relative
algebraic closure of k in L by the rational root bound. Otherwise
normalise the split torus in k(u,C) over k(u). This gives a finite
surjective map. The source is geometrically integral by relative
algebraic closure and characteristic zero.

We claim its geometric logarithmic Kodaira dimension is zero.
Take a smooth compactification of a resolution, with boundary
the reduced complement of the preimage of the open torus, resolving
to normal crossings. The pullback of the invariant top logarithmic
form gives a nonzero section of the log canonical bundle. If the
log Kodaira dimension were positive, two sections of the same
positive tensor power would have nonconstant ratio. One may work
over k since spaces of sections commute with field extension.

Descend the model, its morphism to the compactified torus, its
boundary and these sections to a finitely generated F⊂k over Q.
Use a smooth projective model S of F and a smooth projective total
model over S with the above generic fibre and reduced boundary D
from the zeros and poles of the coordinates u. Resolve after
spreading out, preserving the smooth normal crossings generic fibre.
On that fibre the absolute K+D restricts to the log canonical
bundle up to a constant one-dimensional factor. The sections extend
after adding the pullback of a fixed effective divisor on S covering
their vertical poles. Its height costs o(H), since all base
coordinates have height o(H). But N¹(D)=o(H), so (1) makes
the ratio have height o(H). It would then be in k, contradicting
nonconstancy on the geometric generic fibre.

By [Kawamata's finite-cover theorem, proved in Fujino, Theorem 9.3](https://www.math.kyoto-u.ac.jp/~fujino/quasi-albanese.pdf#page=34),
the normalisation is finite étale over the torus. This uses the
surjective case of log Kodaira dimension zero. The complex theorem
applies after descending to finitely many coefficients and
embedding their algebraic closure in the complex numbers. Étaleness
and dimensions of spaces of plurilogarithmic sections can be checked
after extension to the algebraic closure.

Over an algebraic closure a connected finite étale cover of a
split torus is again a torus, with the map given by monomials up
to translation. Indeed over the complex numbers the finite-index
subgroup of the fundamental group ℤ^r gives the integer matrix of
a covering torus, and the isomorphism of finite covers is algebraic
by Riemann existence. The isomorphism descends to an algebraically
closed field of definition by specialising finitely many coefficients
of the maps and their inverses. The coordinate units modulo constants
on the cover form a lattice containing the pullbacks of the u
characters with finite index. Galois acts trivially on this lattice
since it fixes that sublattice. Each basis unit descends up to a
scalar by Hilbert 90, applied to the scalar ratios of its conjugates.
We thus have coordinates t over k, with coordinate ring
k[t₁^±1,…,t_r^±1] by base change. Each t_j has a fixed positive
power equal to a monomial in u times a member of k*, so evaluates
to a member of U.

### No poles in the open torus

Suppose an irreducible Laurent polynomial g defines an interior
pole of C. Use a smooth projective toric refinement of the normal
fan of the Newton polytope of g, also refining the fan of the
product of lines. On this model the closure G of the pole contains
no toric stratum since on each orbit the face polynomial is nonzero.
Its line bundle is generated by the monomials of the polytope,
so its height dominates the height of a nonconstant ratio of
two of them, which is ≫ H by algebraic independence. These
assertions follow on each chart by dividing by a vertex monomial
minimising all orders on that chart. For a lower dimensional
polytope take the common refinement with the product fan before
smoothing.

Resolve C, G and the toric boundary. Include the strict transform
E of G and the reduced inverse toric boundary. The log canonical
bundle is then represented by R+E where R is the effective log
discrepancy for the old toric boundary. Every exceptional component
over G has positive coefficient in R. Indeed at its generic image of
codimension c≥2, at most c−1 toric boundary components meet,
since the image is not a stratum. In smooth local coordinates
pulling back the volume form costs order at least the sum of the
orders of c transverse parameters minus one, by taking the
determinant of differentials. Adding the reduced inverse boundary
and subtracting the pulled back boundary gives positive order
when the centre is in the boundary. Away from the boundary
the ordinary discrepancy is at least c−1≥1. Thus the pullback
of G is bounded by a fixed multiple of R+E.

On a total model as above the generic divisor comparisons incur
only vertical errors of height o(H). The count for the enlarged
boundary is o(H) since the t_j belong to U and the reduced
denominator of C has log radical o(H). This contradicts (1).
Hence C has no such pole and is a Laurent polynomial in t.
Its nonzero terms evaluate to members of U, proving fact 2.

## 3. Separating rates

For a fixed finite set of members of U one can take a basis of
the subgroup they generate modulo k*. This is free abelian since
h(x^n)=|n|h(x). The representatives t_j are algebraically
independent over k. On any minimal dependent sublist compare the
wedge of dlog of the independent entries with the wedge replacing
one by the last entry, appending dlog s to both. The log count
is o(H), so every logarithmic partial derivative of the last entry
with respect to the earlier ones belongs to k by (1). Such constants
are rational by taking the norm to the rational function field and
the order at zero in each coordinate. Clearing denominators leaves
a monomial with all partial derivatives zero. It is algebraic over
k, hence belongs to k, a contradiction. See [the differential calculation](VojtaTwoSteps.md#comparing-logarithmic-forms).

For any nonzero Laurent polynomial G in this basis with coefficients
in k, write ∂_j=t_j ∂/∂t_j. We claim

    |∂_j G / G| ≤ 2^o(H)                                             (2)

at the real place. Use a resolved model of the coordinates s,t
and the small coefficients, with old boundary D the zeros and poles
of s,t. Set ω=∧dlog s∧dlog t. It is a nonzero log section. Its
zero divisor Z as a section of K+D has height o(H) by (1).
Add the new components E of the divisor of G, including poles,
resolving everything beforehand. The count increment is at most
h(E)−λ_{E,∞}+O(1) since the archimedean place is omitted.
Hence (1) gives λ_{E,∞}=o(H). Also λ_{Z,∞}=o(H). Replacing
dlog t_j by dlog G yields a log section for D+E whose ratio to
ω is ∂_j G/G. At infinity the denominator section in that bundle
has zero divisor Z+E, so the local section bound proves (2).
All constants are for the fixed polynomials and models involved.

Apply (2) successively to a Laurent polynomial and its nonzero
Euler derivatives. Each individual term is obtained by a fixed
rational linear combination of iterated Euler derivatives, by
interpolating on the finite list of distinct exponent vectors.
Thus no term has higher rate than the evaluated polynomial.
Collecting equal monomials first only combines terms of the
same rate, because nonzero coefficients belong to k*. This proves
fact 3, including exact zero by algebraic independence.

## 4. Each collected Laurent term has bounded height

A useful stronger conclusion for fact 2 is that one can choose its
finite representation with

    h(c_i) ≤ h(C)+o(H)                                                (3)

for **every** term c_i. Write C as the Laurent polynomial from
fact 2, collecting identical monomials first. Take the varying set
S of all finite primes supporting the coordinates t and the nonzero
coefficients of this polynomial. Its log sum is o(H).

The same proof of (2) bounds the sum over S and infinity of the
positive parts of log|∂_j G/G|_v by o(H). Indeed the new count is
bounded above by

    h(E) − ∑_{v∈S∪{∞}} λ_{E,v} + ∑_{p∈S} log p + O(1).

The first sum of local heights is then o(H), as is the corresponding
sum for Z. The local bounds for the ratio of sections have summable
constants. Iterate this estimate on the fixed finite list of Euler
derivatives needed for interpolation. By the ultrametric inequality
and the ordinary triangle inequality at infinity,

    ∑_{v∈S∪{∞}} log⁺ |c_i/C|_v = o(H).

Fixed rational interpolation coefficients cost O(1). Since each
term c_i is supported on S at finite places, summing log⁺|c_i|_v
over these places and infinity gives its entire height. This
proves (3), and in particular ρ(c_i)≥−lim h(C)/H.
