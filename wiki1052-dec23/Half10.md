# A proposed half bound even with branching

Use the rational-point truncated Vojta input, sequence fields and
generic total models of [VojtaTwoSteps](VojtaTwoSteps.md). This is
a conditional argument for independent review. The external proof
and the geometric deductions have not been independently certified.

For m odd primes of a unitary perfect number, U of exponent one,
and k split odd targets, for every fixed η,ε>0 the proposed bound is

    m ≤ (2+η) U + O_{η,ε}(2^(ε k)).                                (1)

Thus k=O(log m) forces U≥(1/2−o(1))m as m grows. The prefix and
all-row matching variants of [ThirdStep10](ThirdStep10.md) persist.
This does not show finiteness. Even a very high proportion of
simple rows is compatible with the count alone.

The key is to follow just one large square child even if it carries
only a fixed positive fraction of the parent height. We first prove
two local estimates. Logs are binary. Use F for the field of rational
sequences of height o(H) inside the field L of height O(H).

## Square children

Take odd primes p,q with both logs comparable to H tending to
infinity, and write

    p²+1=D y²,     D squarefree,     log D=o(H),     q | p²+1.

Thus q divides y. For any positive integer C with log C=o(H),

    log rad(q²+C)=2 log q+o(H).                                    (2)

Given a second such pair P,Q with p≠P and q≠Q at the same scale,

    log rad gcd(q²+1,Q²+1)=o(H).                                  (3)

Use Y,E for the companion and label of P. Call q algebraic if
algebraic over F(p), and similarly for Q over F(P).

### Algebraic children

Take the smooth projective curve over F of p,y,q. Mark the union
of poles of p,y,q,y/q. These are all integral at the sequence, so
the truncated count is o(H). The genus and pole estimate of
[ThirdStep10](ThirdStep10.md#independence-for-two-different-small-pell-labels)
with no odd-zero marks gives 2g−2 + deg B ≤ 0 for this union B.
Over F(√D) the function

    t=p+√D y,       1/t=−p+√D y

requires at least two points in B. Thus the genus is zero and
there are exactly two. They are interchanged under conjugation
since t goes to −1/t and D is nonsquare in F by specialisation.
Both are rational over F(√D), being the unique zero and pole.
In particular q has equal pole orders h>0 there and no other
poles. All its zeros are simple since they lie among the zeros
of y with at most their multiplicities by integrality of y/q
away from B. Indeed choose a coordinate X over F(√D) with
the same zero and pole as t, so t=c X^d with d>0. The zeros
of y are simple by 2√D y=t+1/t.

Order F by the sequence and embed F(√D) using positive √D.
Change the sign of X to have positive values at the sequence,
so c>0. In a real closure rescale to Z with t=Z^d. Now
q=g(Z) is real Laurent of orders −h to h. Its 2h distinct
zeros lie among the roots of Z^(2d)+1. Conjugation permutes
them by inversion, hence g(1/Z)=g(Z) by evaluating the
proportionality at 1. On the unit circle g is real. Over the
reals Rolle's theorem between successive zeros, including the
last interval round the circle, gives 2h distinct critical
points. These exhaust the nonzero finite zeros of the derivative
by degree. Hence all critical values there are real. This
argument transfers to the real closure by the real closed field
principle for each fixed d,h. The hypotheses on the coefficients
and roots and the conclusion on derivative zeros are polynomial
conditions on real and imaginary parts.

It follows that q²+C has 4h simple zeros for C>0. Mark them
and B. The log canonical divisor is linearly equivalent on the
generic curve to twice the pole divisor of q by genus zero.
Thus its height is 2 log q+o(H), while its count is at most
log rad(q²+C)+o(H). This proves (2). Here and below one
descends to finitely many small coefficients, takes a resolved
total model over a projective parameter base and excludes bad
fibres at cost o(H) as in ThirdStep10. Generic linear equivalences
cost o(H) since remaining vertical divisors are bounded above
and below by pullbacks from the base. For independent p,P and
two algebraic children, take the product of the curves with these
marks for C=1. The point is generic over F by independence and
geometric integrality. The two heights add and the count charges
a common prime only once, proving (3).

### Why an additional independent parent cannot absorb a child

Let K be the relative algebraic closure of F(p,P) in L, omitting
P in a one-pair calculation. If q is transcendental over F(p)
then it remains transcendental over K. Only independent p,P
require proof. Suppose q were algebraic over F(p,P).

On the product of the two conics mark both pairs of poles and
the zeros of y on the first. On a finite cover adjoining q,
include also the zeros and poles of q. The count is at most
log y+o(H) since q divides y. More precisely use the reduced
inverse boundary and the extra divisors on a resolution, resolving
all maps to the conics and the q-line. Only components over the
indicated boundary, bad base or the q axes need marking. Pullbacks
of log forms remain logarithmic. Wedge with a fixed nonzero top
form on the small parameter base, allowing its poles in the base
boundary (use a wedge of logarithmic basis differentials).

Modulo base differentials the two choices on the first conic are

    dp/y²,     p dp/y²,

both logarithmic with the indicated marks. On the second take

    dP/Y,      or      dq/q.

The former has simple poles only at infinity, including no pole
at Y=0 by the conic equation. These relative expressions wedged
with the base form give absolute log sections after allowing for
bad base fibres. In detail the conic forms are regular logarithmic
relative sections over a good open base, so the top wedges lift
there. For vertical poles multiply all sections by the same
base divisor twist, meaning allow an extra pullback of a sufficiently
large effective divisor on the base in their line bundle. This costs
o(H) in height. The choice with dq/q uses the pulled back first
form wedged with an absolute log differential.

The ratios of the four sections are 1,p,b,pb where

    b=Y (∂q/∂P)/q

with p and coefficients fixed. Their projective height is
log p+h(b). The section bound of [VojtaTwoSteps](VojtaTwoSteps.md#comparing-logarithmic-forms)
gives log p+h(b) ≤ log y+o(H), hence b belongs to F.
After adjoining √E as a formal constant, u=P+√E Y has
dlog u=dP/(√E Y). Thus the logarithmic derivative of q
in u is b√E. Taking the norm to F(√E,p,y)(u) and the
order at zero makes b√E rational. Since E is nonsquare in
F, b=0. Constants of this derivation are algebraic over
F(√E,p,y), a contradiction. All point inequalities here were
over the rationals. The quadratic extension only computes a
function field derivative.

### Transcendental children

The older field K admits the saturated models of [Mixed9](Mixed9.md#saturated-fields-and-marks).
Indeed start with the one conic or the product for independent
parents, marking only the poles. The log canonical bundle on
each generic conic is trivial and the count is o(H). For dependent
parents use one conic and a finite extension. Pass to finite
extensions and expose any fixed witnesses as in Mixed9. To see
the height comparison, finite pullback with reduced inverse
boundary adds effective log ramification, and exposing a divisor
adds at most its height to the count. The truncated inequality
therefore preserves equality up to o(H) at each step. Resolutions
can be taken with the full reduced inverse boundary, using the
log Jacobian for the effective difference.

Expose y and, when needed, Y. Each transcendental child is now
a prime coordinate covered by an old witness, independent of K
individually by the previous section. Apply the marked-line
argument of Mixed9 to q with mark x²+C. It is reduced and
disjoint from the axes. This gives (2) and negligible overlap
with any fixed old support, proving (3) if Q is algebraic.
For two transcendental children use the simultaneous product if
independent over K. Otherwise [the differential comparison](Mixed9.md#distinct-lines-give-disjoint-support)
gives A=q^i Q^j in K for fixed integers not both zero. Its
height is comparable to H by distinct primality. Common primes
divide the numerator of the nonzero old element A⁴−1, proving
(3) again.

### Dependent parents with two algebraic children

Here one can obtain equal labels directly. On the curve of
p,y,P,Y mark all poles. The count is o(H) by integrality,
so the same degree argument gives just two geometric poles.
Both t and u have zero and pole on this pair. An automorphism
of the algebraic closure of F interchanges them precisely when
it changes the sign of √D, and likewise for √E. Hence D/E
is a square in F. Specialisation and squarefreeness give D=E.
[Pell descent](PellSupply.md#parity-labels-and-negative-pell-descent)
forces D=E=2. For the algebraic child curve above
we claim y=L₁ q with L₁ an odd positive integer of log o(H).
Indeed use ε₀=1+√2 and t=ε₀^m with growing odd prime m
as in [Pell10](Pell10.md#label-two-also-satisfies-4). Fix
m≡r mod d on the ultrafilter. The ratio X/ε₀^((m−r)/d)
has d-th power ε₀^r/c of small height and itself belongs
to F(√2). For this last assertion take ordinary quadratic
heights termwise, then recover both rational coefficients by
conjugation. Thus after rescaling, t=ε₀^r X^d. The fixed
binomial X^(2d)+ε₀^(−2r) is irreducible over ℚ(√2) by
Pell10, hence over F(√2) by specialising any monic factorisation
termwise. Since q divides y as a Laurent function and their
pole orders are balanced, q is proportional to y. The ratio
is small and y is odd by reduction modulo eight. The same
holds for Q. Now the simultaneous radical sign argument in
[ThirdStep10](ThirdStep10.md#a-first-improvement-using-only-rational-points)
applies verbatim to L₁ and its counterpart, giving (3).

## Counting

Repeat [the forest count](ThirdStep10.md#counting-without-reusing-a-simple-child)
with J fixed. Outside E₀≤m/(J+1)+O_{c,ε}(2^(ε k)) exceptions
and the M repeated rows with a simple closed child, the A₀ rows
are squares p² with arbitrarily small log D/log p. Discard at
most E₀ parents with an exceptional closed child. For each
remaining A₀ choose a largest closed child q². It has
W=log q²≥(log p²)/(2J) and belongs to M. Indeed (2) with C=1 gives
log D(q)≥2 log rad(q²+1)−log(q²+1)=W+o(W) in the limit,
incompatible with another A₀ row. These
children are distinct and the two levels disjoint.

Use [Tools I and II](ThirdStep10.md#two-counting-tools) with W
as the scale and **no bound on the complementary factor of q²
in p²+1**. For clarity, for fixed γ>0 group the children paying
at least γW to S by the largest listed primes of q²+1 there.
The group support bound (2) of ThirdStep10 makes the W comparable.
If group sizes were unbounded as the label threshold tends to
zero and the cutoff grows, take any fixed t members. By (2)
above with C=1 and (3), their S support costs at least
γ Σ W_i−o(min W_i), contradicting that group bound for large
fixed t. This gives O_{J,γ,ε}(2^(ε k)) exceptions.

If q² has only one simple closed child r, write q²+1=B r.
By (2) with C=1 repeated children cost an arbitrarily small
fraction of W. Thus log B≤δW for any prescribed δ>0 by first
choosing γ small and then the label threshold small and cutoff
large. By (2) with C=1+B, log rad(r+1)≥0.9 W for sufficiently
small δ and label threshold, by contradiction along both tending
to zero. Tool II now works unchanged with W, using denominator
q² in z=1+(1+B)/q². Outside O_{J,ε}(2^(ε k)) exceptions,
r has a simple closed child. Choose δ for this step before γ.

Reserve one simple child per M. Each successful A₀ gets either
a second simple child of its chosen q² or a simple child of r.
They are distinct and unreserved by uniqueness of closed supply.
Thus A₀≤U−M+E₀+O_{J,ε}(2^(ε k)), whence

    m=U+M+A₀+E₀ ≤ 2U+2m/(J+1)+O_{J,ε}(2^(ε k)).

Taking J large gives (1). For a matching discard the matched
rows wherever selected, at cost O(h) by unique parents, and
use only the h matched targets for unmatched rows as in ThirdStep10.

[Exact tests](check_half10.py) and [output](half10.log) check 376
shifted Laurent numerators and the injection on 50,362 labelled
forests with up to six vertices. They test neither the geometric
inequality nor the uniform thresholds.
