# A strict threefold bound on the radical under concentration

**Proposed conditional theorem.** Use the rational-point truncated
Vojta input and written geometric arguments of [SaturatedPaths](SaturatedPaths.md),
[ReturnSurface](ReturnSurface.md) and [ReverseDepth](ReverseDepth.md).
These inputs have not been independently verified here. Logs are binary.

Fix C and k. For some η,δ>0 and all sufficiently large a=ν₂(n),
a unitary perfect n with log n≤Ca and all but at most ηa of the
a+1 binary units supplied by k odd rows satisfies

    log rad(n) ≥ (3+δ)a.

This concerns distinct primes, regardless of how large their
exponents are. There is no numerical value for δ here.

## The cut at the algebraic closure

Otherwise take a sequence with missing share tending to zero and
limsup log rad(n)/a≤3. Work in the balanced component of ReverseDepth,
using a nonprincipal ultrafilter. Each odd vertex z has fixed
exponent e_z, positive base rate b_z=lim log z/a and full weight
H_z=e_z b_z. The vertex 2 has full weight 1. All outgoing weight
is accounted for by visible edges in the component and the weights
are summable. In particular any fixed row's odd radical rate can
be calculated by summing the base rates of its visible odd targets.
Indeed after retaining a finite set of targets carrying all but
ε of its weight the omitted radical costs at most ε in the limit.

Write K for the small field of rational sequences of height o(a),
P=2^a. Put 2 and all vertices algebraic over K(P) in U. Let F
be the relative algebraic closure of K(P) in the sequence field.
Call an odd prime z **covered** if its moving valuation ν_z is
nontrivial on F. This valuation is integer valued since b_z>0
and fixed field elements have height O(a). It is trivial on K.
Nontriviality on F implies nontriviality on K(P) by algebraicity.
Any odd recipient from U is covered, as is every odd member of U.

Let J be the total weight sent from U to its complement. Then

    J ≥ 1.

Indeed take S consisting of 2 and the odd vertices reachable from
2 inside U. No such odd vertex sends positive weight to 2. On
each fixed path, the curve argument of [ThirdReturn](ThirdReturn.md)
writes P=λu^N and the primes and integer quotients as polynomials
over K in u, with u positive and of positive 2-adic value. Each
successive factor is positive at zero since the preceding shift
is positive on the nonnegative half-line and the factor has positive
leading coefficient. Its residue cannot be −1. Thus S receives at
least one unit from outside S at 2. All exits from S go outside U.
Summable balance on S gives the claim, and balance on U gives
the same J for returns into U.

## First group A and its recipients B

Let A be **all covered vertices outside U**. They receive at least
J in total. For each y in A expose a witness to coverage on the
saturated P-line with the necessary small parameters included.
The y-line with 0,∞ is free since y is transcendental over K(P)
and its prime is covered. Adding y^e_y+1 on that line forces full
new radical weight H_y by the product argument in ThirdReturn.
In particular no binary weight, repeated odd copy or covered
target can occur. For the last assertion expose the witness to
the putative target's coverage before the product step.

Distinct rows of A have disjoint visible targets. If y,z are
jointly independent over K(P), use the product of both lines
and shifts. Otherwise the logarithmic derivative argument of
[VojtaJoint](VojtaJoint.md) gives z^m y^h in F for some m>0 and
integer h. Indeed on the product with the y-line before adding
its shift, z is algebraic and its support already covered.
The ratio of log forms gives (y∂z/∂y)/z in K, and the norm
argument makes this rational and gives the asserted monomial.
At a shared target r both y and z reduce to roots of unity of
bounded order. Thus a fixed positive power of that monomial minus
one has positive r-order. It is nonzero by unique factorisation,
contradicting noncoverage of r.

Write B for the union of their visible recipients. We obtain

    Σ_B b_z = Σ_A H_y ≥ J.

Separately the visible recipients of P alone have base sum one
by saturation on the P-line with the shift P+1. They belong
to S or A. Consequently

    Σ_{odd S} b_z + Σ_A b_z ≥ 1.

This avoids any squarefreeness assumption for the other U rows.

## No return from B to U

Take y in A paying z in B. If z is transcendental over K(P,y),
its prime is covered on the model with the y shift. Every odd
member of U is already covered there after exposing its witness.
The independent z-line and shift thus exclude any return into U,
including the binary payment.

Otherwise [ReturnSurface](ReturnSurface.md) gives z=G(y) with
G a nonconstant polynomial over K and G(0)>0. To apply its proof
with this y, replace P+1 on the P-line by the reduced zeros and
poles of a fixed rational witness in K(P) for coverage of y,
together with 0,∞. Resolve with the coefficient parameters first.
Saturation persists by boundary enlargement and the y support
is covered. On the generic curve over K these are just finitely
many points. On the product the Euler field y∂/∂y is still
logarithmic. On the finite cover μ(K_surface)<0 still follows
from the extra archimedean cost of P=∞ as in (3) there. Thus the
same negativity and interpolation proof applies to the factors
of y^e_y+1. Positivity at zero follows by factorisation on the
nonnegative half-line. The residue of y at 2 is transcendental
over K by the saturated product centre argument, ruling out
positive binary weight. If an odd r in U divides G(y)^e_z+1,
apply the polynomial extension in [ThirdReturn](ThirdReturn.md)
to r and its integer quotient, on the same type of surface.
The product polynomial has nonzero constant term. This gives
r in K[y], necessarily nonconstant, contrary to r in F.

## A bound on payments to U from any outside row

For every z outside U, write L_z for its weight sent to U.
We claim

    L_z ≤ b_z.                                                       (1)

Follow a finite visible path from 2 to z. Find the first prefix
over whose field z becomes algebraic, using K and P from the
start. The final addition y of this prefix is transcendental
over the preceding field M and z is algebraic over M(y) but
transcendental over M. This includes y=z. Construct the saturated
model of M along the path and expose the shift covering y. Also
expose witnesses in K(P) for any desired finite list of odd
targets in U. All necessary data descend to finitely many small
coefficients as in ThirdReturn. Adjoin the y-line with 0,∞ only.
Set D=y∂/∂y fixing M and extend to the algebraic extension.
Then Dz is nonzero by separability and the minimal polynomial
argument for constants.

Here are the local estimates needed for (1). For f=z or z^e_z+1
resolve the finite cover and f, with reduced inverse boundary
and additional reduced zero and pole components E. The log form
ratio of [ThirdReturn](ThirdReturn.md) gives at each place l

    log⁺ |Df/f|_l ≤ λ_{R+E,l}+O_l(1),

where the discrepancy R has negligible height and h(E) equals
the increase in truncated count up to o(a). Thus at the old
contacts and at 2 and infinity the total positive log cost is
o(a). Indeed the new good contacts already use the full height
of E up to o(a), and the fixed prime 2 costs at most one bit in
the count. For f=z the first log of each new good contact is
cancelled by the zero in z, giving log den(Dz)=o(a), exactly
as in [RateReturn](RateReturn.md). At infinity log|Dz|≤log z+o(a).

For f=z^e_z+1 each chosen target is an old contact, or is 2.
Since Df=e_z z^(e_z−1) Dz and z is a unit at these targets,
Dz has at least the corresponding orders of f up to total log
loss o(a), including the bounded cost of e_z. Its numerator has
log at most log z+o(a). This proves (1) first for any finite
selection, hence for the full sum. The argument does not require
z to be a direct child of y.

## Summation and strictness

Let T be the vertices outside U sending positive weight to U.
They are disjoint from A and B. Hence

    Σ_T b_z ≥ Σ_T L_z = J.

The odd members of S, A, B and T are disjoint. Together they
contribute at least 1+2J≥3 to the radical rate. If the total
is at most three then every odd member of U lies in S, since
each omitted vertex costs a strictly positive rate. In particular
there is no positive binary supplier in U.

Now J=1 and U=S. The exterior binary payments alone already
account for one unit, so there is **no** exterior payment of
positive weight to an odd member of U. Choose any positive binary
supplier z, which exists by concentration. Since equality forces
L_z=b_z, we have lim ν₂(z+1)/a=b_z, using oddness of e_z.
This rate is rational by [SaturatedPaths](SaturatedPaths.md)
along a finite path from P. Write it m/d. Then

    (z+1)^d / P^m ∈ K,

since both the odd cofactor of z+1 and the residual binary power
have height o(a). Thus z is algebraic over K(P), contradicting
z outside U. This completes the limiting argument.

In particular log(n/rad(n))≥a−1 gives a strict fourfold size
bound as a corollary. The radical statement keeps the entire
additional cost of repeated odd factors available. It gives no
uniform control of the regime log n/a tending to infinity or
of binary payments distributed over unboundedly many suppliers.

[Lean](RadicalLayers.lean) checks only the derivative cost bookkeeping,
the ledger and its equality cases and the final height arithmetic
([axioms](RadicalLayers.log)). The geometric comparisons, summation
over the component and the limiting argument are written deductions.
The size hypothesis is used in importing the balanced component.
A bound on each individual prime power alone would not justify
summing the cut identity over an infinite set.
