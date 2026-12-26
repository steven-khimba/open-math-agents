# A surface argument excludes large returns through a seed

**Proposed theorem conditional on [OpenAI's truncated Vojta inequality, Theorem A](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L238-L249).**
The cited statement has been checked, its proof has not been rebuilt
here. This is a written argument. Use binary logs.

Let P=p^a with p prime, a→∞, H=log P, and let q be any prime
dividing P+1. For a fixed integer B≥1 take b≥1 with b log q≤BH.
Then, uniformly for every positive integer y dividing (q^b+1)^B,

    ν_p(y+1) log p = o(H).                                         (1)

In particular for a unitary perfect n let a=ν₂(n) and X_q=q^ν_q(n).
For every fixed C, if q divides 2^a+1, log X_q≤Ca, and the odd
prime r divides X_q+1, then

    t_r=ν₂(X_r+1)=o(a).                                            (2)

Indeed for odd exponent at r use y=r, and for even exponent t_r=1.
There is no bound required on the exponent of r. A bounded list
of such r contributes o(a) even when all of them share the same
seed q. Compare [ReturnDerivative](ReturnDerivative.md), which
gave a strict fractional saving with restrictions on reuse.
This still permits many small contributions or suppliers with
log X_q/a unbounded. It does not settle Erdős #1052.

## A height convention over a small coefficient field

Use [SaturatedPaths](SaturatedPaths.md) and [VojtaTwoSteps](VojtaTwoSteps.md)
for the generic-sequence convention. In the field of rational
sequences of height O(H) along a nonprincipal ultrafilter let k
consist of the elements of height o(H). It is relatively algebraically
closed by the rational root bound. Write h* for ordinary log height
divided by H and passed to the limit. For any fixed projective
model over k of a finitely generated subfield, the generic point
has such a height functional on line bundles, denoted by μ.

Here are details of the convention. All finite data descend to a
finitely generated subfield F of k over the rationals. Work over
a projective model of F with a fixed ample height. Its sequence of
points has height o(H) by rational expressions in finitely many
small coordinates. Extend the projective model and divisors over
this base and use the ordinary Weil height on the total space at
the lifted rational points, divided by H and passed to the limit.
All heights are O(H) by projective coordinates on a generic chart.
Only fixed models occur. An assertion on an open set at the generic
point holds along the ultrafilter. See the [height machine, §4](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=15).

Changes of extensions cost o(H). On a common resolution any vertical
divisor is bounded above and below by fixed multiples of pullbacks
of effective divisors on the base, by choosing a hypersurface
containing the images of its components. A rational equivalence
on the generic fibre extends up to vertical terms. Enlarging F
costs nothing by pullback to common models. Thus μ is additive,
is nonnegative on effective divisors, and respects pullbacks.
An effective divisor of μ zero also has negligible total local
cost after subtracting the summable lower bounds. If the poles
of a rational function are bounded by an effective divisor of
μ zero, that function belongs to k, by comparing the two sections
given by it and by 1. We need no assertion that μ is ample.

## The negativity lemma

Let Y be a smooth projective geometrically integral **surface**
over k as above. If μ(K_Y)<0, the intersection matrix on every
finite collection of distinct irreducible curves of μ zero is
negative definite.

First suppose there is a nonzero effective integral combination Z
of these curves with Z²≥0. Write A for an ample divisor. We use
[surface Riemann–Roch](https://www.icts.res.in/sites/default/files/R_V_Gurjar.pdf#page=6)
and Serre duality. In particular any integral divisor D with D²>0
and D·A>0 has some positive multiple effective up to linear
equivalence, since the quadratic term wins and K_Y−nD eventually
has negative intersection with A.

If K_Y·Z≥0, choose an integer l large enough that T=A+lK_Y
has μ(T)<0. Then T·Z>0. For n large, D=nZ+T has positive square
and positive intersection with A, contradicting μ(D)<0.
Hence K_Y·Z<0. Riemann–Roch now gives

    h⁰(nZ) ≥ χ(O_Y) + (n² Z² − n K_Y·Z)/2 → ∞,

since K_Y−nZ has no sections for large n. A nonconstant ratio
to the canonical section has poles bounded by nZ and must be
in k, a contradiction.

For completeness the matrix has nonnegative off-diagonal entries.
A positive direction could be approximated by a rational one
and made nonnegative coordinatewise by taking absolute values.
If it is negative semidefinite and singular there is a nonzero
rational kernel vector, and again taking absolute values does
not lower the quadratic form. Clearing denominators contradicts
the preceding conclusion in either case.

Here is the useful consequence. For fixed effective M, any
rational functions with poles allowed up to M off a fixed
finite collection of μ-zero curves have **uniformly bounded
pole orders even on the collection**. Write each actual pole
divisor as M₀+∑ n_i C_i, where 0≤M₀≤M is supported outside
the collection. For n_i>0 the zero divisor does not contain C_i,
so the pole divisor has nonnegative intersection with C_i.
Consequently

    0 ≤ ∑ n_i (M₀·C_i) + nᵀ (C_i·C_j) n.

The first term grows at most linearly, the second is negative
quadratic. This bounds all n_i. All functions therefore lie in
a fixed finite-dimensional k-vector space.

## The surface used here

Suppose P,q are algebraically independent over k. Work in a fixed
finite extension of k(P,q) in the sequence field. Resolve the map
π from a smooth projective surface Y with this function field to
the product of the P and q lines. Allow any fixed extra resolutions.
On the product use **only** the reduced boundary

    D₀ = {P=0,−1,∞} ∪ {q=0,∞}.

In particular q^b+1=0 is **not** included. Write D for the reduced
inverse image and assume normal crossings. Pullback of log forms gives

    K_Y+D = π*(K_product+D₀)+R,       R effective.

On the base the log canonical height is h(P)=H. The truncated
count is at most H+o(H), since q|P+1 and log p=o(H).
Saturation gives

    μ(K_Y+D)=1,      μ(R)=0,      μ(D)>1,      μ(K_Y)<0.             (3)

Here is a justification of the use of the relative surface in (3).
Descend the fixed data to F as above. Include a transcendence
basis s of F over the rationals. Work on smooth projective total
models resolving the maps to the product of the s,P,q lines, with
boundary 0,∞ on s and D₀ on the last two coordinates. This is a
generically finite extension. The extra count on s is o(H), and
the extra base log canonical height is zero. Use the fixed-model
inequality of [SaturatedPaths](SaturatedPaths.md) for arbitrarily
small fixed losses. The total log discrepancy is effective and
has height o(H), and the truncated count divided by H tends to 1.
Over the generic fibre the determinant of log pullback is the
relative determinant up to a nonzero constant from the base field.
One can resolve away from the generic fibre after spreading out
the smooth surface with its resolved boundary and maps. Vertical
terms have height o(H). This gives the first two equalities.

The height of the total reduced boundary includes the truncated
count plus the archimedean local cost up to bounded errors. The
pullback of P=∞ is bounded by a fixed positive multiple m of that
boundary. Its archimedean cost is H+O(1). Thus μ(D)≥1+1/m,
since the additional vertical terms have negligible height.
This proves the last two assertions.

## The Euler derivative of an integer

Let x in this function field be represented by rational numbers
whose reduced denominators have log o(H). Take the resolution so
x maps to a projective line and the remaining components E of its
pole divisor outside D, taken reduced, also have normal crossings
with D. We claim μ(E)=0. On the total model enlarge the reduced
boundary by these components. The count increment is o(H) because
any new good-prime contact away from vertical exceptions is a pole
of the value of x. The extension of the pole divisor can be taken
from the actual morphism to the line. Vojta with the new boundary,
together with (3), gives μ(E)=0. This procedure works simultaneously
for any fixed finite list of x. Zeros of x are not added.

On the base the vector field δ=q∂/∂q fixing P and k is regular
and tangent to D₀. Extend it to the surface function field in
characteristic zero. The log tangent map is invertible off R.
Inverting its matrix shows that δ is regular and logarithmically
tangent to D outside R. Thus at a boundary curve outside R the
order of a function cannot decrease under δ, by applying the
derivation to a power of a local uniformiser times a unit. At an
ordinary curve outside R a regular function stays regular. It follows
that all δ^j x have poles bounded by the poles of x except possibly
on R and E. Every irreducible component of R or E has μ zero.

Take M to be the old-boundary pole part of x, and use every
component of R or E as the null collection, including any component
of D lying in R. The negativity lemma now puts all δ^j x in a finite-dimensional
space over k. In fact every element in their k-span has denominator
of log o(H). Its poles are bounded by the pole divisor of x plus a
fixed effective divisor of μ zero. Compare local heights at all
finite places, pulling back to common models resolving the functions.
The first divisor contributes the original denominator cost and the
second has negligible total cost. The bounded errors here depend on
the fixed function, which is sufficient.

This use of the boundary is important. With q^b+1=0 included,
δ would fail to be tangent there. At present any ramification over
its generic point contributes to R and is covered by the negativity
lemma.

## Algebraic factors of q^b+1

Suppose y is algebraic over k(P,q), with fixed b,B, and put
w=(q^b+1)^B/y. Apply the result to both positive integers y,w.

Each is a finite sum of eigenvectors of δ with rational eigenvalues.
Indeed the span of its iterates is δ-stable. Extend constants to
an algebraic closure of k(P) and take a Puiseux expansion at q=0
in a common finite extension. If L is a nonzero polynomial over k
with L(δ)x=0, each nonzero term of the expansion has rational
exponent j with L(j)=0, since δ acts diagonally on powers of q.
Thus only finitely many such terms occur. Each term separately
is in the original k-span by polynomial interpolation in δ and
therefore has denominator of negligible log.

Write t=q^(1/N) in this expansion for one common denominator N.
The two Laurent polynomials have product (1+t^(Nb))^B.
Their lowest terms have product 1, so each has height o(H),
since both are rational sequences of negligible denominator.
Consequently these lowest terms belong to k*, and have exponent
zero since δ kills k. Both polynomials are ordinary polynomials
with constant term in k*. Their roots are roots of unity, so the
coefficients are algebraic over k. In fact every term c t^j
satisfies (c t^j)^N/q^j=c^N in the sequence field. This belongs
to k by relative algebraic closure. Since log q is comparable
with H, the q-order of this nonzero small coefficient is zero.
Thus N divides j. Dividing the term by q^(j/N) shows that the
coefficient itself belongs to k. We have proved

    y,w ∈ k[q],       y w = (1+q^b)^B.                              (4)

In particular this classification applies even without a large
return assumption, as long as P and q are independent, q is large
on the H scale and y is algebraic over k(P,q).

## Proof of (1)

Suppose T=ν_p(y+1) log p≥εH along a sequence. Use the reductions
in [ReturnDerivative](ReturnDerivative.md#sequence-reduction).
If b tends to infinity, [SaturatedPaths](SaturatedPaths.md) at
the new root q^b excludes this payment to the different prime p,
as log(q^b) is comparable with H. Otherwise fix b. Now log q
is comparable with H as well. At the valuation v=lim ν_p/a,
the residue of y is −1. The generic-centre argument applied to
P,q,y makes y algebraic over k(P,q). The algebraic-q case is
excluded by the [positive polynomial argument](ReturnDerivative.md#if-q-is-algebraic-over-kp).
In the other case q has residue transcendental over k, by the
same generic-centre argument. Equation (4) makes the residue
of y a polynomial in that transcendental residue. The residue map
embeds k since v is trivial there. The polynomial cannot
equal −1 unless y itself is −1, impossible. This proves (1).

In fact for independent P,q the same proof rules out every
bounded-degree relation of small height on the residue of a large
factor at this valuation. If y is transcendental over k(P,q), its
residue is transcendental by the product step in SaturatedPaths
whenever v(y)=0. Otherwise (4) applies and a nonconstant polynomial
in the residue of q is transcendental. Here a large factor means
log y comparable with H.

## A size consequence without a height hypothesis

For each fixed ε>0 set R_ε={r odd : t_r≥εa}, with no restriction
on their suppliers. As a grows, (2) gives

    log n ≥ 3a + ∑_{r in R_ε} log X_r − O(a/log a).                  (5)

In particular, if a bounded number of odd rows pays a−o(a) units
to 2, then log n≥(4−o(1))a. If log n≤3a+o(a) then every single
return is o(a), including at rows arbitrarily far from the seeds.

To prove this let S be the seed primes and T the remaining odd
primes. Each q in S pays at most two units to 2 since a prime
7 modulo 8 has odd order for 2. Thus R_ε is contained in T for
large a. If any seed full power has log above 2a the binary row
and this seed already pay for 3a and (5) follows. Otherwise use
(2) with C=2. No prime in R_ε receives anything from S. Nor does
it receive anything from 2 by definition of T. Thus with
M=∏_{r in R_ε} X_r and c=∑_{q in S} t_q we have

    2^(a+1−c) M  |  ∏_{v in T} (X_v+1)  ≤  2 ∏_{v in T} X_v.

Here the divisibility uses the full product identity, even for
many suppliers of the same r. The seed powers have product at
least 2^a+1. Finally c≤2|S|=O(a/log a) by |S|!≤2^a+1. This
proves (5). For at most K contributors accounting for a−o(a),
the ones below the cutoff cost at most Kεa, and log X_r≥t_r−1.
Let ε decrease after taking the limit.

## Verification and limitations

[Seven local Lean checks](ReturnSurface.lean) cover selected numerical
implications, including the sign of the canonical height and the
quadratic pole bound ([axiom report](ReturnSurface.log)).
[Finite controls](check_return_surface.py) exercise the accounting
on the five known examples, 8,400 pole vectors and 271 eigenvector
projections in 98 polynomial factor pairs ([output](return_surface.log)).
They do not test the asymptotic cutoff or formalise the geometry.
The surface proof supersedes the shared-seed conclusions of
ReturnDerivative and ReturnResidues for the hypotheses of (1).
The case of an additional independent coordinate requires a new
argument. The intersection matrix proof here uses curves on a surface.

    python3 check_return_surface.py
