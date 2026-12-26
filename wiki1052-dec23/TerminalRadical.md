# A radical premium for one positive binary share

**Proposed conditional theorem for Erdős 1052.** Use the rational-point
truncated Vojta input of [SaturatedPaths](SaturatedPaths.md), including
the written surface deduction [ReturnSurface](ReturnSurface.md).
Neither the external proof nor this geometric application has been
independently verified. All logs are binary.

For a unitary perfect n write a=ν₂(n), P=2^a, X_p=p^e_p for
the full powers and t_p=ν₂(X_p+1) for odd p. For every ε>0
there is δ>0 such that for sufficiently large a,

    t_z ≥ εa   implies   log rad(n) ≥ 2a + t_z + δa.                 (1)

There is no bound on log n and no restriction on the other suppliers
to 2. In particular a single share tending to one forces a strict
threefold radical bound without the forest exception of
[RadicalForest](RadicalForest.md). This last conclusion concerns
one near-total supplier. Several smaller shares cannot be added
using (1).

## Setting up a putative equality

Otherwise pass to a nonprincipal ultrafilter with a tending to
infinity and log rad(n)≤2a+t_z+o(a). Use K for the small field
of rational sequences of height o(a) in the field of height O(a).
All limits below are ultralimits. Write

    b_p=lim log p/a,   c_p=lim t_p/a,   s_p=b_p−c_p,   c=c_z≥ε.

Every individual log X_p is O(a), uniformly, by the line case of
the input applied to X_p+1 since rad(X_p(X_p+1)) divides rad(n).
Any p with b_p>0 thus has fixed exponent in the ultrafilter.
Always t_p≤log(p+1), by parity and the odd exponent identity.

Call the primes dividing P+1 seeds. They contribute 1 in radical
rate by the line inequality at P. No seed is 7 modulo 8.
At such a prime p, 2 is a quadratic residue and its order divides
the odd integer (p−1)/2, impossible since 2^a reduces to −1. Thus t_p≤2 for
every seed. The number of all odd primes is o(a) by the factorial
bound on their product. The seeds therefore contribute o(a)
binary copies. Since Σ t_p=a+1, the total surplus log p−t_p
outside the seeds is at most ca+o(a). Negative parts together
are at most Σ log(1+1/p)=o(a). Hence for **every** fixed finite
set of distinct nonseed rows,

    Σ s_p ≤ c,                  s_p ≥ 0.                              (2)

Here and below the final inequality refers to limiting rates.

Write u→v when v divides X_u+1. The chosen z is not a seed.
Every odd prime on any fixed odd path to z has positive base
rate. Otherwise restart at the last zero-base prime. Its full
height is comparable with a by the next payment, its exponent
tends to infinity and all subsequent exponents are bounded.
[SaturatedPaths (2)](SaturatedPaths.md) with prime set {2}
excludes the positive terminal share. A seed cannot supply z
by [ReturnSurface (2)](ReturnSurface.md).

## Two-prime estimate

For any y→z on this ancestry with b_z<2c, we claim

    s_y ≥ c.                                                         (3)

If y,z are algebraically independent over K, use the product of
the y-line with sections 0,∞ and y^e_y+1=0, and the z-line with
0,∞,−1. The log canonical height has rate e_y b_y+b_z.
The odd count costs at most

    b_y + e_y b_y − c_y + b_z − c.

Indeed z is already counted in the y shift, both binary powers
cost together at most one bit in the full count, and e_z is odd.
This proves (3) directly.

Suppose they are dependent over K. Take the smooth projective
curve with function field K(y,z). Let D be the reduced union
of the poles of y,z and let E be the reduced zero divisor of
z+1, removing components already in D. The curve height functional
is degree times λ=b_z/deg(z)>0, where deg(z) is the degree of
the map to the line. This follows by comparison with multiples
of the pullback of a point using Riemann–Roch in both directions,
as in [VojtaChildren](VojtaChildren.md). All data descend through
finitely many small parameters. Vertical errors are o(a) by
the height convention of [ReturnSurface](ReturnSurface.md).
In applying the total-space inequality, the generic log canonical
bundle restricts to that of the curve up to the canonical line
of the coefficient field. One can spread a smooth proper curve
with the marked points over an open of the parameter model and
resolve away from that open.

The D count is negligible since both values are integers.
For E the count is at most its height minus its local cost at
2 up to o(a). Thus truncated Vojta gives

    (2g−2+deg D) λ + lim λ_{E,2}/a ≤ 0.                              (4)

The local cost of D at 2 is negligible by the pole maps. The
positive order of z+1 therefore occurs on E. More precisely,
the valuation lim ν₂/a is trivial on K and nontrivial on the
curve field. It is a positive multiple of order at a closed
point Q by smoothness and properness. This point is not a pole
of y or z. If m=ord_Q(z+1), then the reduced cost in (4) is
c/m, by a local equation at Q as in SaturatedPaths. Consequently
g=0, deg D=1 and c≤mλ. Since b_z<2c, we have

    deg(z) < 2m,                  m deg Q ≤ deg(z).

Hence Q is rational over K. The single pole is rational as well.
Take a parameter T with that pole at infinity and Q at zero,
choosing its sign so the sequence T is positive. Write
y=Y(T), z=Z(T) as polynomials over K. The evaluated T has height
rate λ by degree comparison, and its denominator has negligible
log by comparison of pole divisors with z. Thus its real log
rate is λ. Both leading
coefficients are positive and Z(0)=−1. Thus Z has a positive
root in a real closure of K with its sequence ordering.

The polynomial Z is irreducible up to scalars. Indeed the
denominator of T costs o(a), since the pole divisor of z is
deg(z) times the pole of T and z is integral. Each nonconstant
factor evaluated at T has negligible denominator and positive
log size of rate its degree times λ. Two such factors cannot
multiply to a single prime up to a small scalar, since one of
their reduced numerators must contain z and both have rate
strictly below b_z. Also Z divides Y^e_y+1 as polynomials.
Otherwise a Bézout identity evaluated at T contradicts z dividing
both values, since all evaluated coefficients and T are integral
at the moving prime z. At a positive root of Z, the real value of
Y must therefore be −1. It follows that Z divides Y+1 and z
divides y+1. If e_y is odd the full binary power counted by t_y
also divides y+1. If even then t_y=1. Hence s_y≥b_z≥c, proving
(3) in the dependent case as well.

## A zero-surplus prime cannot be one or two steps before z

Suppose r is odd with b_r>0 and s_r=0. Then e_r is odd and

    r = A W − 1,           W=2^t_r,          A=(r+1)/W ∈ K,

with A positive. Put G(W)=(AW−1)^e_r+1. It is positive on the
strictly positive half-line. In particular its only possible
nonnegative zero is at zero. The W-line with 0,∞ is saturated
on scale a, since W is a power of 2. Expose G on that line
with the small parameters included. The proof below applies to
r→z as well as r→y→z, with all odd base rates positive.

A first recipient v of r, if transcendental over K(W), has
transcendental residue over K at 2 by the saturated product
centre argument. This rules out v=z. If v=y, then z must
be algebraic over K(W,y), by the same argument after exposing
y^e_y+1. Now apply the surface factor classification of
[ReturnSurface](ReturnSurface.md) to z dividing y^e_y+1.
The only modification is using G(W) in place of W+1 to cover y.
On the W-line use the reduced support of 0,∞ and G, resolved
over the small parameters before taking the product. Saturation
persists by boundary enlargement, the Euler field y∂/∂y is
logarithmic, and the pole of W still gives positive real local
cost in the canonical negativity argument. As in
[RadicalLayers](RadicalLayers.md), the result gives a nonconstant
polynomial z in y over K. Its residue cannot equal −1.

If the first recipient is algebraic over K(W), any second
recipient z with positive binary payment must again be algebraic
by the product centre argument. On the common curve write
W=λ₀u^N with u positive and λ₀ positive in K. The recipients
and the integer quotients are polynomials in u by the
[VojtaChildren curve proof](VojtaChildren.md). Each factor
of G(λ₀u^N) is positive for u>0 by its leading sign and absence
of positive roots. At zero its value is nonnegative. The next
shift is therefore strictly positive on u≥0, so its factors are
also positive at zero. Since u has positive 2-order on scale a,
z cannot have residue −1 in either case. This proves the exclusion.
It also permits r=z at the beginning of a two-edge cycle.

## Exhausting the surplus

Choose any supplier y of z. Such a supplier exists by unitary
perfection. It is odd, distinct from z and not a seed. We have
b_z≤2c by (2).

* If b_z=2c then s_z=c. Thus s_y=0, contrary to the one-edge
  exclusion.
* If b_z<2c then (3) and (2) give s_y=c and s_z=0.
  Take any supplier r of y. It is odd since y is not a seed.
  If r is a seed, [ThirdReturn (1)](ThirdReturn.md) gives positive
  odd radical rate in z+1, impossible since s_z=0. Otherwise
  s_r=0 by (2), allowing r=z separately. This contradicts the
  two-edge exclusion.

This rules out the sequence and proves (1) subject to the inputs.
For example apply (1) with ε=1/2 and take η smaller than both
1/2 and δ/2. Then max t_z≥(1−η)a implies log rad(n)≥(3+η)a.
In particular the bound on n retains the full contribution of
every repeated odd prime. The earlier [FifthPower](FifthPower.md)
has a stronger near-total bound on log n itself when little of
that contribution is present.

## Several shares with distinct charges

The local proof of (3) used only log rad(n)=O(a) and c_z>0.
In any such limit put a charge c_z on z itself when b_z≥2c_z,
and otherwise on **any** one of its suppliers. Each charged
row is a nonseed and its surplus is at least the charge.
Consequently, for any fixed selection with distinct charged rows,

    lim log rad(n)/a ≥ 2 + Σ_selected c_z.

This permits a maximum-weight matching on the listed choices.
A vertex with b_z<2c_z has s_z<c_z, so every supplier y has
s_y>s_z. In particular these vertices cannot form a directed
cycle, and if y also satisfies b_y<2c_y then c_y>c_z.
This does not prevent several of them sharing one supplier.

[Lean](TerminalRadical.lean) checks the product inequality arithmetic,
curve degree and multiplicity comparison and the surplus cases
([output](TerminalRadical.log)). [Exact tests](check_terminal_radical.py)
cover the finite valuation and seed bookkeeping ([output](terminal_radical.log)).
Neither checks the geometric input, polynomial classification or
the limit argument.
