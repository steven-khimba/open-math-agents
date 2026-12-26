# A finite ancestor bound after adjoining factors of earlier values

**Conditional result for review.** Use the rational-point truncated
height inequality, saturated models and the relative curve argument
of [Path4](Path4.md) and [Path5](Path5.md). The external inputs and
the geometric arguments are assumed here. The result strengthens
[Torus8](Torus8.md) by permitting repeated adjunctions of arbitrary
factors of earlier rational values, including an approximation in
log radical. The proof uses the actual integer quotients on the
payment edges. The examples of [Residue8](Residue8.md) do not
supply these quotients.

Use the rational sequence field L of height O(a), its small
subfield k of height o(a), a fixed nonprincipal ultrafilter and
binary logs. For a nonzero element f write S(f) for the finite
primes of its reduced numerator and denominator, at each index.
Write μ(S) for the ultralimit of the sum of log p over S, divided
by a, whenever this sum is O(a). Put β(f) = lim ν₂(f)/a.

For a relatively algebraically closed subfield H containing k,
allow a nonzero Y in L as a new coordinate if

    inf μ(S(Y) ∖ ⋃_{f∈A} S(f)) = 0,                                 (1)

where A runs through finite subsets of H*. Adjoin Y and take the
relative algebraic closure inside L. Start from k and permit
successive adjunctions, taking unions at limit stages. Write W
for the resulting least closed field, including algebraic closure
relative to L. Equivalently one can add all available elements in
a well-order at each round, skipping those already present, and
repeat until there is no change. Inclusion preserves eligibility
and the process stabilises by cardinality. The first round already
contains K = k(U) of Torus8. In particular W contains arbitrary
factors and complementary factors of every nonzero integer value
in W, provided the resulting elements belong to L.

**Theorem.** In the bounded-radical odd ancestry with radical rate
at most C and terminal z satisfying β(z+1)=c>0, at most C/c
distinct ancestors have a moving prime valuation nontrivial on W.
These are exactly the ancestors belonging to W. Every payment
edge u → v on their directed paths to z satisfies

    v | u+1,          b_u ≥ b_v ≥ c,

where b_u = lim log u/a. Thus any infinite simple backwards path
eventually has all its moving valuations trivial on W.

For an infinite path of rank one over W the final sections
restrict the remaining alternatives. The finite prefix curves
either always have one rational pole or eventually form an
odd-degree tower of genus-zero curves without W points, with
two conjugate poles split by a fixed imaginary quadratic
extension descending to k. Neither alternative is excluded.

## Finite coordinate descriptions

We prove two properties simultaneously for every field H in the
construction.

1. It is admissible in [Path5](Path5.md#scattered-subsets-and-mergers).
   Each finite list admits models inside H with arbitrarily small
   normalised slack. Further prescribed rational functions can
   be exposed on the model.
2. Given any finite list of nonzero elements of H, one can choose
   a finite tuple x in H algebraically independent over k such
   that the list is in k(x). Every nonzero Laurent polynomial
   over k in x has β equal to the minimum β of its collected
   terms. In the Laurent ring k[x₁^±1,…,x_r^±1], factor the
   listed rational functions, and let G be the finite set of
   distinct nonassociate nonunit irreducible factors appearing
   with nonzero order in some entry. For each g in G a set of
   primes of strictly positive μ satisfies simultaneously

       ν_p(x_i)=0 for all i,   ν_p(g)=1,   ν_p(h)=0 for h∈G∖{g}.    (2)

   One can discard the supports of any finite list of small
   coefficients for free. The tuple may depend on the input
   list. No assertion about all divisors on a single fixed
   chart is needed.

An immediate consequence of (2) is that every entry having
denominator of log radical o(a) is a Laurent polynomial on that
same chart. A negative order in the Laurent factorisation would
give denominator support of positive μ.

Both properties hold for k with the empty tuple, and at unions
of chains since each list is finite. We prove the successor step
for Y transcendental over H. For any fixed list in the relative
closure of H(Y), use an older model in H with arbitrarily small
slack and expose the approximating list A in (1). The product
with the Y-line marked at 0 and ∞ costs at most the uncovered μ
in extra slack. Finite pullbacks and boundary enlargement cannot
increase slack by [SaturatedPaths](SaturatedPaths.md). Include
all finitely many required older coefficients before this
construction. This proves admissibility.

## Reduction to one Laurent coordinate

For the given list let M be the finite extension of H(Y) that
it generates. Then

    M = H(Z),       Z^m = d Y,      m ≥ 1,   d ∈ H*.                 (3)

Here is exactly the part of Path5 being used. Take the smooth
projective curve of M over H, regular as a field extension since
H is relatively algebraically closed in L. Descend it with the
map Y and the data of the argument to finitely many coefficients.
On the resolved finite pullback of the older product the
normalised height of the effective log discrepancy is at most
the sum of the two slack bounds above, hence arbitrarily small.
In genus at least two the fixed norm of the relative
pluricanonical ratio of [Path4](Path4.md#returning-to-rational-points)
therefore has height o(a) but is nonconstant on the curve.
In genera zero and one any ramification off the axes yields a
fixed function with divisor supported on the axes and ramification,
using some point off the axes. Its logarithmic Y-derivative has
height o(a), forcing a power of the function to be a constant
over H times a power of Y, impossible at that point. These are
the first two cases of [Path5](Path5.md#a-fresh-coordinate-cannot-lead-to-the-terminal),
with the slack bound in place of b_N. Neither uses primality of
Y or an equation for a particular element generating M. The
fixed norm and derivative are unchanged by enlargement of the
older model as explained there. Thus the cover is étale off
the axes, giving (3) by the split torus classification there.

In particular Z satisfies (1) over H. So does Z divided by any
fixed member of H*. We record two consequences for any such
transcendental coordinate T. Write B(T)=Σ b_j T^j with distinct
integer exponents and nonzero b_j in H.

* At 2, β(B) is the minimum β of the terms. On the finite
  supports of any prescribed finite list of H*, the sum of
  the nonnegative losses

      (ν_p(B) − min_j ν_p(b_j T^j)) log p

  is o(a).
* If B has at least two terms and is squarefree on the torus,
  then outside the supports of T and of any prescribed finite
  list of H* containing the coefficients, the primes with
  ν_p(B)=1 have positive μ. One may also avoid zeros of any
  fixed finite list of Laurent polynomials coprime to B over H.

For the first assertion use the [Euler interpolation estimate](Path4.md#cancellation-over-the-older-field)
with the prescribed list, coefficients and approximating witnesses
exposed on the older model and T axes on the product. Include 2
among the exceptional primes. On the set S of old boundary
contacts, bad primes and infinity the total cancellation is at
most a fixed multiple of the product slack in rate, by the
logarithmic derivative comparison of Path5. The number of
derivatives depends only on the fixed exponents. The set S may
vary as the slack decreases. The specified supports always lie
in S and finite-place losses are nonnegative, so the first
assertion follows.

For the second assertion assume B squarefree. The projective
height rate η of the tuple of terms is positive since a ratio
of two terms is outside k. All terms are units at finite places
outside S. By the product formula the total log numerator of B
outside S has rate at least η minus a fixed multiple of the
product slack. Indeed this numerator equals the projective
height of the terms minus the signed cancellation sum over S.
Expose leading and trailing coefficients, the discriminant after
removal of the monomial factor and all required nonzero resultants
before forming the product. Off the old boundary the zeros are
then smooth and disjoint from the excluded loci, after spreading
out and including fixed bad primes. Resolve the new marks keeping
that open unchanged. The sum of (ν_p(B)−1) log p at its outside
zeros has rate at most the product slack, by the count increment
for the new reduced boundary. This follows from the same
nonnegative local excess estimate as in [SaturatedPaths](SaturatedPaths.md#enlarging-the-boundary).
Orders at least two cost at most twice this excess with their
full multiplicities. Taking the slack sufficiently small leaves
strictly positive μ of simple zeros outside S. All models used
in a single bound are fixed before the ultralimit.

## Clearing coefficient poles with integer orders

Write every entry of the list in M as a quotient of nonzero
Laurent polynomials in Z over H. Apply property 2 for H to
all their nonzero coefficients together. This gives an older
tuple x and finite set G. For each g in G choose a set as in
(2) and restrict to primes where

    ν_p(Z) = r_g

for one fixed integer r_g, retaining positive μ. Such a choice
exists since the weight with |ν_p(Z)|>N is at most
2 lim h(Z)/a divided by N. Discarding primes of the finitely
many small coefficients does not affect the choice. Define

    D = ∏_{g∈G} g(x)^{r_g},           T = Z/D.

Then T is a unit at all retained primes for each g. The tuple
(x,T) is independent over k, and β takes the minimum on every
collected Laurent sum by the first Euler assertion in T and
the corresponding assertion for x.

For each numerator and denominator now expressed in T, remove
a power of T and the common coefficient factor over k(x).
Explicitly for each g extract the minimum of the g-orders of
its nonzero coefficients. The remaining polynomial P is in
k[x^±1][T], primitive over the Laurent coefficient ring, with
nonzero constant term. No older irreducible outside G has been
introduced by the substitution, since D uses only G. The
nonunit factors of all the original entries are therefore
among G and the irreducible factors depending on T of these
primitive polynomials. By Gauss's lemma these latter factors
are irreducible and pairwise coprime up to associates over
k(x), on retaining one of each.

At retained primes for an old g, all coefficients of P are
integral and at least one is a unit by primitivity and (2).
Since T is a unit too, the first Euler assertion on S(g)
shows that P is a unit apart from weight o(a). Thus every
primitive factor is a unit there too, after discarding the
supports of its small coefficients. This proves (2) for the
old factors simultaneously against all new factors.

For an irreducible new factor, use the second Euler assertion
in T, avoiding the supports of x, of G and of the coefficients
of all the factors. One subtlety is that the factor need only
be irreducible over k(x). It may split over H. Separability and pairwise
coprimality persist over H by the nonzero discriminants and
resultants, which is all that assertion uses. These primes
give (2) for the new factor. This proves the induction.

## Using the payment quotients

If an ancestor has nontrivial order on W it belongs to W
directly by (1), applied to that moving prime. Its whole path
to z also belongs to W, since each successive prime divides
the previous shift. Conversely a prime detects itself.

Fix one such finite path. At each edge u → v choose a cyclotomic
factor Φ_n of X^{e_u}+1 for which v divides Φ_n(u), possible
along the ultrafilter by the finite factorisation. Include in
one list all primes of the path, z+1 and all the integers

    Q_uv = Φ_n(u)/v.

All these elements lie in W, and property 2 makes them Laurent
polynomials on a common tuple. The identities Φ_n(u)=v Q_uv
hold in that ring by independence. Replace each coordinate x_i
by x_i t^{β(x_i)} for real 0<t≤1 at the actual indices. The
finite identities hold simultaneously along the ultrafilter.
All terms of z+1 have β at least c, so the scaled z tends to
−1 as t decreases to zero and is positive at 1. At a positive
zero of v the continuous real value of u must be a root of
Φ_n. The only possible real root among these factors is −1,
so n=2 and v divides u+1 at the actual indices. The scaled u
in turn has a zero farther towards 1. Iteration proves the
claimed inequalities, and the radical bound gives the count.

The theorem does not show that an arbitrary rank-two field of
a path lies in W. A new coordinate with positive uncovered
support in (1) need not admit the Laurent description. This is
the remaining limitation of the argument.

## If only one further independent coordinate is needed

There is a separate restriction on finite lists of integers in L
which generate a field M of transcendence degree one over W.
It applies in particular to primes outside W on a rank-one path
over W, with any of the integer payment quotients adjoined.

**Claim.** The smooth projective curve C of M over W has genus
zero. The reduced union A of the poles of the integers is either
a single rational point or a single closed point of degree two.
Every prime coordinate q outside W has a single closed zero,
with multiplicity one. If the edge u → v has both ends outside
W in the list and v divides Φ_n(u), then

    φ(n) divides deg(v as a map on C).                               (4)

In the one-pole case the coordinates are polynomials in a common
parameter over W, and an odd degree of v forces v to divide u+1.
In the two-pole case the geometric poles of each nonconstant
coordinate are conjugate with equal orders. Once that pair occurs,
all larger finite lists still of rank one have such a pair and
the successive maps of curves are étale away from it.

### Why there are few poles

Use the total-model construction of [Balanced8](Balanced8.md#the-relative-curve)
over the older field W with its arbitrarily small slack. Mark
the reduced inverse base boundary and A on the total space,
spreading out the disjoint smooth reduced points over a good
open of the base. Expose all bad loci on the base in advance.
The additional count costs zero by integrality. The argument
also works with extra horizontal marks if, outside the old
boundary, their count has rate zero.

Write B for the relative divisor K_X+D−π*(K_U+D_U) on a
resolved total model over the base U. Its normalised height
is at most the initial slack, by the truncated inequality on
X. Thus there cannot be two nonzero relative log tensors of
the same positive order with nonconstant ratio on the generic
curve that extend as in the pole comparison of Path4. Here
one can first make the fixed finite alteration of the coefficient
field used in that comparison.

More explicitly, for tensors σ₁,σ₂ upstairs of order m take the
norms of σ₁+tσ₂ for fixed rational t. They give sections of the
same multiple md B downstairs by the [norm calculation](Path4.md#the-pole-comparison),
where d is the degree of the fixed alteration. For some t the
ratio to the norm of σ₁ is nonconstant on the generic curve.
Otherwise interpolation in t makes every elementary symmetric
function of the conjugates of σ₂/σ₁ constant over the base,
impossible for a nonconstant rational function on a geometrically
integral curve. Fix such a t before decreasing the slack. The
norms commute with enlarging the older model, including splitting
of the alteration, as in Path5. The ratio has normalised height
at most md times the initial slack, by the section height bound.
It therefore belongs to k, a contradiction.

* In genus at least two the big relative canonical bundle on
  the unmarked stable family in [Path4](Path4.md#excluding-genus-at-least-two-by-a-relative-pluricanonical-form)
  supplies two such sections after taking a power. A generically
  finite map given by a power of a big bundle cannot be constant
  on the generic curve fibre. For a point base use two independent
  regular differentials. Extra marked points impose no pole
  condition on regular tensors.
* In genus one take a geometric member of A as origin after
  finite extension and a short Weierstrass equation as in
  Balanced8. Use the two order-twelve tensors

      Δ(dx/y)^12,          x^6(dx/y)^12.

  Both are invariant under the simultaneous rescaling of x,y
  by second and third powers. The second has a pole of order
  twelve only at the marked origin on a smooth fibre, allowed
  for a log tensor. At a boundary valuation use the same
  normalisation of the three roots as in Balanced8, making them
  integral with at least one difference a unit. If x is integral,
  use the closest-root comparison there. If x has a pole then
  y has order 3 ord(x)/2, and x^6(x/y)^12 has order zero.
  Thus the expression with (dlog x)^12 is allowed. As in Path4,
  the comparisons are made after wedging each relative factor
  with a frame of the top base log forms. Their ratio x^6/Δ
  is nonconstant.
* In genus zero with at least three geometric marked points,
  take a coordinate t after splitting which sends three points
  to 0,1,∞. The forms dlog t and dlog(t−1) have nonconstant
  ratio and extend by the same wedge comparison.

Finally two distinct rational marked points on a genus-zero
curve give a rational parameter whose only zero and pole are
these points. Its evaluated prime support is covered by the
older field in the sense of (1). Indeed over a good open every
prime in that support must meet one of the marked points, up to
fixed bad primes. The excluded base locus is covered by the
supports of finitely many nonzero base functions. To see the
latter assertion embed a projective base model in projective
space, choose a homogeneous equation vanishing on the excluded
locus but not identically, and divide by the appropriate powers
of each nonzero coordinate in turn. At a reduction on that
locus use a coordinate nonzero there. Thus the parameter would
belong to W, which contradicts its transcendence. This reasoning
applies also with the extra marks described above. Since A is
nonempty, the only options are the two stated.

### Prime zeros and payment degrees

At a moving prime q outside W the order is trivial on W by
(1). On C its centre is therefore a closed point of the zero
divisor of q. The multiplicity there is one because ν_q(q)=1
and the value group is integral. Any other closed zero can be
added to A without extra count outside the old boundary.
Indeed away from the exposed bad loci its reduction requires
a numerator prime of q, and at q the designated centre avoids
every other zero. Equivalently a rational function separating
the two closed points is a unit at the designated centre and
vanishes on the other one. Its evaluated order excludes the
latter reduction after spreading out. This extra closed mark
contradicts the preceding alternatives, so the zero is unique.

At the zero of v the residue of u is a primitive n-th root of
unity by actual divisibility and triviality of the moving order
on W. The closed point has degree equal to the degree of v.
The polynomial Φ_n stays irreducible over W because the only
elements of L algebraic over the rationals are rational, by
specialising a fixed polynomial on rational sequences. This
proves (4). The real cyclotomic factor n=2 is the only one of
odd degree among the factors of X^{e_u}+1.

If two geometric poles have occurred, their inverse images on
every larger rank-one curve remain poles, so there is exactly
one point over each. Each is totally ramified. Over an algebraic
closure, taking these points to 0 and ∞ makes the map a monomial
up to a scalar. This proves the last assertion of the claim.
The degree and pole restrictions still permit towers and do
not exclude relative rank one over W.

### The quadratic splitting field in a persistent two-pole tower

Suppose a nested sequence of finite rank-one lists over W has
a two-pole stage and contains primes q_i outside W with b_i → 0.
Then the quadratic splitting field is W(√d) for some d in k*.

Indeed the splitting field is the same at every later stage.
The Galois action on the two poles upstairs agrees with that on
the two poles downstairs by the equivariant bijection between
them. Initially write that field as J=W(√D) with D in W*.
On any later curve take a parameter t over J with these poles
at 0 and ∞. The nontrivial automorphism sends t to a scalar
multiple of 1/t. Thus the relative differential α=dlog t
changes sign. For any prime coordinate q outside W on this
curve, put

    F_q = (dlog q / α)^2.

This is a nonzero element of the original curve field and
F_q/D is a square there, by the sign change. We claim

    lim h(F_q)/a ≤ 2 b_q.                                            (5)

To see this on the rational total model, use the same boundary
as above with the two poles, and add the reduced zeros of q.
The extra truncated count has rate at most b_q. For this
enlarged boundary the height rate of the relative divisor B
is at most the initial slack plus b_q. Both α squared and
(dlog q) squared give sections of 2B after wedging each
differential factor with the top base log frame. For α this
is precisely the norm from the splitting field, up to sign.
For dlog q all zeros and poles are marked. The pole comparison
applies at all vertical divisors as before. Their ratio is F_q,
so the section height bound and arbitrarily small older slack
prove (5).

Take the signed squarefree integer representative d of the
rational square class of D at each actual index, including
primes of odd denominator order. It has height O(a). For each
fixed i the primes dividing d are among the numerator and
denominator primes of F_{q_i} along the ultrafilter. Consequently

    lim h(d)/a ≤ 2 lim h(F_{q_i})/a ≤ 4 b_i.

Thus d belongs to k. The rational square root of D/d belongs
to L by its height and hence to W by relative algebraic
closedness. This proves the asserted descent. The possibility
of a nonsquare in k remains.

### Real splitting and norm-one circles

In fact consider an infinite simple path of rank one over W,
and form the nested fields of its prefixes, including the integer
quotients used in the payment proof. If two poles ever occur,
then the splitting parameter d just obtained must be **negative**
in the sequence ordering. Also the genus-zero curves must
eventually have **no W-rational point**. In particular every
subsequent change of curve is of odd degree.

Fix a sufficiently late prefix. Work over J=W(√d), writing a
bar for its involution. Realise √d at each actual index in
the quadratic number field generated by a square root of the
signed squarefree representative, discarding the negligible
exceptional indices where it is a rational square. All the
identities below are finite. The algebraic elements under
consideration have logarithmic heights O(a), by their
expressions using rational elements and √d. Take a parameter t
with the two poles at 0,∞, so that bar(t)=c₀/t for c₀ in W*.
Every integer f on the list including z+1 has an expansion

    f = Σ_j A_j t^j,                    A_j ∈ J.

#### Place estimates for the monomials

Each term has denominator of log o(a) at the finite places of
these quadratic fields, summed with the usual absolute height
weights. At each extension of 2 its normalised order is at
least β(f), using the order with value one on 2.

Here are details avoiding a height inequality for algebraic
points. Put δ=t ∂/∂t and ∂=√d δ, so that ∂ preserves the
original rational curve field. For any nonzero rational
function g on the curve,

    (δg/g)^2 = (dlog g / α)^2

is a ratio of two sections as in (5), now allowing the zeros
and poles of g. A zero derivative requires no bound. Write E
for the extra reduced components when exposing g, on a model
resolved in advance. With just the old boundary consisting of
the base and two poles, the log tensor α squared has effective
zero divisor of normalised height at most twice the older
slack, by the norm argument. In the new bundle its divisor
adds 2E. Over the old boundary contacts, fixed bad primes,
infinity and 2, the sum of local heights of E is at most the
older slack in rate, by the count increment. Consequently the
sum of log⁺|∂g/g| over these places is bounded in rate by a
fixed multiple of the older slack. The extra scalar √d costs
o(a). All ratios for ∂ itself are rational. This argument uses
the local section bound on the rational total model.

Use this for the finite list of successive derivatives of f
required for interpolation, stopping at an identically zero
derivative. Each ∂^j f is regular away from the two poles on
the generic curve. Expose the finitely many bad loci of these
expressions on the base in advance, so that away from the old
places they are integral. The total of the negative finite
orders weighted by log p is thus bounded in rate by a fixed
multiple of the older slack, by integrality of f and iteration
on the old places. The binary order also falls by at most that
multiple in rate. Decrease the older slack to zero. Passage
from ∂ to δ only costs powers of √d of negligible height.
Interpolation on the distinct integer exponents now gives the
two stated bounds on each term, using fixed rational linear
combinations of the δ-derivatives. The bounds hold for both
conjugates, since the iterated ∂-derivatives are rational.

#### If d is positive

Use a chart x of property 2 for the rational components of the
finite list of coefficients A_j and their nonzero norms. Work
over k'=k(√d). The tuple x remains independent there. Every
irreducible Laurent factor occurring in the coefficients over
k' has transverse places as in (2), above rational primes of
positive μ. To justify this, its divisor lies over one of the
rational factors of those components or norms, by clearing the
common denominators of the two components. Such a rational
factor either remains irreducible or splits into two distinct
conjugates by separability. Discard the supports of 2d and the
small coefficients. Above a transverse rational prime, the
orders of all polynomial factors are nonnegative integers at
the unramified places, and the sum over the factors of the
chosen rational factor is one at each place. In the split
case the conjugate place detects the other factor. All other
rational factors are units.

For each such factor g choose a transverse place where all
evaluated monomials A_j t^j of all listed functions are
integral. Such places exist since the exceptional rational
primes have weight o(a) by the monomial estimate and the
extension degree is two. Let r_g be the integer order of t
there and put

    D₁ = ∏ g(x)^{r_g},                  T=t/D₁.

Every coefficient A_j D₁^j is now Laurent over k' in x, by
the order inequality at its chosen places. At either lift of
2, the normalised order of a collected Laurent polynomial G
over k' in x equals the minimum weight of its terms. Indeed
both G and its conjugate have order at least that minimum,
and the product has exactly twice that minimum by property 2
over k. The formal minimum weights add under multiplication
because the lowest-weight parts multiply in a domain, and
all nonzero k' coefficients have negligible height. Thus for
one fixed choice of places above 2 the scaling of x by their
β weights and T by its normalised order makes every term of
z+1 tend to zero. At a real embedding all the scaled Laurent
identities take real values and are continuous for positive
scaling parameter. The payment argument now gives b_u ≥ c
throughout this prefix. Arbitrarily late prefixes contradict
the base rates tending to zero.

#### If d is negative and the curve has a W point

At that point t has a finite nonzero value in J, since the
poles are conjugate. Divide t by this value to arrange
bar(t)=1/t. At the actual complex embedding |t|=1. Now
A_{−j}=bar(A_j) and

    N_j = A_j bar(A_j) = (A_j t^j)(A_{−j} t^{−j})

belongs to W and has negligible log denominator by the term
estimates. For z+1 its nonzero values have β at least 2c.
Choose a chart x for the rational components of the coefficients
and all their nonzero norms. Each N_j is Laurent over k.

Scale x by the β weights, keeping the complex value of t fixed.
The rational expressions for A_j may have isolated singularities
at positive scaling parameters. They are removable. Their squared
absolute values there are bounded by the Laurent expressions
for N_j, and ratios of finite sums of real powers are meromorphic
locally at each positive parameter. The denominators are nonzero
at 1. Thus all terms continue continuously, preserving conjugacy
and the polynomial identities. Each scaled f remains real.
For z+1 every term tends to zero since its squared modulus N_j
does. The same payment argument excludes arbitrarily late
prefixes with a W point.

Finally for a transition of degree m, compatible orientations
of the two pairs give t_old = A t_new^m with A in J*. The
constants in bar(t)=c₀/t therefore satisfy

    c_old = A bar(A) c_new^m.

If m is even, c_old is a norm from J, giving a W point on the
older curve by setting t_old to an element with that norm.
This proves the claim on odd degrees. The remaining two-pole
case is an imaginary quadratic splitting field with a persistent
nontrivial norm class. The one-pole alternative also remains.
