# The valuations of a finite-rank backwards path

**Conditional written deductions.** Use the rational-point truncated
Vojta inequality and the height and discrepancy conventions in
[SaturatedPaths](SaturatedPaths.md), with the backwards path of
[Path5](Path5.md). These geometric inputs require independent
review. Logarithms are binary.

Take q₀ ← q₁ ← ⋯ as in Path5. Let F = k(q₀,q₁,…) have finite
transcendence degree r over the small field k. Thus r ≥ 2 under
the hypotheses of Path5. Write b_i = lim log q_i/a > 0, b_i → 0
and c = lim ν₂(q₀+1)/a > 0. Put v = lim ν₂/a. All limits of
sequences here use the fixed ultrafilter. On F the moving order
w_p = ν_p for p = q_i is an integer valuation, trivial on k,
with w_p(p) = 1. Indeed any fixed rational expression of height
O(a) has bounded order there. Write b_p = b_i.

**The finite-rank case imposes different restrictions at the
binary and odd places.**

* At 2 the value group on F has arbitrarily small positive values.
  In particular one cannot have a discrete valuation on one full
  rank finite prefix with bounded ramification in all later prefixes.
* At every fixed p = q_i, every basis B of path primes with
  β(B) = ∑_{x∈B} b_x < b_p gives a divisorial valuation already
  on the open coordinate torus. It has index one all the way up
  to F. Its residue field there has transcendence degree r−1.
  Any fixed finite list of such p works simultaneously on **every**
  sufficiently late basis.
* There is a single weighted bound on the failures of this
  behaviour for an arbitrary basis. It charges the full
  differential vanishing, including ramification and contracted
  centres. In particular for every coordinate basis B containing
  the terminal, the allowed sum is at most β(B)−c.

These facts impose no bound on the degree of the branch equations.
In fact their degrees must grow at every fixed moving prime on late
bases. The argument does not eliminate every finite rank.

## Discreteness at 2 cannot persist

The [small-slack calculation of RamificationDepth](RamificationDepth.md#a-local-estimate-with-a-positive-initial-cost)
applies with finitely many small coefficients inserted. Start at q_N
and follow the chain down to q₀. Expose q₀+1. The sum of the
remaining slack and the normalised local height at 2 of the reduced
boundary is at most b_N. At least one component at the centre
has a local equation with strictly positive v, since v(q₀+1) = c.
Thus some element of F has value in (0,b_N]. This direction of
the argument needs no path coming from 2.

Suppose a fixed full-rank prefix L has v(L*) = γℤ, γ > 0.
The restriction to any finite extension E/L in F has value group
(γ/e)ℤ, with e its index over L. Indeed the cosets give linearly
independent representatives over L by the strict-minimum rule
for valuations. In particular e ≤ [E:L]. For every sufficiently
large N the field k(q₀,…,q_N) has index at least γ/b_N, by the
preceding calculation on that very prefix. Consequently both the
index and the degree grow without bound. If the restriction to L
is nondiscrete, this argument gives no index growth.

## The local calculation at a moving prime

For a coordinate basis T write Z_T for the product of its projective
lines over k. Begin with just 0 and ∞ on each line. Include small
coefficient parameters first on the total models as in
[Path4](Path4.md). The normalised slack is at most β(T).
At a fixed moving prime p outside T the reduction of T lies in the
open torus. Any finite list of nonzero small coefficients consists
of p-units, so the coefficient base has generic centre in the
normalised valuation calculation.

Suppose b_p > β(T). If the centre on the torus had codimension
s ≥ 2, blowing up its smooth generic locus would give an exceptional
component of log discrepancy s−1. Its local cost at p is at least
b_p because the orders are integers, contradicting the slack bound.
One may resolve away from that locus. The calculation descends to
a finite coefficient list by using equations of the centre, its
smooth open and the relevant nonvanishing minors, as in the
[summed blowup calculation](VojtaTwoSteps.md). Equivalently, two
coprime polynomials both vanishing at the reduction already give
such a codimension-two obstruction. The centre cannot be generic
either. Since F/k(T) is algebraic, triviality on k(T) would force
triviality on F by the unique-minimum argument in a polynomial
relation. Thus the centre is a prime divisor.

On the normalisation in any finite intermediate field E containing
p, every centre over that generic divisor still has codimension
one. Resolve without changing the regular codimension-one locus.
If the index there were e > 1, the ordinary differential determinant
would have order e−1 in residue characteristic zero. The old
boundary misses the centre, so this is also log discrepancy. Its
local cost would again exceed β(T). Thus the extension has index
one, and the order on k(T) has image ℤ since w_p(p) = 1 in E.
All finite intermediate fields are covered by first adjoining p.
Their residue fields are algebraic over the residue field of the
divisor, giving the assertion over F.

In particular the unique irreducible equation G over k of the
reduction on the torus, cleared of coordinate factors, satisfies

    w_p(G(T)) = 1,       ∑_{x∈T} deg_x(G) b_x ≥ b_p.                (1)

The first statement uses index one. The second follows by clearing
small denominators and bounding the numerator of the nonzero
evaluation at the prime coordinates. Thus for fixed p, the
maximum partial degree tends to infinity on late bases.

## Differential vanishing for arbitrary bases

Fix p and choose any late basis T with β(T) < b_p. Such bases exist
by Path5. Work with relative differentials over k. For a nonzero
r-fold form ω on F set

    j_p(ω) = w_p(ω / ∧_{t∈T} dlog t).

This definition is independent of T. In a common finite cover
containing p and two such bases the moving valuation has a
divisorial centre on the normalisations over either torus. It is
unramified at both, so both forms are regular generators of the
top differential lattice at the same discrete valuation ring.
The residue extensions there are separable. The two local rings
agree since they are discrete valuation rings of the same field
with the same valuation. This also justifies computing j_p after
any larger finite extension in F.

For an arbitrary basis B put

    J_p(B) = j_p(∧_{x∈B} dx).

All these numbers are nonnegative integers because the coordinates
are integral at p. In the discrete valuation ring their differentials
are regular. More precisely, if the restriction to k(B) has index
e_p in ℤ and its centre on the affine B-space has codimension s_p,
then

    J_p(B) ≥ s_p e_p − 1.                                            (2)

Indeed near the generic point of the centre take s_p regular
parameters in its ideal and supplement them by lifts of a
separating transcendence basis of the residue field. Their wedge
is a unit times the coordinate wedge by smoothness and separability.
Each parameter upstairs has order ≥ e_p. In the wedge of their
differentials at most one term using the uniformiser differential
can occur, losing at most one from the sum of orders. This proves
(2). For a divisorial centre equality holds with s_p = 1 by the
ordinary ramification formula. At a prime p belonging to B its
own axis is allowed in this affine-space formulation.

For every basis B the following simultaneous inequality holds.

    ∑_{p on the path} b_p J_p(B) + c [q₀ ∈ B] ≤ β(B).                (3)

To prove it, fix finitely many p first. Choose T arbitrarily late
with β(T) less than every one of these b_p. Work in a common finite
extension of k(B) inside F containing T and the selected primes.
Take a smooth projective resolution X over the product of the
B-lines also dominating the normalisation over the T-product.
Each selected valuation is divisorial on X since it is divisorial
on that normalisation.

On the B-product use **only the sections at infinity** as boundary.
The corresponding log canonical height has rate −β(B), and the
truncated count costs zero on this scale by integrality. Write D
for the reduced inverse boundary and R for the log discrepancy on
X. At each selected moving prime the centre lies outside D, so the
coefficient of R along its divisor is exactly J_p(B). The order
of a uniformiser there is one for w_p. Thus the sum of these local
costs in the height of R is ∑ b_p J_p(B). All calculations descend
to fixed total models. One includes the finitely many small
coefficients of the function fields and the divisorial centres
first, then works over a smooth projective model of their field.
The valuation of every nonzero small parameter is zero at each
of these moving primes. Equivalently one can take the smooth
generic loci of the centres when descending the comparison of
top forms. Vertical height corrections cost o(a).

If q₀ belongs to B also resolve q₀+1 and let E be the reduced
zero divisor of q₀+1 outside D, preserving the old D and R
convention on this final resolution. Near the centre at 2 there
are no poles, since all coordinates are integers. There

    R + E ≥ div₀(q₀+1).

Indeed the map to the product with the extra smooth mark q₀ = −1
has effective log discrepancy. Its difference from R is E minus
the full inverse image of that mark, away from D. In particular
the local cost at 2 of R+E is at least c after normalisation.
If q₀ is absent take E empty.

Write Δ for the normalised increment in truncated count on adding
E. The normalised height of R+E is bounded above by β(B)+Δ by
Vojta. The local costs of E at the newly counted finite places
pay for Δ even after omitting 2, which costs o(a) in that count.
The local costs of R at the selected odd primes are separate,
including when a prime also meets E. Adding the cost of R+E at 2
therefore gives (3) on the finite list, by the lower bounds for
all other local heights. Taking the supremum proves (3).

For example if p is itself in B and d members of B supply p, then
the centre lies on p = 0 and d distinct coordinate conditions
x^{e_x}+1 = 0. Hence J_p(B) ≥ d. If p is outside B the same
argument gives J_p(B) ≥ d−1 for d ≥ 1. These reproduce the
ordinary overlap costs. Formula (3) also charges all further
contraction or ramification, even at primes that are not common
targets of the basis.

## Simultaneous reduction of all late Jacobian ratios

Assume now ∑ b_i < ∞ as in bounded radical. Put τ_N = ∑_{i≥N} b_i.
Fix p and take N past its index with τ_N < b_p. Every infinite
subset of this tail has residues of transcendence degree exactly
r−1 over k at p. Indeed by Path5 the subset contains a basis,
and that basis already has residue rank r−1. The entire residue
field has that rank by the index-one argument.

There is also a bounded-degree lifting statement for **all** the
logarithmic Jacobian ratios, independently of how many late
coordinates enter. Fix any basis T from this tail. For ordered
r-tuples I of distinct tail coordinates put

    z_I = (∧_{x∈I} dlog x) / (∧_{t∈T} dlog t),

allowing zero. Each nonzero z_I is a p-unit by the index-one
calculation. For any polynomial G over k in finitely many of the
z_I, of total degree d with d τ_N < b_p, we have

    G(reductions of z_I at p) = 0    ⇒    G(z_I) = 0.                 (4)

Indeed include the union of all participating coordinates and T
in a finite field over k(T). Resolve with boundary containing
the reduced union of their zeros and poles. Include the small
coefficient parameters first on the total model, wedging all
the indicated forms with the same log differentials of a
transcendence basis of these parameters. The resulting top log
forms are simultaneous sections of the same bundle. Its normalised
height is at most τ_N by the truncated count on that union, as in
[the comparison of log forms](VojtaTwoSteps.md#comparing-logarithmic-forms).
Thus the **joint** projective height rate of the z_I together with
1 = z_T is at most τ_N. Evaluating G costs at most d τ_N in
normalised height, since the finite coefficient list lies in k.
If the value were nonzero but vanished in reduction, its numerator
would cost at least b_p. This proves (4).

For example take any finite collection of subsets of tail primes.
The intersection of the subspaces spanned by their logarithmic
differentials has the same dimension before and after reduction
of the differential coordinates at p, provided N is sufficiently
large depending only on r and p. Here the reduction is in the
r-dimensional cotangent space over the residue field, **before**
passing to differentials of the residue field itself. Indeed
represent each differential in the dlog T frame. Its entries
are signed z_I by Cramer's rule. The annihilator of each span
has a generating matrix of signed minors of size at most r, by
choosing independent rows and pivot columns and clearing a common
minor in Gaussian elimination. That same choice works in
reduction by (4). The rank of the stack of these matrices
determines the intersection dimension. Its minors use total
degree at most r² in the z_I, so r² τ_N < b_p suffices even for
arbitrarily many spans. In particular any common conormal line
in the reduced spans forces a nonzero common intersection in
characteristic zero. This last assertion concerns dimensions,
without identifying a particular lift of the line.

The 2-adic group may become nondiscrete while the individual odd
orders remain discrete. Neither (1) nor (3) presently bounds the
complexity of all intervening finite covers. The general
finite-rank contradiction is open in this argument.
