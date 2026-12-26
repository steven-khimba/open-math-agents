# Small prime sets at arbitrary fixed depth

## Result

Let H→∞. All logs are binary. For a finite, possibly moving set S
of rational primes and a nonzero rational x define

    w_S(x) = ∑_{r∈S} |ν_r(x)| log r,     l(S)=∑_{r∈S} log r.

Write h(x) for logarithmic height. Start at P=p^d, p any prime,
d→∞ and H=d log p. Follow any fixed number of steps with positive
integers x_0=P,x_1,…,x_l, all of log size O(H). Assume

    x_{j+1} | b_j (x_j+1)^B,     log b_j=o(H),                        (1)

for fixed B≥1 and positive integers b_j. If p∉S and l(S)=o(H), then

    ∑_{j=0}^l w_S(x_j+1) = o(H).                                     (2)

The depth is fixed but otherwise unrestricted. Neither the number
of primes outside S nor the complementary factors in (1) are
bounded. In particular for odd p the total exponent of 2 in
these successors is o(H). The exponent d need not be dyadic.

At the starting prime there is a different conclusion. Assume
ν_p(x_j) log p=o(H) for j≥1. Every subsequential limit of

    ν_p(x_j+1)/d                                                     (3)

is rational. In the generic-sequence proof each denominator is at most
the product of the degrees of the algebraic steps. These degrees
need not be bounded across sequences. Positive returns to p remain
possible under this conclusion.

Both results use the full [truncated Vojta inequality, Theorem A](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L249).
The external statement was checked. The proof here is a written
application, with no claim to a formal verification of the geometry.

## Keeping equality in the height inequality

Use the [generic-sequence convention](VojtaTwoSteps.md#working-with-generic-sequences).
Take a nonprincipal ultrafilter on a sequence witnessing failure.
Work over Q with the finitely generated field of the coordinates
introduced so far, embedded in the ultraproduct of Q. A smooth
projective model X with reduced normal crossings boundary D has
a generic sequence of rational points avoiding every fixed proper
closed set along the ultrafilter. On every fixed model its ample
height is O(H) by rational expressions. Thus the rational-point
case of the input, for each fixed positive error, gives

    h(K_X+D) ≤ N¹(D)+o(H),

where each finite place at which the point meets D is counted once.
The finitely many bad primes may be omitted in this count. In
local *heights*, in contrast, they must be retained. Write
λ_{D,r} for local height with respect to the absolute value
|r|_r=1/r, including the factor log r in the valuation.

Call the model saturated if

    h(K_X+D) = N¹(D)+o(H).                                           (4)

Initially take the projective P-line and boundary 0,∞. The bundle
is trivial and N¹(D)≤log p+O(1)=o(H). This is the only use of
the small radical of the starting power in obtaining saturation.

We track simultaneously the following property for the specified S,

    ∑_{r∈S} λ_{D,r} = o(H).                                          (5)

It holds initially since p is excluded. We use standard Weil
heights of fixed divisors, with the following normalisations.
Local heights of effective divisors are bounded below by constants
whose absolute sum over all places is finite. At every good prime
the local height is intersection multiplicity times log r.
Functoriality, additivity and comparisons for effective divisors
have errors bounded by summable constants. These statements apply
also on a product or a resolution with a different fixed model.

### Finite extensions and resolutions

Take a dominant generically finite morphism π:Y→X of smooth
projective models of the same dimension, with D' the reduced
inverse image of D, resolved to normal crossings. This includes
birational morphisms. There is an effective divisor R with

    K_Y+D' = π*(K_X+D) + R.

Indeed pull back top logarithmic differential forms. Locally the
pullback of a boundary parameter is a unit times a monomial in
the boundary parameters of Y, and the log determinant is nonzero
generically by characteristic zero. The counts for D' and D agree
up to O(1), by spreading out the support identity. By (4) on X
and the Vojta upper bound above, h(R)=o(H) and Y is saturated.
Also D'≤π*D as divisors, so (5) persists. If D is empty the same
argument uses the ordinary differential determinant.

### Enlarging the boundary

On a fixed resolved model enlarge the boundary from D to D+E
with no common components, still with normal crossings. Beforehand
one can resolve the union of all desired divisors using the previous
step with the old boundary only. The count increment Δ satisfies

    Δ ≤ h(E)+O(1).

In fact at good places it charges just one log r where E is met
and D is not. Formula (4) for D and Vojta for D+E give the reverse
inequality up to o(H). Thus the enlarged model is saturated.
Moreover

    ∑_{r∈S} λ_{E,r} ≤ h(E)−Δ + l(S)+O(1) = o(H).

This uses nonnegative local excess outside S up to summable
constants, and works even when S contains bad primes.
Consequently (5) persists. Parts of a new zero divisor already
lying in the old boundary are covered by (5) itself. There is
no conclusion that the whole new shift is squarefree.

In particular for **any** nonzero rational function f in the
current field we may resolve its map to the projective line and
add the remaining components of its zeros and poles. The full
pullback of 0,∞ is bounded by a fixed multiple of the resulting
boundary. Therefore w_S(f)=o(H) by (5), even with multiplicities.

### Adding the next row

Expose the shift x_j+1 as above. Then (1) gives

    w_S(x_{j+1}) ≤ log b_j + B w_S(x_j+1) = o(H).

If the new coordinate is algebraic over the current field, take
the finite extension and resolution described above, then expose
the coordinate as a rational function. If it is transcendental,
use the product with the new projective line with boundary 0,∞.
Its log canonical bundle is the pullback of the old one.
The extra truncated count is at most log b_j+O(1), since every
prime of x_{j+1} apart from the b_j support already meets the
old boundary. The local cost on S is o(H) by the displayed
estimate. This proves the induction and (2).

The proof permits any fixed list with multiple predecessors.
For example one may take x_new dividing b times a bounded power
of the product of previously exposed shifts. The same induction
works for rational coordinates if one controls both their numerator
and denominator in this way. In particular no generating assumption
about a single chain of prime powers is hidden in the proof.

## The starting prime

Here take an ultrafilter on a subsequence giving the desired limit.
For every nonzero f in the field of the current model put

    v(f) = lim ν_p(f)/d,

using the ultrafilter limit. This exists since h(f)=O(H). It is
a real valuation, trivial on Q since d→∞, with v(P)=1. Its centre
on a proper Q-model is defined using its valuation ring. On a
fixed model the local height at p of any effective Cartier divisor,
divided by H, tends to the value of its local equation at that
centre. Indeed on a projective chart choose a homogeneous coordinate
of minimum valuation among the coordinates. Ratios in that chart
have nonnegative limiting valuations, and a function invertible at
the centre has value zero. Apply this observation to a presentation
of the divisor bundle as a difference of globally generated bundles.
The finite-place metric constants are bounded independently of
the index, also when p stays fixed.

On any saturated smooth model with simple normal crossings boundary,
a centre lying in just one boundary component must be its generic
point. Otherwise blow up the centre on the open set where it is
smooth of codimension r≥2 inside the ambient variety and meets
only this component. Resolve away from this open set, using the
reduced inverse image of the boundary. The log discrepancy has
coefficient r−1 at the exceptional divisor. The lifted centre
lies there since its image is the generic point of the original
centre. Hence the discrepancy has positive limiting local height
divided by H. This contradicts h(R)=o(H) and the uniform lower
bounds at the other places.

Initially the centre is the generic point of P=0. Under a dominant
generically finite morphism as above the new centre still has
codimension one. Its closure dominates the old divisor by
functoriality of centres, and the dimensions of the two models
are equal. It belongs to the reduced inverse boundary. Enlarging
a resolved boundary adds no different component through this
generic point. Under a transcendental step with v(x_new)=0, the
centre on the product lies on the single inherited component and
away from the two new sections. By the preceding blowup argument
it is again the generic point of this component. In particular
the residue of x_new is transcendental over the old residue field
and v(x_new+1)=0. Thus a positive limiting return at any step
requires an algebraic step there.

At a codimension-one centre on a smooth model v is a scalar
multiple of the discrete order since every unit has value zero.
If m is the order of P along that divisor, the scalar is 1/m.
A transcendental product step keeps m unchanged. At an algebraic
step m is multiplied by the ramification index of this extension
of discrete valuations, at most the field degree. Consequently
all the ratios (3) have rational limits. More precisely their
denominators divide the product of those ramification indices.
The product of the field degrees is an upper bound on this product,
even when the ramification indices do not divide the individual
degrees.

One can also work with the archimedean place by taking minus the
limiting log absolute value divided by H. The triangle inequality
loses at most 1/H, so this is again a valuation trivial on Q.
At this place x_new may meet the section at infinity, so the
single-component step above does not automatically apply.

## Application to #1052

For a unitary perfect n write X_v=v^e_v. Consider any bounded
sequence of payment edges starting at an odd P=X_p with e_p→∞.
Assume the log of the missing input at each next vertex is o(H),
H=log P. That is, if v pays q, require

    log(X_q/q^ν_q(X_v+1))=o(H).

Then (1) holds with B=1 and the heights are automatically O(H)
by induction. Thus all these rows together pay o(H) bits to 2,
and also to every prime set of total log o(H) avoiding p. The
same is true for a virtual root p^d with e_p/d odd provided
the missing input is measured from that smaller payment.

On a simple path a positive fraction of H returning to p requires
a row of bounded exponent. In fact if the returning power X_v has
unbounded exponent along a further subsequence then log v=o(H)
and the projective-line case of Vojta applied to X_v+1 gives

    log((X_v+1)/rad(X_v+1))=o(H).

The payment to p would contradict this since log p=o(H).
Its limiting ratio must also be rational by (3). Neither argument
rules out a return by a bounded-exponent row. In the disjoint
trees of [BoundaryCovers](BoundaryCovers.md) returns can instead
be excluded by the choice of a vertex cover.
