# Relative rank one with a large coefficient field

**Proposed conditional argument.** Work in [Path5](Path5.md) with
the truncated height inequality and the relative pluricanonical
construction of [Path4](Path4.md). The geometric arguments below
need independent review. Write L for the rational sequence field
of height O(a), k for its subfield of height o(a), and

    β(f)=lim ν₂(f)/a,        ρ(f)=lim log₂|f|/a

on nonzero elements. Let U₀ consist of the elements of negligible
log radical in numerator and denominator with β=ρ=0. Put H=k(U₀).

**Claim.** Every infinite simple backwards path to the terminal
has transcendence degree at least two over H. More generally the
bounded radical ancestry contains no infinite set of distinct
vertices of rank one over H, even scattered across branches.
Here coefficients can have positive height rate. For example
ratios of powers of two fixed odd primes with equal positive
real rate belong to H. The result does not exclude rank two.

## Properties of the base

Both valuations are trivial on H. For any finite list of units
choose a multiplicative basis modulo k*, and apply the Euler
derivative estimates of [PrefixTorus](PrefixTorus.md) §§3–4.
Each term in a nonzero collected sum has real rate zero, hence
the sum has rate zero. At 2 all terms have β zero, and including
2 among the old places gives β zero on the sum too. Take ratios.
Let H' be the relative algebraic closure of H in L. The same
triviality holds on H' by the strict-minimum rule for a polynomial
relation. Ranks over H and H' agree.

Any finite list in H' can be modelled over ℚ with zero normalised
slack and zero boundary contact at 2. Start with small parameters
and the unit basis with axes as boundary. The log count and
binary contact vanish on scale a and the log canonical height
has rate zero. Take finite pullbacks and expose further fixed
functions on the base, resolving as needed. Nonnegative slack
and the budget rule in [Linear7](Linear7.md) preserve both zeros.
No ancestor can have a nontrivial order on H'. Otherwise expose
a witnessing function, adjoin the covered prime as an independent
line (its positive real rate ensures independence), then follow
the path to the terminal. This contradicts strict budget positivity.

## The relative curve

Take a finite list of ancestors of rank one over H'. On the
smooth projective curve C of the resulting regular function
field over H', mark the reduced union of the poles of the primes.
Descend the curve, functions and marked divisor over a finitely
generated subfield H₀ of H' with the preceding saturated model.
All data use only finitely many coefficients. One may start with
the necessary units and small parameters before taking finite
extensions within H', so that the resulting model has the stated
budget. Geometric integrality, the generating functions and the
marked divisor are preserved on extending to H'. All later
finite lists of coefficients are treated the same way.

On a smooth total model X over the base U take the reduced inverse
base boundary and the horizontal poles, resolving all maps. The
boundary can equivalently include all poles of the prime maps,
since over a suitable good open the family and the pole sections
(after splitting) are smooth and disjoint, and the complementary
bad locus has first been exposed on U. Take D to be this reduced
boundary. The extra count and binary contact are zero in rate
by integrality of all the primes.

We show that C has genus zero and one geometric pole. In every
other case some positive tensor power of

    K_X + D − π*(K_U + D_U)

has a nonzero global section, after choosing models as above.
This contradicts strict budget positivity, since the base has
zero slack and the new boundary costs no additional count or
binary contact. The following details justify the assertion.

As in [the pole comparison in Path4](Path4.md#the-pole-comparison),
one may construct the section after a finite extension of H₀,
on the finite normalisation over X. Expose the branch and bad
loci on U before constructing X. The extension is étale off D
and has exact log pullback at codimension one above D. Taking
the norm gives a section of a tensor power on X by pushing down
the effective divisor. One checks the section by wedging its
relative differential factors with a local top log frame from
the base. At a boundary valuation, logarithmic poles are allowed,
since two copies of the uniformiser differential wedge to zero.

* In genus at least two use the unmarked relative pluricanonical
  form and stable family from Path4, exactly as there. This uses
  the cited results on projectivity and bigness, without any
  assumption on variation of the original base.
* In genus zero with at least two geometric poles, split two
  of them and take dlog of a rational parameter having these
  two as zero and pole. After shrinking the good open it has
  no other zero or pole there.
* In genus one choose a point after finite extension and a
  short Weierstrass equation y²=x³+Ax+B. Use the nonzero
  invariant tensor Δ(dx/y)^12 with Δ=−16(4A³+27B²).
  It is regular on the smooth good family after shrinking.
  At any boundary valuation split the three roots over an
  extension of the coefficient field and rescale x,y by second
  and third powers of the same scalar so the roots are integral
  and at least one pair differs by a unit. One may take a square
  root of a difference of minimal valuation, the sum of the
  roots being zero. Only finitely many potential choices are
  needed. The relative tensor is unchanged by this rescaling,
  and Δ is now integral. If x has a pole then x/y has positive
  order, so (x/y)dlog x suffices. Otherwise choose a root r
  closest to x. At most two roots have positive contact with x,
  so ord(y)≤ord(x−r). Hence ((x−r)/y)dlog(x−r) works. The
  differential of r disappears on wedging with the base frame.
  This checks the log bound, including valuations over bad
  reductions.

Thus a parameter T at the unique rational pole exists, and all
the prime coordinates are polynomials in T over H'. Choose the
sign to make T positive. Its real rate τ is positive since
the coefficients have rate zero and a prime has positive rate.
For every coordinate q=P(T) of degree d, b_q=dτ, by strict
dominance of the leading term.

Each P is irreducible up to scalars. At the moving prime q
all nonzero coefficients have order zero by triviality on H',
and T is integral there. Thus exactly one irreducible factor
captures q, with multiplicity one, by evaluating the factorisation
and using ν_q(q)=1. Any further factor G would give a nonconstant
relative function G(T) whose zeros and poles in the sequence are
covered by base places. Indeed expose coefficients, leading
coefficients and their inverses on U. Away from this boundary
and fixed bad primes, T is integral by the equation for q and
the only possible numerator prime of G is q, already excluded.
At 2 the order of G is zero in rate by the same valuation argument
since β(q)=0 and β is trivial on H'. On the resolved total model
add the zeros and poles of G. The count and binary proximity
increments vanish in rate. Wedging dlog G with the base frame
gives a nonzero relative log section, again impossible.

## Recovering the degree scale in the presence of large coefficients

The important issue is that heights of coefficients need not be
negligible. For q=P(T), let A be its leading coefficient, d its
degree. Use the base product with the q-line marked at 0 and ∞,
and on X take the reduced inverse boundary D. Resolve all maps
beforehand, including any further functions needed later. Write
R for the effective log discrepancy of the generically finite
map to that product. Its local log section is the base frame
wedged with dlog q. Initial count minus log canonical height
plus binary contact on X has rate

    b_q − lim h(R)/a.

This follows from invariance of truncated count for the reduced
inverse image and zero original binary proximity. We claim

    lim h(R)/a ≥ (d−1)τ.                                             (1)

Define the rational function F=P'(T)^d/A. Its real rate is
d(d−1)τ. We show that its numerator at finite places costs at
most d h(R)+o(a). This suffices since the log numerator is at
least the log absolute value.

Expose on U the bad locus for splitting P and extracting a
d-th root of A, and the zeros and poles of the coefficients
and discriminant when nonzero. Off D the identity

    θ ∧ dlog q = (P'(T)/q) θ ∧ dT

for a local log frame θ of the base gives ord F ≤ d ord R,
since T is regular there. At a boundary divisor work on the
finite normalisation after that splitting extension. As before,
the pullback discrepancy is exact in the log bundle. Write w for
the order upstairs and choose a root r maximising w(T−r).
Then w(A)+d w(T−r) ≥ w(q). Wedge with θ to kill the
coefficient differential dr. The log form θ ∧ dlog(T−r) is
regular in the log bundle there. Hence

    d w(R) ≥ d w(P'(T)) + d w(T−r) − d w(q)
            ≥ w(F) − (d−1) w(q).

This descends by dividing the orders by the ramification index.
At a horizontal zero of q the numerator F is a unit generically
by separability. Thus on X, with V the vertical part of the zero
divisor of q,

    div₀(F) ≤ d R + (d−1) V.

Here vertical components of q=0 can be assumed to lie over the
old boundary. In constructing the model use the smooth projective
T-line over the good open where P is a polynomial map of degree d
with étale zero divisor, and expose any further bad loci on the
base. Resolutions for additional marks can be made away from
this good family by spreading out the distinct reduced points.

The sum of finite local costs of V is o(a). Indeed V is bounded
by the zero divisor of q, so only q itself can contribute beyond
bounded errors. At this moving prime every nonzero base function
is a unit, so its reduction lies in the good open. Equivalently
one can use the centre of its valuation on the base, which is
generic. This proves (1), by summing finite local heights and
using the bounded lower bound at infinity for effective R.

## The tower and the terminal

For a path q₀←q₁←… of rank one over H', apply the result to
each prefix field H'(q₀,…,q_j). Use q=q₀ in (1), and write
T_j, τ_j, d_j for the parameter, its rate and the degree of q₀.
Let Q_j be the centre of β on this curve. It is a finite closed
point because β(q₀+1)=c>0 and β is trivial on H'. If m_j is
the order of q₀+1 at Q_j, adding the reduced zeros of q₀+1
costs at least c/m_j in binary proximity on the total model.
Indeed the base centre is generic, so the local equation of
the reduced horizontal component there is a uniformiser of
the curve at Q_j up to a unit. The marking rule and (1) give

    c/m_j ≤ τ_j = b₀/d_j.

The remainder is the tower argument in [Path5](Path5.md#a-tower-of-curves-cannot-sustain-the-path).
For clarity each T_j is a polynomial in T_{j+1} since the pole
of q₀ is unique. The product of successive ramification indices
at Q divided by the successive map degrees stays at least c/b₀.
There are infinitely many nontrivial maps since τ_j≤b_j→0.
If Q_j ever has degree at least two, each subsequent nontrivial
map of degree l has ramification index r at the chosen point
satisfying 2(r−1)≤l−1 by conjugacy and the polynomial derivative.
Each such ratio r/l≤3/4, impossible.

Translate the parameter to put the rational Q_j at zero.
It still has positive rate. All prime polynomials have positive
leading coefficient and q₀ has constant term −1. Over the real
closure of H' it has a positive root. The preceding prime divides
the supplier's shift as a polynomial, by irreducibility and the
moving valuation being trivial on H'. Thus at that root the
supplier takes value −1, giving a positive root further right
and divisibility of the supplier plus one by the preceding prime.
Consequently b₀≤b₁≤…≤b_j, contradicting b_j→0.

Finally for infinitely many rank-one vertices over H', their
common relative algebraic closure inside L is admissible in the
sense of Path5. Start any finite calculation with the saturated
base for the finitely many H' coefficients, take a member of
arbitrarily small rate with its axes, and make the finite
pullbacks needed to include the prescribed list. This stays in
the relative closure. The scattered-subset argument of Path5
now places all the paths from those vertices to the terminal
inside this same rank-one extension. Finite branching gives an
infinite simple path there, already excluded.

The argument also applies with H' replaced by any relatively
algebraically closed field containing k with both valuations
trivial, provided each finite list can be modelled within the
field with zero budget and with prescribed functions exposed.
In particular one may adjoin arbitrary balanced unit parameters
together, rather than fixing a single parameter for the path.
It does not cover the whole field K in [Torus8](Torus8.md):
that field contains powers of two of positive normalised order.

## Several relative classes and their shared support

Group prime coordinates by algebraic dependence over H'. Each
class is finite by the preceding result. For a class A write
τ_A for the real rate of the parameter of its full curve. This
is independent of the affine parameter chosen because both
valuations are trivial on the coefficients. For any independent
selection of distinct class parameters over H', mark on each
class any fixed finite list of nonzero rational functions of
that parameter over H'. For a positive-rate prime v in the
ancestry let n_v be the number of selected classes on which
some marked function has nonzero order at v. Then

    Σ_v max(n_v−1,0) b_v < Σ_A τ_A.                                  (2)

Take a common saturated base for the finite data. Use a total
model mapping directly to the product over this base of one
q-line per class, with q a prime of that class. Off the old base boundary work
with the product of the good T-lines. Take as boundary there
the union of the marked sections, including the q axes.
Separate all distinct points within each line after étale base
change, by exposing bad loci beforehand. Over the old base
boundary take its reduced inverse image. The top section given
by wedging the base frame with all dlog q has nonnegative
divisor, equal to the old discrepancy plus the new reduced
marks. The key issue is to account for the new marks without
counting overlaps with the old discrepancy twice.

For the discrepancy R with *only* the old boundary (base and
q axes), the proof of (1) gives

    R ≥ Σ_A (div₀(F_A)/d_A − (1−1/d_A)V_A),

where d_A is the degree of the chosen q in that class. Indeed
at a vertical boundary valuation choose the closest root for
each coordinate with positive order of F_A, leaving the other
dlog q factors unchanged. Wedge the logarithmic forms with the
base frame as before. This sums precisely the needed lower
bounds. Over the good open it follows directly from the product
Jacobian and separability at the q zeros. The V_A have negligible
finite costs as before. Thus the old budget is at most Σ τ_A.

For the additional reduced marks E, before adding them the
count sees at most one chosen q at any moving ancestry prime
v, and the base misses v. Its reduction lies on the good
product family by triviality on the base. At least n_v distinct
coordinate marks, old or new, meet there. Their union is already
normal crossings over the good open, so the count increment is
at most h(E) minus binary proximity and minus the duplication
cost on the left of (2), up to negligible errors. This proves
(2) by strict budget positivity, first summing any finite list
and then taking its supremum with the same final model.

Consequently the crossing rule of [Linear7](Linear7.md) holds
for these larger classes. A payment from A to B with τ_A≤τ_B
must hit a prime of degree one on the full B curve over H'.
Every infinite simple backwards path makes infinitely many such
steps. The argument does not bound the number or degrees of
other members of those classes.

[Finite chart checks](check_balanced8.py) and [output](balanced8.log)
test local derivative orders in a particular family of 2,500
charts. They do not verify the general geometric argument.
