# A height gap for rational functions on a terminal surface

**Proposed conditional result.** Use the rational-point truncated
Vojta inequality and the [height convention over the small field](ReturnSurface.md#a-height-convention-over-a-small-coefficient-field).
The argument below is a geometric deduction requiring independent
review. It uses no height inequality in a finite residue field.

Consider [the backwards path](Path5.md) with terminal x = q₀,
height rate b = lim log x/a and c = lim ν₂(x+1)/a > 0. Write
k for the small field and h* for rational height divided by a
and passed to the ultralimit. The primes q_i have positive
rates tending to zero. Assume every infinite subset includes
a prime transcendental over k(x), as in Path5. Logs are binary.

There is an integer coordinate w, algebraically independent
of x over k, with arbitrarily small positive rate h, such that

    f ∈ k(x,w) ∖ k    implies    h*(f) ≥ h(c−h−δ)/(2(b+h)) > 0,     (1)

where δ > 0 may be chosen arbitrarily small subject to h+δ < c.
The coordinate w can be taken to be a late path prime y, or
y+ℓz for ℓ in {1,2,3} with z a still later prime. Thus **each such
rational function field contains only finitely many path primes**. In
rank two the entire path field is algebraic over each such field.
This rules out equality with it. An arbitrary algebraic extension
is a separate issue.

## Why reduction by itself does not give a new backwards path

For any fixed earlier moving prime p of positive rate, in rank
two the residues of the late primes have transcendence degree one
over k by [Rank6](Rank6.md). But the equations defining their
curve need not hold on the rational representatives. In fact if
two late primes y,z are independent, their residue equation G
has deg_y(G) b_y + deg_z(G) b_z ≥ b_p. There is no bounded-degree
curve to which one can apply the one-pole argument of Path5 as
the primes get smaller. The calculation below keeps the original
rational representatives and treats finite reductions via the
intersection costs on a surface.

### A residue restriction that works over finite extensions

Fix a moving path prime p, including possibly x itself. Let L be
any subfield of the sequence field finite over k(p). The residue
degree d of L at the moving valuation is finite, at most [L:k(p)].
Indeed the residue field of k(p) is k, and lifting independent
residues gives independent field elements by scaling coefficients
to minimum order zero. Here the order of p itself is one.

Take **any finite list** of integral sequences u_j, independent
as vectors over k, whose maximum height rate is strictly below
b_p/d. Then these vectors are linearly independent over L.
Otherwise normalise a nontrivial relation over L to minimum
coefficient order zero, and reduce modulo p. Take the field
norm of the resulting nonzero linear form, with its variables
still formal, from the residue field of L to k. It gives a
degree-d polynomial vanishing at the residues of the u_j.
Its value on the original list has negligible denominator and
height rate strictly below b_p, so the value vanishes identically.
But the polynomial is a product of nonzero linear forms over
an algebraic extension of k. Linear independence over k persists
there because k is relatively algebraically closed in the sequence
field and characteristic is zero. This is a contradiction.

In particular this applies simultaneously to all monomials in
a finite independent list of late prime bases of weighted degree
strictly below b_p/d, using their base rates as weights. No
bound on the number of such monomials is needed.

For rank two, let E be a fixed finitely generated subfield of the
path field containing k(p), of transcendence degree two over k.
If infinitely many path primes y lie in E, then

    [E:k(p,y)] → ∞                                                   (2a)

along them, omitting the finitely many dependent with p. Indeed
any given rank-one class is finite by Path5. For y,z in E
independent over k and each independent of p, put
D_y = [E:k(p,y)] and D_z = [E:k(p,z)]. The irreducible relation
between y and z over k(p) has y-degree at most D_z and z-degree
at most D_y, by taking minimal polynomials in the two directions.
The preceding linear independence with L = k(p) gives

    D_z b_y + D_y b_z ≥ b_p.                                        (2b)

Fix z of arbitrarily small positive rate first. All but finitely
many y are independent of z. As b_y → 0, (2b) forces the lower
limit of D_y to be at least b_p/b_z, proving (2a). This applies
even if E is a fixed finite cover of a rational surface.

## Choosing the second coordinate

Put v = lim ν₂/a. This is a valuation trivial on k. Choose a
prime y independent of x, of rate 0 < h < c. For every prescribed
δ > 0 we can choose w as above, with rate h, so that either its
residue at v is transcendental over k or, for the minimal polynomial
A of that residue over k,

    v(A(w)) / deg A ≤ δ.                                             (2)

If the residue of y is transcendental use w = y. Otherwise write
d for the degree of its residue and α for the unique lift of this
residue algebraic over k in the henselisation. The lift exists by
separability and Hensel's lemma. Put s = v(y−α) > 0. Choose z
of rate h_z strictly below h with d h_z < δ. If its residue is
algebraic of degree e, let β be the analogous lift and put
t = v(z−β). Then t ≤ e h_z by applying the minimal polynomial to z.
Indeed its evaluated height rate is at most e h_z, and the other
linear factors have value zero. If t ≥ s and e is large, this
last estimate by itself need not make t small.

For ℓ in {1,2,3} consider w = y+ℓ z. At most one choice makes w
algebraic over k(x), as any two together recover y. When z has
transcendental residue, all choices have transcendental residue.
Otherwise the degree D of the residue of w satisfies e ≤ d D by
the residue field compositum. The algebraic lift is α+ℓβ.
If s ≠ t then v(w−α−ℓβ) = min(s,t) ≤ e h_z. If s = t,
cancellation is possible for at most one nonzero rational ℓ.
Thus at least one choice avoids both exceptions.
With an admissible ℓ we get v(A(w))/D ≤ d h_z < δ, proving (2).
All these w are positive integers of rate h. The construction
uses a sum because a small positive integer can concentrate its
entire height at one algebraic residue at 2.

## The surface calculation

On the product S of the x and w projective lines mark x = ∞,
w = ∞ and x = −1. Write μ for the normalised height functional
on any smooth projective model. On S the two rulings have
μ-values b,h. Its numerical class therefore has square 2bh.
The log canonical height on the product is −h. Put

    n₁ = lim log rad(x+1)/a ≤ b−c.

The truncated count has rate n₁. Allow an arbitrary finite tower
of blowups of closed points over k, keeping the reduced inverse
boundary after every blowup. Call a centre crossing if it is an
intersection of two boundary components. At a centre of degree d
with exceptional curve E put λ = μ(E) ≥ 0. For the height class
on the new surface the change of square is

    μ_new² = μ_old² − λ²/d.                                         (3)

Indeed the new class is the pullback of the old one minus
(λ/d)E and E² = −d. Height gives a linear functional on numerical
classes here directly from the two rulings and exceptional curves,
which generate the Picard group of these successive blowups.
The class is nef because effective divisor heights have nonnegative
limits. All surfaces are over k and the same statements follow
on a splitting extension by breaking the closed points into their
conjugates.

The log discrepancy coefficient is one at a noncrossing centre
and zero at a crossing. Counts do not change under these
pullbacks. Applying truncated Vojta on the final model therefore
gives

    ∑_{noncrossing} λ ≤ n₁+h.                                      (4)

For any centre the pullback of the point in the w-line under it
dominates E, so λ ≤ d h. This also holds for a centre at infinity.
Consequently the noncrossing losses in (3) cost at most h times
their λ-sum. We refine that accounting at the real place below.

Every fixed tower and its boundary descend over finitely many
small parameters. On total models take a smooth base for those
parameters, spread out the smooth points and crossings and resolve
outside the good open. Corrections above the excluded base locus
have height o(a), as in ReturnSurface. For the local calculations
one can use integral models over the good open. Local heights
of effective divisors are bounded below up to summable constants.
At reductions in the excluded parameter locus, intersection
identities of divisors still hold with total o(a) error by
comparison with pullbacks of effective base divisors. We give
the local budget explicitly to distinguish heights with
multiplicity from truncated counts.

### Centres over infinity

Since x,w are integers, the inverse image of either infinity has
negligible total finite local cost. Thus only the real centre
can give positive λ over infinity. Initially the two boundary
values there are b,h. While the centre is a crossing, blowing it
up replaces the pair of positive values u,v by their minimum and
their difference. The loss of the product is exactly min(u,v)².
At equality the centre leaves the crossing and the remaining
single boundary value is at most h. Blowing up any other centre
has no real cost. In this calculation the loss λ²/d is bounded
above by the square of the real value even for nonsplit points.

After leaving the initial crossings, if a single component has
value u ≤ h and a noncrossing blowup has real cost λ, the new
boundary values are λ and u−λ, with zero values discarded.
They are again at most h. Subsequent crossings before the next
noncrossing step cost at most λ(u−λ) by the same product rule.
Together with λ² this costs at most hλ. Thus the total loss
over infinity, **including** its noncrossing steps, is at most

    bh + h ∑_{noncrossing over infinity} λ.                          (5)

### Crossings at finite places

Other crossings can only arise over x = −1 or above a centre
where an exceptional boundary component already exists. With the
reduced inverse boundary convention a blowup off the boundary
creates no new marked component. Thus away from infinity every
crossing lies above x = −1.

At a crossing with values u,v the reduced boundary value drops
by min(u,v), the exceptional cost. At a noncrossing step its value
does not change. At good finite primes the final reduced
boundary still charges one log of the prime for each original
contact. Write λ = λ₂ + λ_o at each of these crossings, separating
the normalised cost at 2 and that at other finite places. Then

    ∑ λ₂ ≤ c,      ∑ λ_o ≤ b−c−n₁.                                  (6)

Equivalently telescope the difference between the pulled-back
original reduced boundary and the final reduced boundary. This
difference is exactly the sum of the pulled-back crossing
exceptionals. At 2 the original local cost is c and at the real
place on this part there is no cost. At the other finite places
the original cost is b−c, of which the surviving first contacts
cost n₁. Fixed bad primes have negligible truncated weight.
Parameter reductions outside the good open have total truncated
weight o(a) by the base height. Their multiplicities in the
original boundary are retained on the upper-bound side.

For every such centre λ₂/d ≤ δ. Indeed positive local cost forces
the image in the w-line to be the closed residue point of w,
and the pullback of that point dominates E. Its local cost at 2
is v(A(w)), bounded by δ deg A ≤ δd by (2). The transcendental
case has no such centre. Using also λ/d ≤ h gives

    λ²/d = λ λ_o/d + λ λ₂/d ≤ h λ_o + δ λ.

Therefore all finite crossing losses together are at most
h(b−c−n₁) + δb. Combining (3)–(6) gives on every final surface

    μ² ≥ 2bh − bh − h(n₁+h) − h(b−c−n₁) − δb
       = h(c−h) − δb.                                               (7)

Choose δ small enough that the last expression is positive.

## From positive square to a height gap

For f ∈ k(x,w) nonconstant, resolve its map to the line by point
blowups and let F be the pullback of a point. It is nef, F² = 0
and μ·F = h*(f). Let L be the pullback of the sum of the two
rulings, so μ·L = b+h and F·L ≥ 1 by the positive bidegree of
a general member downstairs. The Hodge index inequality gives

    2(μ·F)(μ·L) ≥ μ²(F·L).

Indeed subtract from F and L their projections along μ and
apply Cauchy–Schwarz on the negative definite orthogonal space.
One can also use directly the intersection matrix with one
hyperbolic plane and the negative exceptional entries here.
Hence h*(f) ≥ (h(c−h)−δb)/(2(b+h)), proving the height gap.
The parameter δ in (2) may be reduced by a factor h/b to match
the notation in (1).

This argument controls rational functions in the chosen pair.
The height of one chosen lift to a finite cover need not bound
the height of its conjugates, which prevents a direct descent
of the same estimate by norms. The general finite-rank case
remains open.
