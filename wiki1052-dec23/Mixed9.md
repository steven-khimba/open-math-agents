# The external radical pays for every new transcendental layer

**Conditional result for review.** This uses the rational-point
truncated Vojta and torus inputs of [PrefixTorus](PrefixTorus.md)
and [SpineFields](SpineFields.md), the relative curve argument
in [Path4](Path4.md) as applied to an older field in
[Path5](Path5.md), and the saturated-model rules of
[SaturatedPaths](SaturatedPaths.md). These geometric arguments
and external inputs have not been independently verified here.
All logarithms are binary.

The result extends part of [Escape8](Escape8.md) to growing
lists. It allows cycles, arbitrary multiplicities and infinitely
many positive limiting rates. The key distinction is between
the number of prime bases and the log weight escaping to bases
with vanishing relative log.

## Statement

Let T → ∞ and take any finite lists V of distinct prime bases
with positive exponents e_p. Write X_p = p^{e_p} and suppose

    R = lim (Σ_{p∈V} log p)/T < ∞,
    E = lim (Σ_{q outside V dividing some X_p+1} log q)/T < ∞.

All limits are along a fixed nonprincipal ultrafilter. Each
individual full power has log O(T), uniformly by the rational
abc estimate at X_p+1, since rad(X_p(X_p+1)) costs at most
the combined internal and external radical. One may assume this
individual bound directly instead. There is no bound on
Σ log X_p/T and no assumption on internal copy budgets.

Identify sequences agreeing along the ultrafilter. Each visible
prime p in V has b_p = lim log p/T > 0 and a fixed exponent
after extraction. Their set P is at most countable and

    D = R − Σ_{p∈P} b_p ≥ 0.

Indeed any finite list of distinct visible primes is realised
simultaneously. Equivalently D is the limiting radical rate of
primes below cutoffs δT in log, taking δ down to zero after
the ultralimit. To see this take cutoffs missing the countable
positive rates. Above each cutoff the count is uniformly bounded.

In the rational sequence field of height O(T) let k be the
subfield of height o(T). Let U be the multiplicative group
of nonzero elements whose numerator and denominator together
have log radical o(T). Set F₀ = k(U), relatively algebraically
closed by [SpineFields](SpineFields.md). Recursively put

    P_j = {p ∈ P : p ∉ F_j and ν_p is nontrivial on F_j},
    B_j = Σ_{p∈P_j} b_p,
    F_{j+1} = relative algebraic closure of F_j(P_j).

Here ν_p on a nonzero sequence is the moving prime order.
It is a bounded integer along the ultrafilter because b_p > 0.
The relative closures are inside the rational sequence field.
The sets P_j are disjoint, so Σ B_j ≤ R.

**Theorem.** For every integer j ≥ 0,

    B_j ≤ E + D.                                                      (1)

More precisely, for every finite interval [j,l] one may charge
the difference B_j−B_{l+1} to disjoint external or vanishing-rate
prime support of shifts in the intervening layers. Different
layers do not reuse positive log weight, even in their diffuse
parts.

In particular, if the external radical is negligible and the
internal radical is tight (E = D = 0), **every visible prime
whose valuation detects k(U) belongs to k(U)**. This includes
all visible targets of a power with diverging exponent, and all
visible targets of any row whose prime belongs to k(U). These
conclusions iterate along any fixed number of steps. A restart
at a zero-base-rate row is allowed since its full power again
belongs to U. Nothing here asserts that a path of unbounded
length is covered in the limit.

## Saturated fields and marks

Every finite calculation over F_j is available on an older
model with zero normalised slack. Here slack means truncated
count minus log canonical height, divided by T in the limit.
For F₀ take finitely many U elements, then a multiplicative
basis modulo k*, using the torus with axes marked and small
coefficients as in PrefixTorus. The count is o(T). Arbitrary
further fixed functions may be exposed by boundary enlargement
on a resolution. Finite extensions preserve saturation.

For the induction, take a finite list from P_j and choose
independent coordinates over F_j from that list. Each of these
primes is covered by the zeros or poles of a witness in F_j.
Expose all witnesses on the older model first. Adding their
independent prime lines with axes costs no new prime support
and contributes zero to log canonical height. The remaining
primes and any requested algebraic elements are included by
finite extension after adjoining finitely many further older
coefficients needed in their equations. Only finitely many
data occur at any step. The independence over F_j ensures it
persists over that finitely generated older field. This proves
the induction.

For Y ∈ P_j, call a nonconstant irreducible g ∈ k[Z] with
g(0) ≠ 0 a mark on the Y-line. Write supp(g(Y)) for the primes
in the numerator of the nonzero rational value. Then

    lim (Σ_{q∈supp(g(Y))} log q)/T = deg(g) b_Y.                     (2)

The support intersects the numerator or denominator of any
fixed nonzero old element of F_j in log weight o(T).
Distinct nonassociate marks on one such line also have
intersection of log weight o(T).

Indeed expose the old element and a covering witness first,
then adjoin the Y-line and the marks. A reduced mark of degree
d contributes d log Y + o(T) to log canonical height and
its numerator has log at most d log Y + o(T). Its support
must supply the full increment outside the old boundary by
saturation. One may compute on the product over the open
coefficient base where the marks are reduced and disjoint
from each other and the axes. The small coefficients and
their bad reductions cost o(T), as in the marked-product
calculation of [Path4](Path4.md#detecting-every-divisor-on-the-torus).
This reasoning allows a fixed pre-existing old boundary of
positive count. It is the *increment* that matters.

### Distinct lines give disjoint support

For Y ≠ Z in P_j and any two marks g(Y),h(Z) the log weight
of their intersection is o(T). If Y,Z are independent over
F_j, take the simultaneous marked product. Otherwise the
logarithmic derivative comparison of [VojtaJoint](VojtaJoint.md)
and [RadicalLayers](RadicalLayers.md#first-group-a-and-its-recipients-b)
gives

    A = Y^m Z^n ∈ F_j*,       (m,n) ≠ (0,0).

In detail, adjoin the Y-line to the older model after exposing
witnesses for both Y and Z. Take the finite extension adjoining
Z, whose zeros and poles can be exposed at no extra count since
its support is already covered. Comparing top log forms with
dlog Y and dlog Z makes the logarithmic partial of Z in Y
an element of k. The norm in the Y-variable and the order at
zero make this constant rational. Clearing denominators and
using relative algebraic closedness gives the displayed relation.

A is outside k by the distinct prime valuations. Take the
polynomial over k whose roots are α^m β^n over all pairs of
roots α of g and β of h, with repetitions. Its value at A is
nonzero by relative algebraic closedness of k. Every common
prime of the marks, apart from log weight o(T), divides the
numerator of this old value. Indeed reduce the finite product
identity for this polynomial, discarding denominators, leading
coefficients and nonzero constant coefficients of the two marks.
These are small, and nonzero roots permit signed powers.
The primes Y,Z themselves are excluded by g(0),h(0) ≠ 0.
The old-overlap assertion after (2) now proves disjointness.
This argument uses the full common support, not just common
primes of positive rate.

Finally marks at different levels have negligible overlap:
an earlier marked value belongs to the older field at every
later level. This proves pairwise disjointness in rate for
the finite lists used below.

## Algebraic recipients on one line

Fix Y ∈ P_j. Suppose a visible prime q ∈ F_{j+1} divides
the numerator of f(Y) for f ∈ k[Z] with f(0) ≠ 0. Then

    q = c g(Y),       c ∈ k*,                                         (3)

for a nonconstant irreducible factor g of f over k. In
particular if f is strictly positive on the nonnegative axis,
the polynomial representing q is strictly positive there.

Here it is essential to allow q to be algebraic over a field
containing *other* new coordinates. Start with Y and extend
it to an independent basis over F_j from a finite list in P_j
sufficient to make q algebraic. Take the relative algebraic
closure H of F_j with the other basis entries adjoined,
omitting Y. The saturation argument above applies to H,
and Y remains independent over H and covered already over F_j.
Thus the [fresh-coordinate assertion of Path5](Path5.md#a-fresh-coordinate-cannot-lead-to-the-terminal)
applies over H. That proof needs older models of arbitrarily
small slack with the mark covering Y. Here the slack is zero.
It gives q ∈ k[Y] by the relative curve and Laurent factor
argument of Path4. The quotient f(Y)/q has negligible denominator
because q divides its numerator and the coefficients of f
are small. No estimate on the size of the complementary factor
is required.

For clarity, write q = G(Y). The constant term cannot vanish:
otherwise Y divides q by clearing the small coefficients, and
q = Y would contradict f(0) ≠ 0. As the numerator of f(Y)
contains q, some irreducible factor g of f vanishes there.
Coprimality with G would give a nonzero small resultant divisible
by q. Hence g divides G. Both g(Y) and any other nonconstant
factor evaluated at Y have positive log rate and negligible
denominator. Their product cannot be the prime q up to a
small scalar. This proves (3). For the sign assertion, G has
no nonnegative root and is positive at the actual positive Y
in an ordered extension. Its sign is therefore positive on
the nonnegative axis of the real closure of k.

## A full unit of new radical from each line

Start at Y and follow all positive-rate recipients in F_{j+1},
using the full power of each visited prime for its outgoing
shift. This gives a family A_Y of primes represented by
polynomials G_u(Y) over k, with G_Y(Z) = Z. Every shift

    f_u(Z) = 1 + G_u(Z)^{e_u}

is positive on the nonnegative axis, so (3) propagates and
the only polynomial with a zero at zero is the initial one.
All members have base rate at least b_Y since

    b_u = deg(G_u) b_Y.

The whole family is therefore finite, even though neither
the branching nor the supply of smaller visible primes was
assumed finite.

At least one irreducible mark occurring in some f_u is not
associate to any G_v of the family. To prove this, suppose
otherwise and write

    1+G_u^{e_u} = c_u ∏_{v∈A_Y} G_v^{m_uv},       c_u ∈ k*.

All representing polynomials are irreducible up to scalars,
and they are nonassociate by the distinct prime valuations.
The degree vector d_v = e_v deg G_v is strictly positive and
satisfies d = P d for P_uv = m_uv/e_v. As in [Escape8](Escape8.md#removing-the-copy-bounds),
conjugation by diag(d) gives a stochastic matrix. There is
a nonzero nonnegative integral left eigenvector w of P at
one, by rationality and clearing denominators. Multiplying
the equations gives

    ∏_{u∈A_Y} (1 + G_u^{−e_u})^{w_u} = ∏_u c_u^{w_u}.

On the polynomial line the left side tends to one at infinity,
so the right side is one. Evaluation on the positive axis gives
a strictly larger value. This contradiction proves the assertion.

Choose one such mark g_Y. By (2) it contributes log radical
rate at least b_Y, and all its support apart from negligible
coefficient errors divides a shift in the family. Every visible
internal prime q in that support is in P_{j+1}. Indeed if
q belonged to F_{j+1}, it would have been included in A_Y
and (3) applied to g_Y would make it associate to that very
mark. Otherwise its valuation detects g_Y(Y) ∈ F_{j+1}, as
required. Neither the number nor the multiplicities of the
other primes in the shift matter.

## Summation without a uniform dimension bound

Fix levels j through l, and select any finite subsets of their
P_i. The chosen marks above are pairwise disjoint in log rate.
Their total support rate is at least the sum of b_Y over the
finite selection. External primes in their union cost at most
E. Internal primes of log below δT cost at most the entire
internal radical below that threshold. For δ avoiding all
positive rates the remaining primes form a finite list, and
each belongs to P_{i+1} for its corresponding selected level.
Thus, by letting δ decrease to zero and taking the supremum
over the finite selections,

    Σ_{i=j}^l B_i ≤ E + D + Σ_{i=j}^l B_{i+1}.

This gives B_j ≤ E+D+B_{l+1}. Since Σ B_i is finite, sending
l to infinity proves (1). All marked products, witnesses and
uses of the curve argument were at fixed finite dimension
before this last summation.

One can also take j = 0 and retain all distinct irreducible
marks of all the families at that level which were not
absorbed by family members. If their total degree-weighted
rate is M₀, exactly the same proof gives M₀ ≤ E+D, since
the later levels still contribute at least B_i each.

## What remains at fixed exponents

There is a separate structural conclusion even if there is no
starting power of diverging exponent. Assume E = D = 0. For a
visible p put

    m_pq = ν_q(X_p+1)       (q ∈ P).

These are nonnegative integers of fixed value along the
ultrafilter. Define a finite residual for each finite S ⊂ P by

    d_{p,S} = (X_p+1) / ∏_{q∈S} q^{m_pq}       (p ∈ S).

All these are integer sequences. Let H be the relative algebraic
closure of F₀(P). Every finite part of H admits older models
of arbitrarily small normalised slack, even when **none** of
the positive prime rates comes from a diverging exponent.
This also holds for F₀(W) with relative closure for any set
W ⊂ P closed under positive-rate outgoing edges. The following
proof is for W and includes W=P.

Choose finite S ⊂ W and form A_pq = m_pq/e_q on S. Conjugation
by the positive vector of full height rates shows the spectral
radius is at most one by the height inequalities. Equality
would give a nonzero nonnegative integral left eigenvector at
one. The multiplication argument of [Escape8](Escape8.md)
would make ∏_{p∈S}(1+1/X_p)^{w_p} an integer tending strictly
from above to one. Thus the radius is below one on every finite
S, with no uniform separation asserted. The matrix

    diag(X_p/(X_p+1)) − A

is invertible, since on the actual sequence its determinant
tends to det(1−A) ≠ 0. Taking logarithmic differentials of
the residual equations shows that all p ∈ S are algebraic
over k(d_{p,S} : p ∈ S). Indeed these equations force all
dlog X_p to vanish over that field by the displayed matrix.

The **union** of the prime supports of the d_{p,S}, measured
in log rate, is at most Σ_{q∈W outside S} b_q. No factor
|S| is needed. To see it fix a base-rate cutoff and use closure
under outgoing edges for the finitely many larger primes.
Then let the cutoff decrease, using E = D = 0. Thus one can
start over the saturated F₀ base, choose a transcendence
basis from the residuals and use its axes. The added truncated
count is at most that single tail sum. Adjoin the remaining
coordinates by finite extension. Any specified finite data
from the relative closure are included after taking S large
enough and including finitely many older coefficients.
Enlarging the boundary, as usual, preserves this slack bound.
Since Σ b_q is finite this proves the assertion.

In particular the layer argument can also start from any
such closed subsystem in place of F₀. In applying (2), its
slack and the loss in each marked support calculation can
be made arbitrarily small for the same finite list. The
logarithmic derivative comparison for two dependent primes
has arbitrarily small height rate, hence gives the same
monomial relation. For (3) use directly the version allowing
arbitrarily small slack in Path5. Accordingly a visible
prime detected by this larger field already belongs to that
field. This conclusion by itself does not put the entire
field in k(U).

### Why the finite proof does not pass directly to a limit

The residuals d_{p,S} need not belong to U for **any** fixed
S. A tail budget tending to zero only after S increases does
not justify applying the exact finite étale torus classification
at a fixed stage. Nor does an infinite transition matrix have
a finite nonnegative integral left eigenvector just because
its finite truncations have spectral radii tending to one.
No uniform bound on the degrees or on the sizes of the lists
in the finite proof has been used here.

There is also a simple obstruction to dropping all radical
restrictions from the list version of Escape8. Take 2^a and
all odd primes up to 2^a+1, the odd primes with exponent one.
The successor of 2^a has all its prime factors in the list,
and the odd factors of an odd successor are at most
(2^a+2)/2. The external radical is zero for every a ≥ 2
although the maximum repeated height is a. This example
does not satisfy the unitary perfect identity. It shows
that the external radical alone cannot control arbitrary
growing lists.

For unitary perfect numbers the external radical of the
full list is zero. When the total radical is O(a), any
positive-rate first-layer mass therefore forces at least
the same rate of radical outside every fixed number of
largest bases. The argument leaves the case of appreciable
diffuse radical, the purely toric descendants and components
not reached at finite depth. It is not a finiteness proof.

## Finite controls

For the fixed-exponent residual equations one can check strict
spectral radius directly on actual finite lists of odd primes,
even before taking rates. The vector with entries log X_p
is positive and A sends each entry to at most
log((X_p+1)/2) < log X_p in its corresponding row. All
positive-rate primes are eventually odd.

An inline Python check used the five base sets
(3,5,7,11), (3,5,11,13), (3,5,7,17), (5,7,13,19) and
(5,11,19,29), with every exponent from one through five.
Exact fractional determinants det(1−A) were positive in all
3,125 cases, including 679 with an internal column exceeding
its available exponent. Integer factorisations checked the
closed-list example for 2 ≤ a ≤ 16. The interval telescoping
inequality was checked on 699,840 intervals of six-level
lists with entries 0,…,5 and losses equal to the positive
parts of the successive drops. These are arithmetic checks,
not validation of the height inputs.
