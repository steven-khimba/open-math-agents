# A nearly squarefree shift at each large child of a dyadic power

Use the truncated Vojta input, fields L,k and model convention of
[VojtaTwoSteps](VojtaTwoSteps.md). This separate argument concerns
one initial power P=p^d, p prime and d a power of two tending to
infinity. Write H=log₂ P. For **any** integer M dividing P+1
with log M comparable to H, we claim

    log rad(M+1) = log M − o(H).                                      (1)

Here and below the asymptotic equality allows a signed o(H) error.
In particular no primality of M or boundedness of the remaining
cofactor is required. The additional ingredient is a classification
of the algebraic dependence case for a single child.

## A curve over the small field

Pass to an ultrafilter witnessing failure. If M is transcendental
over k(P), take the product of two projective lines with coordinates
P,M and boundary 0,−1,∞ on each. Its log canonical height is
h(P)+h(M). The radical of P costs o(H) and M is supported on P+1.
By the truncated inequality we obtain (1) at once.

Otherwise let C be the smooth projective curve with function field
k(P,M) over k. It is geometrically integral since k is relatively
algebraically closed in L and has characteristic zero. Let D₀ be
the reduced divisor above 0 and ∞ for P. Then

    deg(K_C+D₀) ≤ 0.                                                  (2)

Here are details justifying the reduction to a curve with moving
coefficients. The curve, its functions and their defining relations
descend to a finitely generated field F⊂k over Q. Use a geometrically
integral model over F, for example by taking the absolutely irreducible
relation between P and M over k with its finitely many coefficients
and passing to a smooth projective model. The same relation stays
absolutely irreducible over F. Let S be a smooth projective model
of F over Q, allowing a point if necessary. Resolve a projective
model Y over S of F(P,M) so that P is a morphism to the projective
line and the reduced preimage D of 0,∞ has normal crossings.
The generic fibre is the smooth curve under discussion over F.
All choices use only finitely many fixed rational functions of
the original coordinates and small parameters. In particular ample
heights on Y are O(H) and heights on S are o(H).

The truncated count on Y for D is at most log p+O(1)=o(H).
Consequently h(K_Y+D)≤o(H). If (2) failed, for some fixed positive
integer m the line bundle

    m(K_Y+D) − P* O(1)

would have a nonzero section on the generic fibre by Riemann–Roch.
Here the canonical bundle restricts to the canonical bundle of
the generic fibre up to a constant one-dimensional factor. The
section extends as a rational section with at worst vertical poles.
Add the pullback of a fixed effective divisor on S covering these
poles with sufficient multiplicities. This costs o(H) in height.
The effective divisor lower bound then gives
m h(K_Y+D)≥H−o(H), impossible. This proves (2).

The divisor D₀ has at least two geometric points. Thus C has genus
zero and P has just one geometric zero and one geometric pole.
Both are rational over k by uniqueness. A coordinate t on this
projective line therefore gives

    P=c t^m,    M=f(t)/g(t),                                         (3)

for m≥1 fixed, c∈k nonzero and coprime polynomials f,g over k.
Write t=a/b in lowest terms with b>0 along the sequence. Then
log b=o(H) since P is integral, and log |a|=H/m+o(H).

## Why a proper large factor cannot depend algebraically on P

For any nonzero polynomial u over k of degree r the evaluation
u(t) has absolute log size rH/m+o(H), meaning log |u(t)|, by
dominance of the leading term. Its denominator costs o(H).
Also the gcd of the evaluated numerators of two coprime polynomials
has log o(H) by a polynomial Bézout identity over k evaluated at t.
The coefficients and powers of b introduce only o(H) denominator
cost. Since M is integral it follows that g is constant. Absorb
this constant into f.

The polynomial 1+cT^m is irreducible over k. For each index, rescale
the variable by the rational t in (3), obtaining 1+p^d T^m.
Write m=2^s u with u odd. For large indices 2^s divides d. A root
α of the rescaled polynomial satisfies

    (p^(d/2^s) α^u)^(2^s) = −1.

Its field therefore contains a primitive 2^(s+1)-st root of unity,
so its degree is divisible by 2^s. Taking the rational norm in
α^m=−p^(−d) shows that the degree is divisible by u, since d
is a power of two. Hence the degree is m. Any factorisation over k
would specialise to rational factorisations of the same positive
degrees, a contradiction.

If f were coprime to this polynomial, the evaluated gcd bound would
contradict M | P+1 and log M comparable to H. Thus 1+cT^m divides f.
Since log M=(deg f)H/m+o(H)≤H+1 we have deg f≤m. Thus
the two polynomials have equal degree and the quotient is scalar, whence

    M = λ(P+1)       for some λ∈k,       log((P+1)/M)=o(H).

In this case M+1=λ(P+1+1/λ). Apply the projective-line radical
bound to R=P/(1+1/λ). The denominator and radical of R cost o(H)
and h(R)=H+o(H). Thus the numerator of R+1 has log radical H+o(H).
Since M+1=(1+λ)(R+1), the small factor costs o(H), proving (1).

## Consequence for the second generation

Use the selected exceptional trees of [VirtualPairs](VirtualPairs.md)
and [VojtaTwoSteps](VojtaTwoSteps.md). Suppose each tree considered
has at most a fixed number J of distinct boundary targets in T.
This can be imposed on any subcollection of those trees. Except for
o(h) trees, the following statements hold with any prescribed fixed
error ε>0.

* The simple children of the virtual root have total log size at
  least (1−ε)H_i.
* Their simple children in turn have total log size at least
  (1−ε)H_i.
* The tree has at least six vertices including the virtual root.

For the first two claims choose a violating sequence of trees if a
positive fraction fail. By the two-step exclusion we can select
these so the largest log of any prime in T paid by the root or a
direct simple child is o(H_i). This uses a diagonal choice of
decreasing fixed cutoffs. The first claim also follows directly
from VirtualPairs. The number of retained vertices is bounded.
For each direct simple child M with log comparable to H_i, apply
(1). The radical sent below the graph threshold costs o(H_i) by
the m=O(h) bound of VirtualPairs, and the part sent to T costs
o(H_i) since there are at most J such targets. The repeated part
of M+1 costs o(H_i). Every remaining prime of log comparable to H_i
is simple by the outside-Q input bounds, and its row is retained.
For precision, every nonsimple recipient outside Q receiving one
copy has log base at most the allowed missing input, and receiving
two or more copies charges at most twice the repeated part in
total log power for those payments. The same argument at the
root allows the lifting loss. The missing input bound times the
total number of bases is o(H_i). Children of distinct parents are
disjoint by unique supply. Taking limits of the bounded list of
relative log sizes proves the two claims.

To check the count, suppose a positive fraction have at most five
vertices. The boundary radical lower bound and J force a terminal
prime of log at least τH_i for a fixed τ>0. Choose a violating
sequence with the two mass conclusions tending to full weight and
with two complementary factors of log ≥γH_i along a path to this
target, for a fixed γ>0. The latter follows by taking the exception
allowance in VojtaTwoSteps smaller than half the assumed fraction.
Pass to limits of all relative log sizes. Along that path every
value has positive limiting relative log by the incoming bounds.

If two or more direct children have positive relative log, each
has at least one such child in turn by the individual mass argument.
With at most five vertices there must be exactly two at each
generation, with no deeper vertices. Each second edge then leaves
only a negligible complementary factor. This is incompatible with
the two required large factors.

### When the first edge leaves very little

Suppose instead there is a single direct child U of positive relative
log. Then U is simple, U=(P+1)/D with log D=o(H), where P is the
virtual root and H=log P. Each positive-size grandchild V is simple
by the second mass conclusion, so V divides

    U+1=(P+C)/D,       C=1+D.

We need a slight extension of the earlier argument. For every set
of primes with sum of logs o(H), the whole part of V+1 supported
there has log o(H).

If V is transcendental over k(P), take the two independent
coordinates P/C and V, giving the near-squarefree conclusion as
before, since the supports of V are covered by the numerator of
P/C+1 and the small C. Otherwise apply the very same curve proof
with V in place of M. It used only P to establish (2). Take t>0
by changing the sign of the coordinate if necessary, so c>0 in
(3). As before V=f(t) for a polynomial over k, by integrality.
In fact f divides g=cT^m+C as polynomials. Write f=Lu, g=Lw
with L a greatest common divisor in k[T]. Then w(t)/u(t) is a
positive integer by the divisibility of V into P+C. Write
u(t)=A/B and w(t)=E/F in lowest terms, with positive B,F.
We have AF dividing BE, so |A| divides |E| since gcd(A,B)=1.
But log gcd(A,E)=o(H) by the evaluated Bézout bound for the
coprime polynomials u,w. Thus log |A|=o(H), forcing deg u=0
by the leading-term estimate. This proves divisibility including
multiplicities. In particular f has only simple roots since g does.

In particular f(0)>0. To check the sign, specialise the identities
to the rational sequence. The polynomial cT^m+C has no nonnegative
real zero, and f(t)=V>0 at a positive argument. Thus f+1 has no
factor T. For every irreducible factor of f+1 over k, take its
polynomial norm down to Q(s) as in VojtaTwoSteps (3), with the
finitely many coefficients placed in a finite extension of Q(s).
These norms are nonzero at zero. Apply that repeated-part argument
with t in place of P. Its numerator has support of log o(H) since
c t^m=P, and its denominator has log o(H). The projective-line
argument therefore still applies. Each irreducible nonconstant
factor over Q(s) other than T has repeated part of log o(H) at t.
On the prescribed small support even the first copies cost o(H).
Clearing denominators and multiplying by fixed multiplicities
proves the assertion for V+1.

On the sequence of five-vertex trees we can require that no positive
relative log target in T is paid at depth two when the first edge
leaves o(H). More explicitly, for each fixed j take the two-large-
factor result at threshold 1/j with exception allowance ρ/2^(j+2),
where ρh trees with at most five vertices were assumed available.
Choose a diagonal sequence avoiding the first j exceptional sets
at stage j, also satisfying the two mass conclusions and avoiding
the original exceptional set at τ with allowance ρ/4. The mass
conclusions can be imposed with errors tending to zero since each
fixed error loses o(h) trees. Thus any limit-positive payment to T
from a grandchild would require a positive first complementary log,
which the single-child case excludes.

It follows that each such V sends all but o(H) log weight to its
retained children. Indeed 2, the primes below the graph threshold
and the at most J remaining targets have total log o(H), so the
small-support assertion applies. Positive-size children of different
V are distinct, since a second input of positive relative log would
place them in Q. Their full powers differ in log from the selected
inputs by o(H).

Two positive-size grandchildren would therefore give at least six
vertices. With one positive-size grandchild, its incoming edge leaves
o(H) complementary log as well. If it has two positive-size children,
at most five vertices permit no further step, hence at most one
large complementary factor before the terminal payment. With just
one positive-size child the third edge also leaves o(H), and at
most one further edge is available. This again contradicts the two
required large factors. Vertices of negligible relative size cannot
be on the chosen path by the bound on additional inputs.

The count is conditional on the bounded number of targets in these
trees. The proof places no absolute bound on the number of vertices
allowed in the exceptional matching case of VirtualPairs.
