# Excluding large binary returns at every fixed depth

**Conditional written deduction.** Use the rational-point case of
[the truncated Vojta inequality, Theorem A](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L249)
with the geometric height arguments of [SaturatedPaths](SaturatedPaths.md)
and [ReturnSurface](ReturnSurface.md#a-height-convention-over-a-small-coefficient-field).
The last step uses [Kovács and Patakfalvi, Corollaries 6.19 and 8.3](https://sites.math.washington.edu/~kovacs/current/papers/Kovacs_Patakfalvi__Projectivity.pdf).
This argument does not independently verify the external proofs.
[Early-step review](PathEarly5.md) and [norm comparison review](PathAudit5.md)
checked the written reductions, subject to the external inputs.
These checks do not constitute formal verification.

Fix a path length L and constants C, ε > 0. Take a sequence with
a → ∞, P = 2^a, and distinct odd primes x₁,…,x_L satisfying

    x₁ | P+1,    x_{i+1} | x_i^{e_i}+1,    e_i log x_i ≤ Ca  (i<L),
    ν₂(x_L+1) ≥ εa.                                                  (1)

All logs are binary. There are no hypotheses on the other suppliers
to a vertex, the number of its children or their sizes.

In the field of rational sequences of height O(a) along any
nonprincipal ultrafilter, write k for the subfield of height o(a).
Put E_i = k(P,x₁,…,x_i), E₀ = k(P).

**Conclusion.** No sequence (1) exists under these inputs. Every
fixed-length path with the indicated internal height bounds has
ν₂(x_L+1) = o(a), uniformly, with no bound on the number of paths.
This does not control the sum over a growing list of such returns.

### Short route through the proof

The Galois and mixed-ramification tests below give independent
necessary conditions. The main contradiction can bypass them.

1. Use the reduction to large primes and the saturated product
   construction at the start of the next two sections. Follow
   the induction in [Completing the path argument](#completing-the-path-argument).
   For the short route, test an algebraic step directly, before
   any attempt to put the prime in a refinement.
2. With no independent odd coordinate yet, the T-line curve
   argument at the start of [the horizontal argument](#the-mixed-divisor-must-involve-the-newest-prime)
   and the étale torus classification give a subdivision of T.
   The rational-prime argument then applies. Alternatively, on
   the subdivided line each of the two factors has no finite pole
   away from zero by the marked polynomial counts. The lowest
   terms have negligible denominator by [cancellation](#cancellation-over-the-older-field)
   with older field k and coordinate T. They multiply to a
   small constant, hence have exponent zero.
3. Otherwise let Y be the newest independent coordinate and
   form the generic curve over the relative constant field H
   as in the horizontal argument, even when there is just one
   independent odd prime. If unramified away from 0 and ∞, use
   [cancellation](#cancellation-over-the-older-field) and the
   Laurent factor argument directly to obtain x ∈ k[Y]. The
   case of ramification away from these points is excluded by
   [the divisor argument](#the-generic-curve-has-genus-at-least-two)
   in genera zero and one and by [the relative differential](#excluding-genus-at-least-two-by-a-relative-pluricanonical-form)
   in higher genus. Neither exclusion needs the index-one test
   or the surface negativity lemma.
4. Thus every algebraic step stays polynomial after subdivision,
   and the terminal residue in the path induction gives the
   contradiction.

**Intermediate obstruction.** We first show that in a hypothetical
sequence some x_i is algebraic over E_{i−1} and cannot belong
to any finite tower over E_{i−1} *inside the sequence field* whose
successive steps are Galois or adjunctions of roots of elements.
In particular at least one algebraic step has degree ≥ 3 and is
nonnormal. The restriction on the ambient field matters. There is
no claim about abstract solvability by radicals in an algebraic
closure.

More precisely, stop at the first algebraic step which cannot be
put in the rational fields obtained below by subdividing the
exponent of 2. At every further subdivision the cover adjoining
this prime has **a torus divisor with both an index-one branch and
a branch of index greater than one**. There are at least two
independent odd prime coordinates before this step. The mixed
divisor can be chosen to depend on the newest one. Over the older
field, after taking the relative constant field, the smooth
projective curve in the newest coordinate and the offending prime
must have **genus at least two**.
For L = 3, under the hypotheses
of [RateReturn](RateReturn.md), the first two primes are independent
over k(P), so this restriction applies to the terminal prime itself.

## Reduction to large primes

We use limits along the ultrafilter throughout. Each internal
exponent is fixed or tends to infinity. If any tends to infinity,
take the last such i. Starting from log x_L ≥ εa − O(1), the
divisibilities and the fixed later exponents give
H = e_i log x_i comparable with a. Start at x_i^{e_i} and follow
the remaining full powers, taking just x_L at the end. Each divides
a bounded power of the preceding shift. Apply
[SaturatedPaths, equation (2)](SaturatedPaths.md) with S = {2}.
It gives ν₂(x_L+1) = o(a), impossible. Thus all internal exponents
are fixed and all log x_i are comparable with a by the same
backwards estimate. The rational root bound makes k relatively
algebraically closed in the sequence field.

## Detecting every divisor on the torus

Write T = 2^floor(a/N) for a fixed positive integer N. Thus
P = c T^N with c a fixed positive power of 2, possibly 1, on
the chosen ultrafilter. Consider algebraically independent
coordinates T,Y₁,…,Y_s over k, with the Y_j distinct odd primes
of log comparable with a. Suppose each Y_j divides the numerator
of a nonzero polynomial in one earlier coordinate with coefficients
in k and nonzero constant term. Set

    F_N = k(T,Y₁,…,Y_s).

Divisibility and valuation assertions about rational sequences are
understood index by index on a set belonging to the ultrafilter.
Replacing N by a fixed multiple N' preserves these assumptions,
since T is a positive constant times the corresponding power of T'.

Use the product of projective lines with 0 and ∞ marked on each
line, and mark the reduced zeros of the preceding polynomials.
We may add any fixed further univariate marks with nonzero constant
term. This is a saturated product. Indeed, the axes cancel the
canonical class and each distinct irreducible non-axis mark of
degree d on a coordinate Z contributes d log Z + o(a). Its
truncated count is at most that much by clearing denominators.
The axes add only o(a) to the union count because 2 costs one bit
and each Y_j is already covered. The reverse bound follows from
Vojta. Consequently each non-axis mark has negligible repeated
part in its evaluated numerator and distinct non-axis marks have
common prime support of total log o(a). This last assertion does
not include overlaps with the axes.

For precision, all the fixed data used at any one time descend to
a finitely generated coefficient field over the rationals inside k.
Use the total models in [ReturnSurface](ReturnSurface.md#a-height-convention-over-a-small-coefficient-field).
The base heights and vertical corrections are o(a). Bad reductions
of any fixed open conditions on the coefficient base have total
log o(a) by clearing finitely many nonzero small parameters.
One can start the induction in [SaturatedPaths](SaturatedPaths.md)
with this base, whose canonical height is o(a), then the T-line
and successive covered Y-lines. In particular we use three facts.

* For any moving set S of total log o(a) avoiding 2 and f ∈ F_N*
  we have ∑_{p∈S} |ν_p(f)| log p = o(a). The starting boundary
  has negligible local cost there, and exposing the old polynomials
  before adding each covered line preserves this property.
* At the valuation lim ν₂/a the residues of the Y_j are algebraically
  independent over k. The centre starts at the generic point of
  T = 0 and remains generic on its product with each added line
  by the single-component blowup argument of SaturatedPaths.
* Outside 2 and the Y_j, reductions to a fixed closed subset of
  codimension at least two in the torus cost o(a) in total log
  support. Indeed intersections of two different non-axis marks
  already cost o(a). Elsewhere blow up a smooth dense stratum of
  the subset where it meets at most one mark, stratifying so that
  it lies inside that mark or avoids it. In codimension r ≥ 2
  the exceptional coefficient of the logarithmic discrepancy with
  reduced inverse boundary is r−1 in either case. Resolution can
  preserve this open calculation. The discrepancy has height o(a)
  by saturation, so these reductions cost o(a). Repeat on the
  proper closed remainder. This is the summed blowup argument
  of [VojtaTwoSteps](VojtaTwoSteps.md).

Let D be any irreducible divisor of the open torus, with equation
g an irreducible polynomial over k without coordinate factors.
At primes outside 2 and the Y_j, **a total log comparable with a**
comes from primes where ν_p(g) = 1 and the reduction lies in any
prescribed dense open of D. Moreover all the other positive
valuations there together have weighted sum o(a).

To prove this, the evaluated g has denominator of log o(a) and
height comparable with a, since a nonconstant polynomial in these
coordinates cannot evaluate in k. Its normalised 2-order is zero
by the residue assertion and g(0,Y) nonzero. Its orders at Y_j
are bounded integers, hence fixed along the ultrafilter. If the
remaining numerator cost were o(a), we would have
g = c' ∏ Y_j^{b_j} with c' ∈ k*, contrary to independence.
We can discard reductions outside the prescribed open inside D
by the codimension-two assertion and the small-set estimate,
including any bad coefficient primes. For a marked divisor the
simplicity assertion follows from the count above. Otherwise
shrink to the smooth locus away from the boundary, resolve the
union preserving this open, and add the new reduced components B.
By [boundary enlargement](SaturatedPaths.md#enlarging-the-boundary),

    h(B) = ΔN¹ + o(a).

At every remaining prime of g the local excess over the count
increment is (ν_p(g)−1) log p. The other local excesses are
nonnegative up to summable lower bounds and negligible vertical
errors. This gives simplicity outside weighted cost o(a), since
m ≤ 2(m−1) for m ≥ 2.

## A restriction on every finite extension in the sequence field

Let M/F_N be such an extension. Normalise the open torus in M.
Over each D as above at least one branch has ramification index
one. Otherwise, over a dense open of D all components above it
would be disjoint, in the regular locus, and locally

    g = u z^e,    u a unit,    e ≥ 2,

with z a parameter of the component. This follows by normality at
the generic points and finiteness, removing the images of the
remaining closed exceptional loci. Spread the finite map and this
finite collection of local descriptions over the coefficient base.
The generic sequence lifts to rational points on the normalisation
because M lies in the sequence field. At a good prime of transverse
reduction from the preceding section, the base point is integral
on the torus. Its rational lift extends integrally by properness
of the finite map. The local equation forces ν_p(g) ≥ 2, a
contradiction. The exceptional coefficient primes cannot exhaust
the transverse primes.

If no D has mixed indices in the sense of the conclusion, all
indices are therefore one. Residue field extensions are separable
in characteristic zero. By [purity of the branch locus](https://stacks.math.columbia.edu/tag/0BMB)
the finite map from the normalisation to the smooth torus is
étale. This applies in particular when M/F_N is Galois, since
indices above D are then equal.

As in [PrefixTorus](PrefixTorus.md), such a cover is geometrically
integral by relative algebraic closedness of k, and is generated by
units t satisfying

    t^m = c' T^{b₀} ∏ Y_j^{b_j},    c' ∈ k*,    m ≥ 1.

Indeed geometrically these are the isogenies of split tori up to
translation. The character lattice modulo constants is fixed by
Galois since the pulled-back characters form a fixed sublattice
of finite index, and Hilbert 90 descends each basis unit up to
a scalar. Taking orders at the distinct Y_j gives m | b_j for
j ≥ 1. Dividing t by

    (2^floor(a/(Nm)))^{b₀} ∏ Y_j^{b_j/m}

leaves an element whose m-th power is in k, hence itself in k.
Thus M lies in F_{N'} for a fixed multiple N' of N.

The same containment holds for a single element t in the sequence
field with t^m ∈ F_N*, even without assuming normality. Apply the
index-one assertion to F_N(t) at each torus divisor. It forces
the order of t^m there to be divisible by m. Unique factorisation
in the Laurent polynomial ring then gives t^m equal to an m-th
power in F_N times a constant times a coordinate monomial.
The same division argument applies.

Consequently any finite tower as in the conclusion starting over
a subfield of F_N lies in some F_{N'}. At each stage take the
compositum with the current F_N. A finite Galois step stays
Galois after this base change, and a root step is still a root
step. Enlarge N as necessary.

## Prime divisors in a rational field

Let Z be Y_s if s > 0 and T otherwise. Suppose x ∈ F_N is a new
odd prime of log comparable with a, distinct from all the Y_j,
and divides the numerator of f(Z), with f ∈ k[Z], f(0) ≠ 0.
Then x is a scalar in k* times an irreducible factor of f(Z).

Indeed choose an irreducible factor g(Z) vanishing modulo x,
possible since coefficients have negligible height. Write
x = A/B in coprime Laurent polynomials over k. At the prime x
the coordinates are units and the coefficients are integral,
so A vanishes there. If g does not divide A, this is a reduction
into a codimension-two subset of the torus, impossible at a
prime of this size. Thus g divides A and does not divide B.

Apply transverse detection to g away from B = 0. At every good
such prime the evaluated x is divisible by that prime, so the
prime must be x itself. There is negligible numerator cost left
outside 2 and the Y_j, and ν_x(g) = 1. The 2-order is negligible
as before. When Z = Y_s, the prime Y_s cannot divide g(Y_s)
because g(0) ≠ 0. Each earlier Y_j was covered by a mark on a
coordinate strictly before Y_s. Adding g(Y_s) as a mark excludes
overlap at Y_j by distinct-mark saturation. When Z = T there
are no Y_j. The denominator of g has log o(a), so h(g/x) = o(a),
as asserted.

## Completing the path argument

Start with T = P and no Y_j. At each step the next prime divides
a polynomial f(Z) positive on the whole nonnegative axis over
the real closure of the ordered field k. Initially f = 1+T.
The current path field lies in F_N and F_N is algebraic over it,
since the Y_j are selected path primes and T is algebraic over P.

A transcendental next prime remains transcendental over F_N.
Append it as the new Y-coordinate, covered by the preceding f,
and use 1+Y_s^{e_i} for the next shift. For an algebraic prime
which lies in some refinement F_{N'}, make that refinement.
The positive substitution for T preserves positivity. The
preceding prime-divisor argument expresses the prime as a
nonconstant polynomial h(Z) dividing f up to a scalar. It has
no nonnegative root, so its sign on the nonnegative axis is
constant and positive by evaluation at the actual positive Z
in an ordered extension. Use 1+h(Z)^{e_i} for the next shift.

If these steps went all the way, the terminal prime would have
either transcendental residue at 2, as a new Y or a nonconstant
polynomial in the newest Y, or strictly positive residue h(0)
in k, as a polynomial of T. Both contradict residue −1 in (1).
Thus a first algebraic prime outside every refinement must occur.
The finite-extension argument gives mixed ramification at each
refinement and excludes the asserted towers over the earlier
path field.

## The mixed divisor must involve the newest prime

First there are at least two independent odd primes before the
first failure. With none, a finite extension over the T-line has
a smooth projective curve with the reduced inverse of 0,∞.
Its log discrepancy has height o(a) by saturation. Each nonzero
effective divisor on this curve has positive normalised height
by ampleness and comparison with the pole divisor of T. Thus
there is no ramification over the torus, giving a refinement as
above. With just one Y, the [surface proof](ReturnSurface.md#the-surface-used-here)
applies. Here the T-line has the marks covering Y in place of
the single mark −1. The equality for the log canonical height
uses their total degree times log T, and the real cost of T = ∞
is still comparable with a. Hence the ordinary canonical height
is strictly negative after normalisation, as required there.
The Euler derivative argument applies to x and f(Y)/x, both of
negligible denominator. The product f(Y) has nonzero constant
term, which is all that the Laurent factor argument needs
along with coefficients in k. Its roots are algebraic over k.
This gives x ∈ k[Y], excluding failure.

Now fix any refinement at the first failure and write Y = Y_s,
F for the field of the older coordinates, M = F(Y,x). Let H be
the relative algebraic closure of F in M, a finite extension of F.
If there is no ramification over any torus divisor depending
on Y, the normalisation over the generic Y-line is étale off
0 and ∞. Indeed finite points other than 0 give exactly those
divisorial orders after clearing coefficients and taking primitive
equations. The same holds with the constants extended from F to H,
since this constant extension is étale. The one-dimensional torus
classification over H therefore gives

    M = H(z),    z^m = c Y,    c ∈ H*,    m ≥ 1.

We prove this is impossible, without imposing any normality on
H or M. In what follows neither z nor c need have small height.

### Cancellation over the older field

On a saturated model of H expose any fixed list of nonzero elements
of H, including c and the polynomial covering Y. This is possible
by finite pullback from the older product and boundary enlargement.
Add the z-line with just its axes. The product is saturated since
all numerator and denominator primes of z already occur at c or
Y, up to negligible bad support. The following argument can be
performed on total models over the rationals by choosing the
finitely many small coefficients before constructing H and z.

For a nonzero polynomial B(z) = ∑ b_i z^i over H, include all
its nonzero coefficients among the exposed elements. Let S consist
of the archimedean place, the boundary contacts on that product
and the bad primes. At places outside S every term is a unit.
We claim that with the normalised rational absolute values,

    ∑_{p∈S} (max_i log |b_i z^i|_p − log |B|_p) = o(a).             (2)

Use δ = z ∂/∂z fixing H. For each nonzero f on the product,
resolve and expose its zeros and poles. Write R for the log
discrepancy relative to the product with the old boundary, and
E for the additional reduced components. Since the count
increment for E occurs outside S, saturation gives

    h(R) = o(a),    ∑_{p∈S} λ_{E,p} ≤ h(E) − ΔN¹ + O(1) = o(a).

Here one may enlarge the finite bad-prime list before defining
S. If working with finitely generated coefficient parameters,
use their total model and include their bad reductions in the
old boundary by exposure. Equivalently a set of extra primes
of total log o(a) costs at most this much extra in the last
bound. Compare a local frame of top log forms from the H-model
wedged with dlog z and with dlog f. The ratio is δf/f, with
poles bounded by R+E, giving

    ∑_{p∈S} log⁺ |δf/f|_p = o(a).

This is the logarithmic derivative estimate of
[ThirdReturn](ThirdReturn.md#a-logarithmic-derivative) restricted
to old places. Iterate on B through its finitely many required
derivatives and interpolate each b_i z^i by a fixed rational
linear combination of them. The bounds add by the triangle
inequality, proving the upper bound in (2). The reverse bound
up to O(1) follows from the triangle inequality for B itself.

Consequently any B with two or more terms has numerator cost
comparable with a outside S. By the product formula and (2) this
cost is the projective height of its list of terms up to o(a),
since they are units elsewhere. That height dominates the height
of a ratio of two terms, which is outside k by transcendence
of z over H.

### Excluding poles and recovering the prime

Write x = A(z)/B(z) with coprime polynomials over H. Expose all
nonzero coefficients of A and B and their nonzero resultant on
the older model. A prime outside S dividing B cannot divide A.
Since x is an integer, (2) forces B to be a monomial. The same
argument applies to f(Y)/x, which has denominator of log o(a).
Thus the two factors are Laurent polynomials in z over H.

Each individual term of either factor has denominator of log
o(a). Indeed (2) holds also for Laurent polynomials by shifting
exponents, and at every finite place outside S each term is a
unit. The negative part of the summand in (2) is bounded in
total by O(1) by the triangle inequality. Hence each term has
denominator cost bounded by that of the factor plus o(a).
The lowest terms of the two factors multiply to f(0) ∈ k*,
so both are in k* and their exponents are zero. In a common
algebraic closure put t^m = Y and write z = c^{1/m} t.
As polynomials in t the factors have product f(t^m) and nonzero
constant terms in k. Their coefficients are algebraic over k.
For any nonzero term u = b t^j of either polynomial the element

    u^m / Y^j = b^m

belongs to the sequence field and hence to k by relative
algebraic closedness. Taking Y-orders gives m | j, because Y
is a prime of positive rate. Then b = u/Y^{j/m} also belongs
to k. Thus x ∈ k[Y], a contradiction. This proves horizontal
ramification is necessary. The index-one argument over every
torus divisor makes this horizontal ramification mixed.

## The generic curve has genus at least two

Keep F, H and M as above at **any** refinement. Let C be the smooth
projective curve over H with function field M. On C let A be the
reduced inverse image of 0 and ∞ under Y. Let B be the ramification
divisor away from A, with coefficients e_Q − 1 at the ramified
closed points Q. By the preceding section B is nonzero.

We claim that any u ∈ M* with divisor on C supported on A ∪ supp B
satisfies

    u^l = h Y^j,    l ≥ 1,    j ∈ ℤ,    h ∈ H*.                      (3)

Here the restriction on the support is on the generic curve only.
To justify its use on total models, spread the finite morphism
C → ℙ¹ over a smooth model of H and shrink the latter to a dense
open so that the family is smooth and finite over the family of
lines, the sections or multisections in question spread with
disjoint smooth support, and the divisor of u has no other
components. This can be done over finitely many coefficients,
since normalisation is finite, the generic curve is smooth and
the points have separable residue extensions. More explicitly,
one may descend the curve, map, function, points as finite
subschemes and divisor identities together to a finitely generated
subfield of H containing the older coordinates. Enlarge the finite
small coefficient field so that this subfield is finite over the
older rational function field with those small coefficients.
All statements about the descended generic curve used here hold
after faithfully flat field extension to H.

On the older saturated model expose a divisor containing the
discarded base locus, as well as the mark covering Y. One can
first take the complement of an affine chart and the zeros of
finitely many functions cutting out a smaller principal open on
that chart. Resolve, retaining the smooth family over the resulting
open. Form the product with the Y-line with only its two axes,
then take the finite cover and resolve with reduced inverse
boundary D. All horizontal components of B occur in the log
discrepancy R with their positive coefficients, by the ordinary
ramification formula away from the axes. Over the discarded
locus every component is already in D. The models may be chosen
to keep the smooth family with disjoint markings unchanged on
the good open, so the divisor of u is supported on D ∪ supp R.
Further resolution to expose u is also harmless. New components
above the old boundary are in the inverse boundary and those
above supp R retain positive discrepancy by pullback. As usual
h(R) = o(a) by saturation.

Compare a local frame of top log forms from the older model
wedged with dlog u and with dlog Y. On a common log resolution
the latter form vanishes as a log section along the discrepancy
and the added reduced components outside D. These added components
have height o(a) since they lie in supp R. The former form is
regular as a log section. Their ratio

    (Y ∂u/∂Y)/u

therefore has height o(a), as in
[ThirdReturn](ThirdReturn.md#a-logarithmic-derivative). It belongs
to k. Taking the norm to H(Y) shows this constant times [M:H(Y)]
is an integer, by the order of the norm at Y = 0. Raising to
that degree and dividing by the indicated power of Y gives an
element with derivative zero, hence algebraic over H and therefore
in H. This proves (3).

In particular no principal divisor supported on A ∪ supp B can
use even one point of B. In genus zero, for Q in supp B and W
in A the divisor

    (deg W) Q − (deg Q) W

has degree zero and is principal by Riemann–Roch over H, a
contradiction. In genus one a nonzero regular differential ω
defined over H has no zeros. But dY/Y has a simple pole at every
point of A and divisor B − A. Thus (dY/Y)/ω has divisor B − A,
again a contradiction. Both arguments allow nonsplit fibres.
More generally (3) gives an injection of the degree-zero divisors
on this finite support, modulo the saturation of the subgroup
generated by div(Y), into the degree-zero divisor class group
modulo torsion.

## Excluding genus at least two by a relative pluricanonical form

This step needs no information on B. Work on total models over
the rationals. Descend C, Y and the required older coordinates
to a finitely generated field H₀ ⊂ H, finite over the older
rational function field with finitely many small coefficients.
Choose a descent C₀ with the identification C₀ ×_{H₀} H ≅ C
respecting Y, and use M₀ = H₀(C₀) ⊂ M via this identification. Enlarge the
coefficient list so the covering polynomials, curve and finite
map Y all descend. The descended curve is smooth and geometrically
integral by checking after extension to H. Thus M₀ is regular
over H₀. The models of H₀ below are saturated after exposing the
required boundary, by finite pullback from the older product.

### Finding a differential over a finite extension of H₀

Suppose g ≥ 2. There exist a finite extension J/H₀, a projective
family of unmarked stable curves W → V over a normal projective
variety, and an inclusion into J of the function field of the chosen
number-field model of V (not the whole algebraic constant field)
such that

* the generic curve over J is identified with C_J,
* W → V is smooth over a dense open, and
* for some m > 0 there is a global section σ of ω_{W/V}^{⊗m}
  nonzero on the generic fibre.

Indeed work first over the algebraic numbers. Use the
[finite cover of the stable moduli space carrying a family,
Kovács–Patakfalvi, Corollary 6.19](https://sites.math.washington.edu/~kovacs/current/papers/Kovacs_Patakfalvi__Projectivity.pdf#page=28)
for unmarked stable curves of genus g. Take the normalisation V
of the closure of a lift of the moduli point of C to this finite
cover, and restrict the family to V. This is projective since the
coarse moduli space is projective and the cover finite. Its
variation is maximal by finiteness to moduli. At the geometric
generic point it gives the same smooth curve as C, so an
isomorphism exists after a finite extension of the field
of definition. By [Corollary 8.3 of the same paper](https://sites.math.washington.edu/~kovacs/current/papers/Kovacs_Patakfalvi__Projectivity.pdf#page=40)
the relative canonical is big, since the base is normal projective
and the general fibre smooth, hence klt. This gives σ. If V is a
point, simply use a nonzero regular differential. The data,
map and isomorphism involve only finitely many algebraic constants
and algebraic elements over H₀. Descend them to a number field
and a finite extension J/H₀ as asserted. No embedding of J into
the rational sequence field is assumed.

### The pole comparison

On a smooth projective model U of H₀ choose a dense open U° over
which the normalisation in J is finite étale and the map from
that normalisation to V is defined and lands in the smooth-family
locus. Shrink and take the complement of the finite image of
the excluded loci. Expose the complement inside the old boundary
D_U, in addition to the mark covering Y, and resolve as before.
On a replacement of U take the inverse image of the good open.
Form the saturated product with the Y-line with its two axes,
and resolve the cover with function field M₀. Denote the resulting
smooth model by X, the reduced inverse boundary by D and the
effective log discrepancy by R. Thus h(R) = o(a). Locally for a
frame θ of K_U + D_U, the form

    Ω = θ ∧ dlog Y

has divisor R as a section of K_X + D over the frame domain.

Write π:X' → X for the finite normalisation in M₀J, of degree d.
The field M₀J is the function field of C_J by geometric
integrality. Write D' for the reduced inverse boundary. Off D
this normalisation is étale, since there it is obtained by
base change from the finite étale cover of U°. At a prime
divisor above D of index e, the ordinary differential determinant
has order e−1 in characteristic zero and the reduced boundary
cancels this ramification exactly. Consequently on X' in
codimension one the pulled-back Ω has log divisor π*R.
Only prime divisors of X' are needed, all of which lie over
prime divisors of X by finiteness.

On the generic curve put

    b = σ / (dlog Y)^{⊗m}   ∈ (M₀J)*.

We claim div(b) ≥ −m π*R. At a codimension-one point of X'
the rational map to W extends over its discrete valuation ring
by properness. Off D' it lands in the smooth family, where a
local relative differential can be lifted to a regular absolute
differential. Over D' we may also meet a node. In an étale nodal
chart uv = t with t from V, the relative dualising sheaf has
generator du/u = −dv/v in relative differentials, by hypersurface
adjunction. This representative has at most a logarithmic pole
after pullback to the discrete valuation ring. Indeed u is a
power of a local uniformiser times a unit. Étale localisation
does not change the order calculation.

Wedge each differential factor of σ with θ. The result is
well-defined at the generic point since differentials from V
are killed by θ, a top form of H₀ also spanning the top forms
of J by separability. At a smooth point use a regular lift,
and at a node the displayed logarithmic representative with
regular coefficient. The pullback of θ is logarithmic over
D' and regular elsewhere. A wedge of logarithmic forms at a
prime divisor is still logarithmic, because the uniformiser's
log differential can occur only once. The result is therefore
a regular section in codimension one of the m-th power of the
log canonical bundle, and generically is b Ω^{⊗m}. This gives
the claimed bound, including at the bad fibres.

### Returning to rational points

Take b₀ = Norm_{M₀J/M₀}(b). Pushing down the divisor inequality
gives

    div_X(b₀) ≥ −md R.

The height of b₀ is o(a) by comparison with the effective divisor
md R, so b₀ ∈ k*. This comparison takes place on X, which has
the original rational sequence. There is no invocation of a
height inequality on the altered points.

But σ is regular on the smooth generic curve over J and dlog Y
has a simple pole at every point over Y = 0. Thus b vanishes
at every such point. Its norm has positive order at every point
over Y = 0 on the curve over H₀. In particular b₀ is nonconstant
on that curve, and remains so after extension to H. This is
impossible for an element of k ⊂ H. This excludes genus at
least two and finishes the conditional contradiction.

The argument leaves paths of growing length or uncontrolled
internal heights, and returns distributed over many small
payments. It gives no unrestricted finiteness conclusion for
Erdős #1052.
