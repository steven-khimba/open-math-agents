# Passing a prime congruent to one after an even step

Use the hypotheses and notation of [Orders18](Orders18.md),
including the rational-point truncated height input. The following
extends a path there by a step previously excluded.

* After the initial prime q₀ followed by **one even step**, a
  prime q₁≡1 modulo three of odd exponent divisible by three
  always supplies a single prime of twice its rate from
  P(q₁)=q₁²−q₁+1. This includes the even step with H=2.
* After **any** permitted prefix of Orders18 ending with an
  even step of 2-part H≥4, the same is true with at most
  finitely many exceptional rational tests for each fixed H.
  The exceptions constrain a suffix of the prefix. They require
  a bounded cofactor at the final even step and a bounded
  positive rational number defined below.

The new step has no extra 3 in its denominator. It need not
satisfy the old hypotheses for later steps. These assertions
do not establish unrestricted alternation.

## A square obstruction with two parameters

Write ζ for a primitive sixth root and K=ℚ(ζ). Let H≥2
be a fixed power of two, t=b/a≥1 a reduced positive rational
with ν₂(t)≥2 and D a positive integer. Consider

    a^H+b^H−2D b^H ζ  a square in K.                                (1)

Under the height input there are only finitely many (t,D)
satisfying (1) **if H≥4 or if t is integral**.

Put A=a^H+b^H. A square root is an algebraic integer r+sζ,
with r,s ordinary integers. Hence

    r²−s²=A,       s(2r+s)=−2D b^H.

Since |r|>|s|, the two nonzero integer factors r±s have
absolute values at most A. Thus D≪A²/b^H≪b^H. This also
bounds every parameter for bounded b.

### Independent parameters

Suppose there are infinitely many examples, with b tending
to infinity. Use the sequence field over ℚ and put

    X=t^H,      Y=2D b^H/A,       T=H log b,
    g=gcd(2D,A),      U=log(2D/g).

The logarithmic heights satisfy h(X)=T, h(Y)=T+U+O(1) and
U=O(T). If X,Y are algebraically independent, mark 0,−1,∞
on the first projective line and 0,∞,ζ,ζ⁻¹ on the second.
The rational-point truncated inequality on the product gives

    T+2h(Y) ≤ log(ab)+log A+U+h(Y)+o(T).                             (2)

Indeed the first line charges only primes of abA. The poles
of Y are already covered by A and its zeros by b and 2D/g.
The two conjugate marks cost at most h(Y)+O(1), since writing
Y=v/u in lowest terms, u²−uv+v² is an integer square. This
follows by taking the norm of (1) and dividing by g². The
boundary is normal crossings over the algebraic closure and
its log canonical degrees are one and two. Thus (2) uses
only the same product input as the preceding papers.

Cancelling h(Y) and substituting its value gives
T≤log(ab)+o(T), impossible since log(ab)≤2T/H, or at most
T/H for integral t.

### Dependent parameters

Otherwise the sequence lies generically on a fixed curve
with function field ℚ(t,D,R,S), where R=r/a^(H/2) and
S=s/a^(H/2). Indeed t is nonconstant and D,R,S are algebraic
over ℚ(t) by the dependence and

    (R+Sζ)² = 1+t^H(1−2Dζ).                                         (3)

The conjugate identity holds too. Work on its smooth
projective model. The rational sequence field has no new
algebraic constants over ℚ.

If D is constant and H≥4, the cover of the t-line given by
(3) and its conjugate has degree four geometrically. The two
radicands have disjoint simple zero sets of size H, so are
independent square classes. Each of the 2H branch points
contributes two to Riemann–Hurwitz and infinity is unramified.
The genus is 2H−3>1, contrary to the unmarked curve inequality
on the generic sequence. The field is precisely this cover
over the algebraic closure since the two square roots recover
R,S.

In every other case we have a nonconstant integral parameter:
D when nonconstant, or t when t is integral. Mark its poles
on the curve. The truncated count is negligible by integrality,
so the curve has genus zero and at most two geometric poles
of this parameter, by the curve inequality as in
[Order10](Order10.md). If there are two, they are conjugate:
two rational poles would give a rational coordinate with
zero and pole there whose values and reciprocals are units
outside a fixed finite set. More precisely integrality of
the parameter bounds both the numerator and denominator of
this coordinate even at the fixed primes, since the parameter
is a Laurent polynomial with nonzero extreme coefficients.
The coordinate then has bounded height, impossible.

Let d be the degree of t. First suppose D is nonconstant.
Its poles are not zeros of t: after passing to a subsequence
with D tending to infinity the real points approach a pole
where t≥1 in the limit, and any second pole is conjugate.
At a pole of D, of order e, put m equal to the pole order
of t there, or zero when t is a unit. The identities (3)
give R and S pole orders at most (Hm+e)/2 with at least
one attaining this bound. Since

    (R+S)(R−S)=1+t^H,

the leading terms of R and S must agree up to sign. Choose
v from R+S and R−S cancelling these leading terms. The same
choice works at every pole of D by conjugacy. The other
combination has pole order (Hm+e)/2, so v has pole order
at most (Hm−e)/2, where a negative upper bound denotes a
forced zero. In particular v has poles only above poles of
t, and their total degree is at most Hd/2. This also follows
directly from (3) at all other places.

The chosen v cannot be constant. At a zero of t the two
square roots are each ±1, so a rational constant v must
be ±1 (opposite signs give a nonrational value).
If R+S=±1, solving the two identities gives D=1/2+t^H/8,
which is not integral since ν₂(t)≥2 and H≥2. If R−S=±1
the same computation gives a negative D.

At every zero of t of order m, (3) and its conjugate show
that both roots are constant up to order Hm, since D is
regular there. Thus dv vanishes to order at least Hm−1.
Its zeros have total degree at least (H−1)d. On the other
hand its pole degree is at most Hd/2 plus the number of
distinct poles of t. Since a differential on a rational
curve has degree −2, this gives

    (H−1)d ≤ Hd/2+d−2,

impossible for H≥4. For H=2 and t integral, mark the union
of the poles of t and D in the genus argument. There are at
most two, and since D is nonconstant they form the same
single pole or conjugate pair for each function. Therefore
the cancellation at the poles of D strictly lowers the
pole degree of v below d. Then dv has fewer than d zeros,
again impossible.

It remains to consider H=2, integral t and constant D.
Here R,S have poles only above the at most two poles of t
and each has pole degree at most d by (3). The differentials
dR,dS vanish along the same divisor of degree at least d
at the zeros of t. Each nonzero one consequently attains
the full available pole divisor and has exactly that zero
divisor. They are proportional if both are nonzero. Thus
R,S satisfy an affine linear equation even if one is constant.
But they lie on the nondegenerate conic

    2D R²+2RS+(1−2D)S²=2D,

whose quadratic determinant is −(4D²−2D+1). A line has
only finitely many points on it, contradicting nonconstant
t. This finishes the finiteness proof.

## Application to the mixed endpoint

Let the next mark be P(q) with q≡1 modulo three and exponent
an odd multiple of three. Assume the immediately preceding
map is Q(Y)=(Y^H+1)/(2D). As in Orders18, invert starting
at ζ. All power inversions have exact degree by choosing the
dyadic place near one. At each earlier quadratic, including
the starting one, write its equation as P(V)=3J U. Its
discriminant is 12J(U−c) with c=1/(4J). In the composition
from U to ζ, let W be the part before the last Q, possibly
the identity. Thus Q(W(U))=ζ. Suppose all downstream degrees
have already been obtained.

Write W(c)=a/b in lowest terms, t=b/a. Then t≥1 since all
maps preserve the interval (0,1] and c lies in it. The
2-order of c is at most −2 and is multiplied by two at
each mixed step or multiplied by the power and decreased
by one at each pure step. Hence ν₂(t)≥2. The norm to K of
the discriminant, up to rational squares, is precisely

    W(c)^H+1−2Dζ.

Indeed the monic minimal polynomial of U over K is
(W(Y)^H+1−2Dζ)/lc(W)^H. Both its degree and H are even.
Clearing b^H gives exactly (1). Thus, outside the finite
tests above, no such quadratic can split. All remaining
subdivision tests of Orders18 apply unchanged, including
the trace argument at three. The new numerator gives a
prime of twice the input rate under tightness, or its full
charge if missing from the initial field.

For H≥4 the finite tests concern only a bounded suffix for
fixed H. Indeed bounded t bounds the length of W by its
dyadic order. Working backwards, each output value in (0,1]
bounds the cofactor of the preceding map, because its
numerator is at most two. The same dyadic order bounds
every earlier power within W. Thus the starting J of this
suffix is bounded too. In particular for a string of pure
steps alone the only quadratic tested is the seed.

## No exceptions after one pure step

For a single Q after the initial prime, W is the identity
and t=4J is integral. Thus even when H=2 a split would force
bounded J, where the initial binary cofactor is B=3J.
But each fixed prime l|J is different from three and
divides P(2^m) with ν₃(m) tending to infinity. The order of
2^m modulo l is six, so ν₃(ord_l(2))=1+ν₃(m), impossible.
Hence bounded J requires J=1 on the ultrafilter.

For t=4, equation (1) is impossible directly. Put L=4^H.
Then r²−s²=1+L implies r odd and 4|s by reduction modulo
eight. Thus ν₂(2r+s)=1 and s(2r+s)=−2DL forces L|s.
But |r|>|s| and (|r|−|s|)(|r|+|s|)=1+L imply
2|s|≤L, a contradiction since s≠0. This last calculation
also works for any quadratic with J=1 immediately before
the last Q.

Consequently at every initial seed with even exponent and
a first child of odd exponent divisible by three, the
second step takes its full mixed rate, irrespective of
the first child's residue. The argument for residue −1 is
already in Orders18. If a family has bounded tight radical,
the contribution from such a seed of rate w is at least
(1+3H)w counting its three different primes. These charges
can be added across the qualifying seeds since the rates
have different 3-orders. The result leaves later switches
and the finite rational tests for longer suffixes open.

## Exact arithmetic controls

For t=4j with j=1 modulo six the relation (1) can be checked
for every D at once by factoring A=1+t^H. Choose r>0 so
s<0 and put v=r+s, u=−s/2. Then v is a positive divisor
at most √A, u=(A/v−v)/4 and D=2u(u+v)/t^H. The following
exact integer loop found no positive integral D, testing
1,664, 58 and 3 divisor candidates in the respective ranges.

```python
from math import isqrt
for H, bound in [(2, 3000), (4, 160), (8, 12)]:
    count = 0
    for j in range(1, bound + 1, 6):
        L = (4*j)**H
        A = L+1
        for v in range(1, isqrt(A)+1, 2):
            if A % v or (A//v-v) % 4:
                continue
            u = (A//v-v)//4
            count += 1
            assert not u or 2*u*(u+v) % L
    print(H, count)
```

These checks do not enumerate the ineffective finite set or
test the geometric inequality.
