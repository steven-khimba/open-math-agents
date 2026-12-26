# Large prime children for arbitrary growing exponents

This note is conditional on the truncated inequality in
[Theorem A of the OpenAI manuscript](https://raw.githubusercontent.com/openai/math/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex)
and the model argument in [VojtaTwoSteps](VojtaTwoSteps.md).
It does not certify the external proof.

Let P=p^f, p prime, f→∞, H=log P. Suppose M>1 divides P+1
and the least prime factor of M tends to infinity. For every
fixed positive integer k,

    log rad(M^k+1) = k log M + o(H).                              (1)

This includes every prime child of positive relative log size.
It removes the power-of-two restriction in [VojtaChildren](VojtaChildren.md)
for this class of children. Unlike a bound on payments to a fixed
set, (1) controls repeated factors at all primes simultaneously.

## Algebraic case

Use the sequence fields and projective models of VojtaTwoSteps,
writing K for the small-height field. Pass to a putative failure
with log M comparable to H. If M is transcendental over K(P),
so is M^k, and the two-coordinate proof in [VojtaJoint](VojtaJoint.md)
applies unchanged. In the dependent case use the curve reduction
in VojtaChildren **only through its genus and polynomial steps**.
These use log rad P=o(H), not dyadic f. We obtain

    P=c t^m,    M=F(t),    F divides 1+cT^m in K[T],

with m fixed, F nonconstant. To recall the last implication,
integrality gives a polynomial by evaluated Bézout. Divide F
and 1+cT^m by their polynomial gcd. The remaining factors have
evaluated numerators with gcd of log o(H) and denominators of
log o(H). Since their ratio (second over first) is integral,
the first numerator has log o(H), forcing degree zero.

Pass to fixed j=f mod m. Put X=p^floor(f/m). Then t/X belongs
to K as its mth power is p^j/c and has height o(H).
Rescaling the variable and normalising at zero gives

    M=(u/a) F₀(X),       F₀(0)=1,      F₀(T) | 1+p^j T^m,

where u,a are coprime positive integers of log o(H) along
the sequence. Indeed after specialisation the normalised factor
and its complementary constant-one factor have integral coefficients
by Gauss's lemma. Both are positive on the positive real axis
because their product has no positive real root. Thus u divides M.

## Squarefreeness of the horizontal polynomial

We show F₀(T)^k+(a/u)^k has no repeated roots. This can be
checked after specialisation at each sufficiently large index.
Replace T by W/p^(j/m). The resulting F₁(W) divides 1+W^m
and has constant 1, degree d and distinct roots on the unit
circle. Its coefficients are algebraic integers with leading
coefficient a unit, by writing it as a product of 1−ζW
for roots of unity ζ. The same holds for all its conjugates.

A multiple root ξ of F₁^k+(a/u)^k must satisfy F₁′(ξ)=0.
If u>1 choose any prime ℓ dividing u. Eventually ℓ>d.
The derivative has unit leading coefficient at every place
above ℓ, hence ξ is integral there. But F₁(ξ)^k=−(a/u)^k
has negative valuation there, a contradiction.

For u=1, ξ is an algebraic integer by the original shifted
polynomial's unit leading coefficient in W. Each conjugate
of ξ is strictly inside the unit disc by Gauss–Lucas applied
to the corresponding conjugate of F₁: boundary points of
its root hull on the unit circle are simple roots and cannot
be critical points. For degree one there are no critical points.
The norm forces ξ=0, whereas 1+a^k>0. This proves squarefreeness.

## Height count

On the X-line use the reduced divisor consisting of 0, infinity
and the zeros of F₀^k+(a/u)^k, of degree 2+kd. These are disjoint
from 0 since the constant term is positive. As in the horizontal
divisor proof in VojtaJoint, take a smooth parameter base for
the finitely many small coefficients, resolve over the exceptional
fibres, and apply the truncated inequality. The log canonical height
is kd log X+o(H). The base, denominators, vertical exceptional
fibres and support of X cost o(H) since log p=o(H).
The remaining count is at most log rad(M^k+1)+o(H).
Since log M=d log X+o(H), the reverse trivial bound proves (1).

## Consequence for paths

If the child is prime and has bounded exponent k in a unitary
perfect number, then all but o(H) of its output in log weight
consists of distinct primes occurring once in that output:
each repeated factor contributes at least half its weight to
the defect from the radical. This holds uniformly over any
fixed number of such children. It does not assert disjointness
between children or uniform control for a diffuse set of
arbitrarily many small children.
