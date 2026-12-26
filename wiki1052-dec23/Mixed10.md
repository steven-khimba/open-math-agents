# A monotone 2-adic coordinate on the forward paths

**Conditional result for review.** Use the one-variable polynomial
description and the conservation of visible payments in
[Rotation9](Rotation9.md), with all the hypotheses and external
inputs there. In particular a = ν₂(n) tends to infinity and the
odd log radical divided by a is bounded and tight. This note does
not assume any extra bound on the degrees or the subdivisions.
Logarithms are binary.

Take the natural forward walk from P = 2^a. For each visited odd
prime u let e_u be its exponent, b_u its base log rate, H_u = e_u b_u
and d_u,N_u its polynomial degree and subdivision index. Put

    h_u = 2^{ν₂(e_u)},       o_u = e_u/h_u.

At each edge u→v after P, m_uv denotes the multiplicative order
of u modulo v, which divides 2e_u but does not divide e_u.
Call this an order of 2-power type if m_uv = 2h_u.

**Dichotomy.** Almost surely on an infinite natural walk at least
one of the following holds.

* There are infinitely many edges of 2-power type. Along those
  edges Σ 1/h_u < ∞, whereas along all steps Σ 1/o_u = ∞.
* For one fixed slope s from a countable list determined by the
  visible prime polynomials (possibly s = 0), the profinite
  shift a−s has unbounded divisibility in the precise sense
  below. On all sufficiently late visits v some rational
  0 < λ_v ≤ b_v satisfies

      λ_v(a−s) ∈ ℤ,      Σ_visits λ_v < ∞.                           (1)

Here s is a sequence of nonnegative rationals with a fixed
bounded denominator and s = o(a), possibly unbounded in the
ordinary absolute value. Integrality in (1) is along the
ultrafilter for each fixed visit. Choose any fixed c > 0
clearing the denominators of s. If D_v is the reduced
denominator of λ_v/c, the integers D_v divide c(a−s) and
Σ 1/D_v < ∞. In fact 1/D_v ≤ λ_v/c. Thus the divisibility
does not merely involve a single fixed modulus.

In the second alternative the same slope occurs on roots of
every sufficiently late polynomial on that path. In particular
if all visited exponents have bounded 2-part, only the second
alternative is possible. If in addition a−s has bounded
divisibility for every slope in the list, no such path family
can exist. The slope shifts other than zero cannot in general
be replaced by zero in this argument.

## Root slopes and arbitrary subdivision

Write the representative of an odd vertex as

    u = F_u(2^floor(a/N_u)),      F_u ∈ k[X],       deg F_u = d_u.

All its coefficients are rational sequences of height o(a).
Its constant term c_u is a 2-adic unit. Indeed the evaluated
nonconstant terms have order at least a/N_u−o(a) and u is odd.
Also c_u ≠ −1 by the positivity in Rotation9.

For each actual rational polynomial take the multiset of
its roots α over an algebraic closure of ℚ₂ with the usual
normalised valuation. Define the slope of a root to be

    s = (a mod N_u) + N_u ν₂(α).

Sort the finite list along the sequence and identify equal
slopes on the ultrafilter. They are rational sequences of
bounded denominator and absolute value o(a) by the Newton
polygon, since every nonzero coefficient has order o(a).
Equivalently at least two terms of minimum valuation at
a root tie. Give each distinct slope s mass

    λ_u(s) = #{roots at s with multiplicity}/N_u.

Then Σ_s λ_u(s) = b_u. The multiset with these masses is
unchanged by any refinement N' = j N_u. Indeed the polynomial
becomes F_u(2^l X^j), where l = floor(a/N_u) − j floor(a/N'),
and a lifted root has valuation (ν₂(α)−l)/j. Each root has
j lifts counted with multiplicity.

The product of all roots of one valuation is rational over ℚ₂
by Galois invariance of the valuation. Consequently if k_s
is the number at that valuation, k_s ν₂(α) is an integer.
This proves the basic restriction

    λ_u(s)(a−s) ∈ ℤ.                                                 (2)

The assertion can also be read from the integer endpoints of
the corresponding side of the Newton polygon. The shift P+1
has just slope zero and mass one.

## The exact distribution across an odd shift

Use the same N = N_u for outputs of F = F_u and let r be
the greatest slope of F. For any primitive root of unity ζ
of order m dividing 2e_u but not e_u, consider F−ζ over
the algebraic closure of ℚ₂. The following rules hold.

1. Below r its root multiset of slopes is unchanged from F.
2. If m is not 2h_u its entire multiset is unchanged.
3. For m = 2h_u, the remaining mass formerly at r moves
   only to slopes ≥ r, with a nonzero part strictly above r.

To see this take a variable t denoting a proposed slope and
assign X the valuation (t−(a mod N))/N. The minimum weighted
coefficient valuation of F equals

    min_i {ν₂([X^i]F)+ i(t−(a mod N))/N}
         = Σ_s λ_u(s) min(0,t−s).                                   (3)

This follows by factoring F = c_u ∏(1−X/α) and multiplicativity
of the minimum valuation, or by the Newton polygon. For t < r
the right side is strictly negative. Replacing the unit c_u
by c_u−ζ of nonnegative order has no effect there. The breaks
and slopes of (3) therefore give rule 1, with no possible loss
of root mass below r. For t > r every nonconstant term has
strictly positive assigned valuation. The reduction of ζ is
one exactly when its order is a power of two: its odd part
retains its order in characteristic two. Thus c_u−ζ is a unit
for m ≠ 2h_u, and otherwise has strictly positive order.
In the latter case c_u−ζ is nonzero since c_u is positive
rational and ζ ≠ 1. The minimum for t > r then increases
strictly above zero before stabilising at this positive
constant. This proves the other two rules. All comparisons
can first be made on an individual polynomial and then
passed to the fixed finite lists of slope sequences.

Multiplying over primitive ζ, the total mass for order m
is φ(m)b_u. Only the order 2h_u can move any mass upward.
The increase in the first moment of slopes for the whole
shift F^{e_u}+1 over e_u copies of F is exactly

    ν₂(c_u^{e_u}+1) = ν₂(u^{e_u}+1).                                (4)

Indeed the leading coefficients agree and one uses the
constant terms in the product of roots. The second equality
holds since the order of the nonzero small constant is o(a)
and the remaining terms have order ≥ a/N_u−o(a).
This is an identity of sequences, without taking a real
limit of potentially unbounded slope values.

## No missing slope mass in the limiting equations

For each actual visible edge write n_uv = ν_v(u^{e_u}+1).
In a common refinement the target polynomial to the power n_uv
divides Φ_{m_uv}(F_u). Indeed the target polynomial remains
irreducible on every fixed refinement by evaluation at the
prime, as in Rotation9. A nonconstant factor would have a
numerator of positive rate and negligible denominator.
The polynomial multiplicity equals the valuation on actual
evaluation: after removing that power, the coprime quotient
has nonzero resultant with the target, so cannot contribute
another copy of the large prime. Small coefficient denominators
cannot remove a copy. Distinct targets are nonassociate by
their different prime supports. This argument works
simultaneously for every finite subset of successors.

Thus for each order and each slope the sum of incoming target
root masses multiplied by n_uv is at most the corresponding
mass of the order polynomial. Every actual visible target slope
occurs among the finitely many output slopes, regardless of
the refinement. The total over all targets is H_u by the
tightness and conservation argument in Rotation9, exactly
the full degree mass. Hence **all the individual inequalities
are equalities**, even if infinitely many targets occur. The
same proof at P+1 gives only zero slopes at the first primes.
By the three rules all slopes on reachable rows are now
nonnegative.

For a more precise jump count define g_u to be the least
positive i attaining the minimum in (3) at t = r. This is
well-defined since a nonconstant term ties at the last break.
Put k_u = N_u λ_u(r), the number of roots at the maximum.
Just to the right of that break the minimum for F−ζ, when
the order is 2h_u, has slope g_u/N_u: the constant term
is strictly higher and the least positive tied degree wins.
Thus exactly g_u of its roots have moved strictly higher.
Here 1 ≤ g_u ≤ k_u. For the whole shift the upward mass is

    J_u = h_u g_u/N_u.                                                (5)

## Coupling to the natural walk

At a visible vertex u create states (u,s) of outgoing mass
e_u λ_u(s). For each edge u→v and target slope t insert mass
n_uv λ_v(t) from (u,min(t,r)) to (v,t), where r is the
maximum at u. The slope rules and conservation just proved
give the specified outgoing total at every state. At P use
one state of mass one and slope zero. Incoming mass at a
state is at most its outgoing mass by the original column
budgets. Follow edges proportionally to their weights.

The path after forgetting slopes is exactly the uncancelled
natural walk in Rotation9. More strongly, conditional on any
finite vertex history ending at u the slope distribution is
λ_u(s)/b_u. Indeed the assertion starts with the first primes.
On choosing a transition to (v,t) the current slope is
uniquely specified, so the joint probability of that choice
given the vertex history is n_uv λ_v(t)/H_u. Summing over
t, and conditioning on v, proves both assertions inductively.

The resulting slope process is nondecreasing. Its probability
of a strict rise given the vertex history is g_u/(d_u o_u)
by (5). With the slope also observed, the conditional probability
is zero below the maximum and g_u/(k_u o_u) at the maximum.
Consequently along the lifted walk, almost surely,

    infinitely many strict rises
    ⇔ Σ_{visits at maximum slope} g_u/(k_u o_u) = ∞.                 (6)

This is the conditional Borel–Cantelli lemma applied to the
successive jumps. For example subtract the conditional
probabilities from the indicators, and divide each difference
by one plus the running sum of conditional probabilities
through that step. The resulting martingale has bounded second
moment by summing p_i/(1+Σ_{j≤i}p_j)² ≤ 1 in total. Convergence
and summation by parts give bounded counts when that sum of
probabilities is finite, and count asymptotic to the sum when
it diverges. The same proof in the vertex filtration and the
order mass φ(2h_u)b_u show that infinitely many edges of
2-power type occur exactly when Σ 1/o_u diverges.

Finally the expected visits to u are at most H_u by the
occupation inequality of Rotation9. Along all edges of
2-power type the expected sum of 1/h_u is bounded by

    Σ_u H_u (1/o_u)(1/h_u) = Σ_u b_u < ∞.

Also Σ_visits b_u has finite expectation since H_u is uniformly
bounded, again by Rotation9. If the slope changes only finitely
often, its eventual value s occurs on every later vertex.
Taking λ_v = λ_v(s) proves (1) by (2). The possible slopes
form a countable union of finite lists. If the slope changes
infinitely often the first alternative applies. This proves
the dichotomy also after forgetting the slopes.

## Limit of the argument

For example, bounded 2-parts of exponents would make 2-power
orders occur only finitely often on almost every path, but
there is no general upper bound on the divisibility of a−s.
Nor is there a general bound on those 2-parts. The calculation
gives a necessary restriction coupling subdivision denominators
to actual dyadic orders. It does not exclude every infinite path.

## A second obstruction from the supplier alone

A loss of a subdivision factor also admits a bound independent
of the recipient's degree. For u→v put

    r_uv = N_u/gcd(N_u,N_v),      d = d_u.

Then

    r_uv > 1   ⇒   φ(m_uv) ≤ 2d².                                 (7)

Moreover for **each** prime l the row bound is

    Σ_{v : l | r_uv} w_uv ≤ (2d²+d−1)/N_u,      w_uv = n_uv b_v.    (8)

It applies to all orders together and counts full multiplicity.
In particular losing any fixed prime has summable reciprocal
supplier degree along almost every path. This holds on both
walks of Rotation9, including the walk with cycles deleted.

Here is the algebra. Take l dividing N_u and ζ a primitive
complex l-th root. For a rational specialisation F of F_u,
the polynomials F(X) and F(ζX) are distinct by minimality of
N_u. Otherwise all exponents of its nonzero terms are divisible
by l and one can absorb a bounded power of two into the
coefficients to descend to N_u/l. We specialise where all
nonzero terms remain nonzero. Consider the resultant in Y of

    F(X) F(Y) − 1,         F(ζX) F(ζ^(-1)Y) − 1.

Its degree in X is at most 2d² by the determinant formula.
It is nonzero. Indeed if it vanished identically, for each x
outside a finite set there would be a common solution y.
Approaching any complex root β of F by such x forces |y|→∞
since F(y)=1/F(x). Then

    F(ζx)/F(x) = F(y)/F(ζ^(-1)y) → ζ^d.

The ratio therefore has neither a pole nor a zero at any
root of F, so F(ζX) is a constant multiple of F(X). Comparing
at zero gives equality, a contradiction.

Consequently there are at most 2d² distinct points z satisfying

    |F(z)| = |F(ζz)| = 1,                                         (9)

since one can put Y equal to the complex conjugate of z.
For any finite collection of targets losing l, use a common
refinement N and write the supplier as F(cX^j) with j=N/N_u
and c a positive power of two or one. Each target has the
form G_v(c_v X^(N/N_v)). Its roots are invariant under all
rotations of order dividing N/N_v. Under X ↦ cX^j these
rotations induce all rotations of order dividing r_uv, by
the formula for the order of the image of a cyclic group.
The images z of all target roots thus satisfy (9).

In particular for a single target we can take all the rational
conjugates of one root and project them. Their images under F
include every primitive m_uv-th root, since the specialisation
is rational and the target divides the order polynomial.
Each conjugate gives a point satisfying (9) by the same rotation
argument. This proves (7) without requiring the resultant to
have rational coefficients.

For (8), among all roots of F^e_u+1 the excess multiplicity
above one is at most d−1 by differentiation. All z here are
nonzero, so each has j distinct preimages, each of unchanged
multiplicity. The simultaneous target divisor therefore satisfies

    Σ_v n_uv d_v (N/N_v) ≤ j(2d²+d−1).

Dividing by N and exhausting finite collections proves (8).

By the edge occupation bound and (8) we now obtain

    E Σ_{steps losing l} 1/d_u ≤ 3 Σ_u b_u ≤ 3C.

This holds simultaneously almost surely as a finiteness
statement for every fixed prime. In fact for any nonnegative
weights A_l on primes the same proof gives

    E Σ_{steps u→v} (Σ_{l | r_uv} A_l) /
                     (d_u (1+Σ_{l≤2d_u} A_l)) ≤ 3C,

using r_uv ≤ 2d_u from Rotation9. For instance loss of any
prime costs a summable 1/d_u² even with all primes allowed.

Finally on the natural walk, almost surely for every ε in
(0,1), all but o(L) of the first L odd steps satisfy

    d_u ≥ L^((1−ε)/2)     or     N_u | N_v and d_v > L^(1−ε).

Indeed the proof of the last section of Rotation9 bounds the
exceptional count for φ(m_uv) ≤ 2 L^(1−ε) itself, using only
the sum of row payments for those orders. Apply (7), then
φ(m_uv) ≤ d_v when r_uv=1. For losses of a fixed prime the
supplier degree is even greater than L on all but o(L) of
the first L steps, by summability of the reciprocal degrees
on those losses. These restrictions still allow unbounded
supplier and recipient degrees.

## Finite algebra checks

As a check on the slope calculation, exact rational Newton
polygons for the following polynomials and the sixteen even
orders from 2 through 32 gave 160 comparisons, including 32
with more than one input slope and 50 with strict rises.

    1+X,  3+2X+X²,  3+4X+3X³,  1+2X+X²+4X⁵,  5−3X+X²,
    (1+5X+3X²)/7,  1+X⁴+X³,  3+3X+4X²,  7−4X+8X⁴,  (3−2X+X⁴)/5.

The check formed Φ_m(F) and compared root counts below the
highest input slope, the number above it, and the change of
first moment against the valuation at zero. Separately, for
the supplier list in [check_rotation9.py](check_rotation9.py)
and the same sixteen orders, the gcd of coefficient parts
grouped by exponent modulo l isolates the largest divisor
invariant under rotation of order l. For primes l≤2d with
noninvariant input there were four nonconstant gcd cases.
All passed (7) and the aggregate multiplicity bound. For l=2
the squarefree parts divided the indicated nonzero resultant.
These are finite algebra checks only.
