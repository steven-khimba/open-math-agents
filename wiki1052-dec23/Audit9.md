# A direct height proof of the discrepancy estimate in Balanced8

I found no fatal gap in the [relative curve](Balanced8.md#the-relative-curve)
or product argument conditional on the cited geometric inputs. There
is a shorter proof of the vertical estimate. It also retains a
nonnegative term that can improve the final budget. The example of
equal-rate odd prime powers in the introduction should specify
negligible log radical, for instance powers of fixed odd primes.
Equality of the real rates alone does not establish that condition.

## Absorb all the vertical zeros into a rational function

Use the notation of [Balanced8](Balanced8.md#recovering-the-degree-scale-in-the-presence-of-large-coefficients).
Take one or more classes with independent parameters over H′.
For each chosen prime coordinate q_i = P_i(T_i) write d_i for its
degree, A_i for the leading coefficient and τ_i for the real rate
of T_i. Set

    F_i = P_i′(T_i)^{d_i}/A_i,
    G_i = F_i / q_i^{d_i−1},
    δ_i = lim log₂ den(F_i)/a,

using the positive reduced denominator. The old boundary consists
of the reduced inverse image of the base boundary and all q_i axes.
On its smooth resolved model the effective log discrepancy satisfies

    R ≥ Σ_i (1/d_i) div₀(G_i).                                       (A)

In particular neither the restriction on the location of vertical
zeros of q_i nor an estimate for their heights is needed here.

Let θ be a local frame for the top log forms on the base. On the
total model the pulled-back top form

    Ω = θ ∧ ∧_i dlog q_i

has order R in the log canonical bundle. Split all P_i by a
single finite extension of the coefficient field, with branch
and bad loci exposed on the base before taking the product.
On the finite normalisation let w be a prime divisor valuation.
The log divisor of Ω there is the pullback of R, as checked below.
For each i with w(G_i)>0 choose a root r_i maximising w(T_i−r_i).
Then

    d_i w(T_i−r_i) ≥ w(q_i) − w(A_i).

Replace dlog q_i in the wedge at just those indices by
dlog(T_i−r_i). At boundary primes the new top form is logarithmic
since dlog of a rational function has at most a logarithmic pole
and the uniformiser differential occurs at most once in a wedge.
Off the boundary, A_i and q_i are units and the polynomial
coefficients are integral. Both T_i and its comparison roots are
integral by the polynomial equations, so every T_i−r_i is a unit.
Thus the replacement is regular there too.

At the generic point θ kills coefficient differentials, including
dr_i. The scalar restoring the old wedge is the product over the
replaced indices of P_i′(T_i)(T_i−r_i)/q_i. Each of these has order

    ≥ w(P_i′(T_i)) − w(A_i)/d_i − (1−1/d_i) w(q_i)
    = w(G_i)/d_i.

Consequently the order of the old wedge is at least the sum of
the positive parts on the right, with no charge for the remaining
coordinates. Dividing by the ramification index proves (A) at
each prime downstairs. The roots may be chosen separately at each
valuation. The extension used for the proof is fixed.

## The denominator gives the required height

At the moving prime q_i the valuation is trivial on H′ by the
[base calculation](Balanced8.md#properties-of-the-base). Hence
T_i is integral there. The polynomial P_i is separable, so a
Bézout identity for P_i and P_i′ over H′ shows that P_i′(T_i)
is a unit there. Since A_i is a unit too,

    ν_{q_i}(F_i) = 0,       den(G_i) = q_i^{d_i−1} den(F_i).

The denominator identity holds on an ultrafilter-large set.
Taking heights in (A) therefore gives

    lim h(R)/a ≥ Σ_i [(d_i−1) τ_i + δ_i/d_i].                       (B)

Indeed h(div₀ G_i) dominates h(G_i) up to O(1), from the two
sections 1 and 1/G_i, or by resolving the rational maps in advance.
No estimate on the heights of the polynomial coefficients is used.
Only the rational sequence on the original model enters the height
calculation. The normalisation used to prove (A) requires no lifts of
these rational points.

The old budget is at most Σ_i (τ_i−δ_i/d_i). Thus the overlap
estimate of [Balanced8](Balanced8.md#several-relative-classes-and-their-shared-support)
strengthens to

    Σ_v max(n_v−1,0) b_v + Σ_i δ_i/d_i < Σ_i τ_i.                  (C)

For a prefix with the binary terminal as chosen coordinate,
the same argument gives c/m_j + δ_j/d_j ≤ τ_j. Here m_j is the
multiplicity of q₀+1 at the binary centre. The numerator and
denominator of F_i can have large height separately. The extra
term in (C) is nonnegative, with no assertion that it must be
positive. Affine change of parameter leaves F_i unchanged since
the scaling in the derivative to power d_i cancels the scaling
of the leading coefficient.

## Base change and the relative curve

Use a geometrically integral descent with its chosen identification
after extending coefficients to H′. This ensures regularity over the
descended base field H₀ and injectivity under the designated scalar
extension. For the product the field is simply H₀(T_1,…,T_r).
A finite extension J/H₀ therefore tensors to a field. Over the good
open its normalisation is obtained by finite étale base change,
because that base change is normal with the desired generic field.
All codimension-one points of the finite normalisation lie over
codimension-one points. For a ramification index e above the
boundary, the ordinary canonical correction is e−1 in residue
characteristic zero. The change to reduced log boundary adds 1−e.
Off the boundary the cover is étale. These facts give the exact
log pullback used in (A).

The same reasoning applies to the norm construction for the
relative curve. A nonzero rational section upstairs effective in
codimension one has a nonzero norm section downstairs in the
corresponding tensor power. This follows by trivialising the
line bundle locally and using the discrete valuation norm formula.
No Galois hypothesis is needed. The genus ≥2 argument uses the
same stable-family pole check as [PathAudit5](PathAudit5.md).
For genus zero with two split poles the dlog representative is
regular off their union and the exposed base boundary.

In genus one adjoin the roots and square roots of all their
nonzero differences in one finite extension. At a boundary
valuation use the square root of a difference of least order
for the rescaling. The sum of the three roots is zero and 3
is a unit at this geometric valuation. Thus after scaling,
all roots are integral and one difference is a unit. The
discriminant becomes integral and Δ(dx/y)^{⊗12} is unchanged
as a relative tensor. When x has a pole, 2w(y)=3w(x), so
x/y is integral. Otherwise the three contacts w(x−r) are
nonnegative and at most two are positive. Their sum is 2w(y),
so the largest contact is at least w(y). This proves the
claimed logarithmic bound. Differentials of the scaling and
roots vanish after wedging with θ by separability. No
semistable-reduction assertion is needed for this case.

Finally, resolve all extra marks and the old boundary on one
model before computing the old discrepancy. Over the good
open, distinct marks in each line are disjoint after splitting,
and marks from distinct lines meet transversely. At a moving
ancestry prime the base centre is generic, so there is no
vertical contact there. At most one old coordinate axis is
met. Adding the remaining reduced marks therefore loses at
least n_v−1 copies when n_v≥1. Apply this to finite subsets
with the same final model. Its strictly positive budget gives
a fixed gap before passing to the supremum in (C).

These checks do not prove the external height conjecture or
remove the hypotheses on the coefficient field.
