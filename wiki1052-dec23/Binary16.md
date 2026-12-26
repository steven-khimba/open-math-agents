# Removing the unequal-split exception

This is a proposed conditional extension of
[Binary14](Binary14.md) and [Binary15](Binary15.md). It uses
their geometric arguments, including the relative applications
of the rational-point truncated Vojta inequality. These arguments
need independent review. Write H_v=log₂ X_v for full odd prime
powers X_v=v^e_v of a unitary perfect n, and a=ν₂(n). Let B
comprise odd rows with two or more odd targets or t_v=ν₂(X_v+1)≥9.
Let S comprise odd targets with at least two suppliers, including
the binary supplier if present.

**Proposed bounds.** With no restriction on the splits,

    Σ_{v∈S outside B} H_v ≪ 1 + Σ_{v∈B} log₂ v,                     (1)
    a ≪ 1 + Σ_{v∈B} H_v.                                            (2)

The second bound adds the primitive-root density input of
[EightSteps](EightSteps.md). Thus even a linear log radical
in unequal splits would not suffice if branching and high rows
have total log height o(a). This leaves unrestricted branching
and high payments open.

## A predecessor test

Start an arc at an even-exponent split outside B, with full
power x². Follow through whole unary rows outside B up to the
next split, a member of B or a sink. If the end packet is p^k,

    x² = 2^h p^k − D,       1≤D<2^h,       D odd.                    (3)

Here k need not be half an exponent. Use the same clean test
as in Binary13 on entries before the packet. Its height argument
and [Binary15 (3)](Binary15.md#the-paths-and-their-incoming-powers)
give log x≤log(p^k)+O(1) and k≤3 for large packets. When h
has positive rate relative to the packet log, after taking a
subsequence, even on unclean arcs,

    x²−A² = 2^h (p^k−R),      A∈{1,89},      R fixed in (0,1].       (4)

This uses the fixed bounded prefix and suffix of the long run
as in Binary15. In particular p^k≡R at 5 and 11: the long
run has residue 1 there as soon as its first 5000 entries
avoid those bases, and the forward suffix sends 1 to R.

The new claim for packets tending to infinity is as follows.

* If k≥2, then x is prime and no such square arc can end at
  the split with full power x². This covers unclean arcs too.
* If two clean arcs end with the same packet p, with p coprime
  to 15, their starting square roots are both prime and neither
  start receives any clean square arc.

The second statement allows arbitrary target exponent at p.
We give details using binary logarithms throughout.

## The conic cases

In the second statement repeat [Binary14](Binary14.md) through
the construction of its conic. Equality of the two packets was
the only target assumption used. Work over the field of rational
sequences of height o(H) for H=log p with the same conventions
as there. On

    x²−U X²=F

the coordinate x has two simple poles and two distinct simple
zeros because F≠0. Mark the poles and zeros on this conic.
The log canonical height is log x+o(H) and the count at most
log rad(x)+o(H) by integrality and the small coefficients.
Hence x, a prime power, must be prime. The same holds for X.
As both starts are split, any preceding arc now pays one copy
to its target. The third-arc argument of Binary14 applies
unchanged and proves the assertion.

For k=2, first h=o(H). Otherwise (4) gives
x²−A²=2^h(p²−R), exactly the positive-rate obstruction of
[Binary14](Binary14.md#no-merger-with-a-positive-rate-binary-sum)
with X=p and C=−R fixed nonzero. Its polynomial factorisation
does not require another actual arc. Now

    x²−2^h p²=−D

is a conic over the small field. Its poles are conjugate,
since even h would factor −D into two nonzero integers with
one exponentially large, impossible as log D=o(H). Its x
projection has branch values with square −D, so no rational
number in (0,1] is a branch value. Marking poles and zeros
as above forces x prime. The same third-arc argument excludes
any incoming square arc at x². For an unclean predecessor of
positive rate use (4) on that predecessor in place of its
clean version. For a predecessor of rate zero its exact D
has small height, which suffices for the genus calculation.

## A cubic packet gives a polynomial gap

Suppose k=3. If h=o(H), rational abc on (3) gives
3H≤(5/2+o(1))H, impossible. Take h of positive rate.
The polynomial reduction of
[Binary15](Binary15.md#a-square-cannot-send-four-copies-through-such-a-path)
still works. Indeed the count on the marked x and y=p³
lines is at most (4/3)log y+O(1), strictly below log x+log y.
On the resulting curve use the positive rational parameter T
with 2^h=a₀ T^d, a₀>0, d≥1, and T tending to infinity.
Both x=f(T) and y=g(T) are polynomials over the rationals,
and T is supported on a fixed list of primes. As there the
single irreducible factor of g has multiplicity at least three,
and multiplicity at least four was excluded. Its scalar factor
is a rational cube by evaluation. Thus p=P(T) with P a polynomial,
and

    f² − A² = a₀ T^d (P³−R),      f=f₀+T^d Q,     f₀=±A.
    l=deg P,      m=deg f,        2m=d+3l.

By the derivative degree comparison in Binary15, m≥2l, so

    d≥l,       d≤m≤2d.                                              (5)

Also P(0) is a 2-adic unit since ν₂(T) tends to infinity and p
is odd. In fact m>d: if m=d then Q is constant and P³ would
be a nonconstant binomial with nonzero constant term, impossible
by its simple roots.

### The sparse endpoint is impossible

We need only rule out the special case

    f=f₀+b T^d+c T^(2d),        c≠0.                               (6)

Then l=d and P=u+v T^d. Indeed P³ is invariant under multiplying
T by d-th roots of unity and P(0)≠0, so P itself is invariant.
Both c and v are positive from the actual values. Set β=2f₀/a₀.
Comparing coefficients of 1,T^d,T^(2d),T^(3d) gives

    u³=R+βb,    3u²v=βc+b²/a₀,    3uv²=2bc/a₀,    v³=c²/a₀.

Consequently b=3uc/(2v), βc=3u²v/4 and R=−u³/8.
Since R is a positive dyadic rational ≤1 and u is a rational
2-adic unit, u=−1. Also v=9a₀/(64 A²). This would give

    R=1/8,       p=9·2^h/(64 A²)−1.

The run congruences p³≡1/8 modulo 5 and 11 are incompatible
for both possible A, checked by the following finite test.

```python
for A in (1,89):
    assert not any(all((8*(9*pow(2,j,r)*pow(64*A*A,-1,r)-1)**3-1)%r == 0
                       for r in (5,11)) for j in range(20))
```

This also forces x to be prime. Otherwise pass to x a proper
prime power and apply the single-factor argument of Binary15 to
f on the T-line (its constant term is nonzero). We obtain
f=c₀ G^b with b≥2. The gap in f requires G−G(0) divisible by
T^d since G(0)≠0. Thus m≥bd, with equality at b=2 by (5).
This gives (6), already excluded.

## No predecessor at the cubic packet source

Suppose now that z² starts a preceding square arc paying x,
as it must if it ends at the split with full power x².
Write j for its binary sum.

If j=o(H), use the small field of the conic argument and take
the curve of T,z with z²=2^j f(T)−D' where D' is odd and
0<D'<2^j. Mark the poles and zeros of T and the poles of z.
The count is negligible since T is supported on fixed primes
and z is integral. Thus there are only two geometric marked
points and the genus is zero. Over the algebraic closure T
is a constant times a power of a parameter s (one zero and
one pole). The square equation makes z a polynomial in s.
Its constant term is nonzero since 2^j f₀−D'≠0. If T=c₁ s^N,
then z−z(0) is divisible by s^(Nd), but deg z=Nm/2≤Nd.
Thus z is a binomial of degree Nd and its square equation
forces (6).

If j has positive rate, by (4) on the preceding arc,

    z²−B₀²=2^j(f(T)−R')

for fixed B₀ and R'. First z is algebraically dependent on T
over the rationals. On the T-line mark zero, infinity and the
distinct nonzero roots of f−R', say w of them. On the z-line
mark infinity and ±B₀. If independent, the log canonical
height w log T+log z+O(1) exceeds the truncated count, at most
w log T+O(1), since T has fixed prime support and outside
fixed primes the zero contacts coincide. This is impossible.

On their curve mark the poles of z and all zeros and poles
of T and 2^j=(z²−B₀²)/(f(T)−R'). As in Binary14 the count
is negligible. The two marked points are the zero and pole
of T. Thus on a rational parameter s,

    T=c₁ s^N,      2^j=c₂ s^r,     N,r>0.

The exponents have the same sign because both quantities tend
to infinity. The square identity makes z a polynomial Z(s).
Put F(s)=f(c₁ s^N), D₀=Nd and M=Nm. We have

    Z²=B₀²+c₂ s^r(F−R'),            deg Z=(r+M)/2 < r+D₀.

Modulo s^(r+D₀) its square is a polynomial in s^r with nonzero
constant term. Taking the unique formal square root with the
prescribed constant term shows Z itself is a polynomial in s^r
by the strict degree bound. Hence F is also a polynomial in s^r.

For every r-th root of unity ζ the cubic identity then gives

    P(c₁(ζs)^N)³−R = ζ^(−D₀) (P(c₁s^N)³−R).

If ζ^(−D₀)≠1 this expresses a nonzero constant as a difference
of cubes of nonconstant polynomials over the algebraic closure,
impossible by factorisation. So r divides D₀. Since deg Z is
a multiple of r below r+D₀, it is at most D₀. This gives
M≤2D₀−r.

If f₀=R', then Z is constant modulo s^(r+D₀), impossible by
its degree. Otherwise the coefficient at degree D₀ in Z is
nonzero: it is the term of order D₀/r in the expansion of
the square root of B₀²+c₂(f₀−R')s^r. Thus deg Z=D₀ and
M=2D₀−r exactly. Since r divides D₀, the displayed rotational
identity and P(0)≠0 make P(c₁ s^N) itself invariant, so r
divides Nl. But

    3Nl=2M−D₀=3D₀−2r

is incompatible with that divisibility. This proves the
predecessor test.

## Summation over every even split

Use packet-root height log x at the split with full power x².
First consider only even splits outside B as arc sources.
An endpoint not in this set is in B, is a sink, or is an odd
exponent split outside B. The last possibility has one of
finitely many fixed bases by the Mersenne argument of Binary15.
By (3) and its packet bound from Binary15, all incoming arc
packets at a given prime p have total log O(log p). Indeed
k is bounded absolutely and each choice of k and last payment
through eight fixes the last supplier, hence the arc.

For large vertices with an incoming square arc, the outgoing
arc must pay a first power by the predecessor test (a bounded
packet already bounds the start). If this power p enters
another even split with full power p^(2b), the new packet-root
height is b log p. It loses at most O(1) from the starting
height and at b≥2 grows by at least a factor 2 up to O(1).
At b=1 it is exactly the log height used in the two-step
growth argument of Binary13. Consequently along a path of
large vertices with incoming square arcs, any two consecutive
clean steps give growth by at least a factor 1.49 after
enlarging the absolute threshold (use any fixed factor strictly
between 1.49 and 1.5 in the intermediate estimate). A clean
self-return at b=1 has bounded height by Binary13.

As there, an unclean first step followed by any step also
gives two-step growth at large height: when b=1 in the middle
this is the last section of Binary13, and otherwise it follows
from the factor two. Thus tracing a large vertex with incoming
arc forward must reach a terminal. Group two steps when both
are clean or the first is unclean, and three when only the
second is unclean, using the bounded loss for the single first
step. The final terminal packet log is at least a fixed positive
fraction of the initial height, allowing also an incomplete
final group. A vertex without incoming arc may pay up to a
bounded number of copies on its first step, but loses at most
a fixed factor there by Binary15. This tracing therefore also
bounds every large starting height by a constant times a final
terminal packet log. No cycle of large vertices is possible.

Cut arcs with unclean preterminal entries, arcs into even splits
on bases 3 or 5, and arcs starting below the fixed height
threshold. There are boundedly many of each, using the uniform
packet count for the second family. The sum of their starting
heights is O(1+Σ_B log v) by the forward tracing just proved.

In the resulting reverse trees, remove all leaves once. Each
remaining vertex has at most one remaining child. Indeed a
remaining child has an incoming arc, so it pays one copy.
Two such children are excluded by the second predecessor test.
Thus each remaining tree is a chain. Its log heights sum to
O(1+the root log height) by growth every two steps. The removed
leaves attached at each vertex cost O(log p) in all by the
uniform incoming packet estimate and the starting-height bound.
This is no larger in order than the vertex's packet-root
height. For a terminal in B or on a bounded base sum over
its incoming packets as above. For a cut vertex use the cut
estimate. This proves (1) on the even split sources.

For odd split sources outside B with an odd output, take their
one outgoing arc as in Binary15. Its starting log height is
O(log y) with y the final packet, and the total at any target
is O(log p) as before. At even split targets use the just proved
bound, at B use its log radical, and all other terminal bases
are bounded. Odd sinks have bounded powers. This proves (1).
The whole unary string summation of Binary14 now gives (2).

The finite congruence test above was run directly. No earlier
large computations were repeated. The geometric steps and the
summation are written arguments, not a formal proof.
