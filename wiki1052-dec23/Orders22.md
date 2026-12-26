# Removing both cofactor caps after a preceding power of four or higher

Use [Orders20](Orders20.md) and its conditional height hypotheses.
Suppose the step before a final pure square is also pure, of
fixed 2-part h≥4. Then only finitely many reduced critical values
t can satisfy the obstruction (1) there. **Both cofactors may
vary without restriction.** The conclusion concerns the quadratic
test through this pair, not every possible quadratic test with
a shorter suffix. For a first pure step of power at least four
followed by a square, the seed is the only quadratic to test.

The new argument uses a quadratic differential whose leading
terms cancel at every pole of the critical value 1/t. The
borderline h=4 requires the radical saving for the preceding
input in Orders20 and a second calculation at the zeros of
1+u⁴.

## The hypothetical exceptional curve

Fix h and suppose an unbounded sequence of exceptional t exists.
Write u=b₀/a₀ as in Orders20 and set

    X = 1/t = (1+u^h)/(L u^h).

The results of Orders20 and [Orders21](Orders21.md) put all
the functions below on a genus-zero curve and allow us to assume
that D,L are both nonconstant integral parameters. Their poles
coincide, consisting of s=1 or 2 points, conjugate when two.
No pole of D is a zero of u. If u is finite at a pole of D
then 1+u^h does not vanish there, by positivity at the real
limit and conjugation as in Orders21. Hence X has a zero at
each of these poles. Write e=deg u, d=deg t, n=deg D and
k for the number of geometric zeros of u.

We first record a degree bound implicit in Orders20:

    n ≤ 2(k+s−2).                                                    (1)

Indeed at a pole of D of order p, write m>0 for the pole
order of t. The chosen smaller combination v of R±S has
signed pole order m−p/2, by the cancellation argument there.
This implies dv has signed pole order at most m−p/2+1,
including when v vanishes there. Away from this set the
poles of t are above 1+u^h=0, giving at most he points.
At all zeros of t, dv has zero orders totalling at least
2d−k₀, with k₀ the number of those zeros. Thus by the
degree −2 of a differential,

    2d−k₀ ≤ d−n/2+s+he−2.

Each zero of u of order l contributes at least hl to the
zero divisor of t, so k₀≤d−he+k. This proves (1).

## A quadratic differential

Work over the algebraic closure, and set

    a=−2ζ, b=−2 bar(ζ),     A=1+aD, B=1+bD,
    Y=X(R+ζS),              Z=X(R+bar(ζ)S).

Here ζ is primitive of order six, and R,S are as in Orders20.
Then Y²=X²+A and Z²=X²+B. Put ω=dX/X and define

    Ω = [B(dY)²−A(dZ)²+(A−B)(dX)²]/(a−b) − dD ω.

At a pole of X of order m, D is regular and Ω has order at
least 2m−2. Indeed the exact identity

    (dY)²−(dX)²
       = −Aω² + dA ω + (Aω−dA/2)²/(X²+A)

and its companion for Z cancel both leading terms because
B dA−A dB=(a−b)dD. The last terms have the claimed orders.

Away from D poles and X poles the functions X,Y,Z are regular.
Only the zeros of X may give a pole, at most simple through ω.
There are at most he such points away from D poles.

At a pole of D let p be its order and m>0 the zero order of X.
For a local coordinate z the leading term of Ω is

    (p²/2+pm) D (dz/z)².                                            (2)

To check the cancellation here, substitute
dY=(2X dX+dA)/(2Y) and likewise for Z. The terms involving
X or dX inside the bracket have strictly higher order than
−p−2, including the error in replacing Y² by A and Z² by B
in the denominators. The remaining bracket divided by a−b is

    (dD)² (aB+bA)/(4AB),

with leading term (dD)²/(2D). Subtracting dD ω gives (2).
In particular Ω is nonzero.

The poles of X include the zeros of u, so its contribution
to the zeros of Ω is at least 2he−2k. A quadratic differential
on a rational curve has degree −4. Hence

    2he−2k ≤ he+n+2s−4,
    he ≤ 4k+4s−8 ≤ 4e.                                              (3)

This excludes h>4. Equality for h=4 forces s=2, k=e,
n=2e, and equality at every stage in the divisor counts.

## Why the preceding input has the same two poles

Use the height per degree λ on this curve. Mark both poles of
D and all e simple zeros of u. These sets are disjoint, and D
is integral. The truncated curve inequality gives

    eλ ≤ log rad(b₀)+o(λ) ≤ log b₀−(log a₀)/2+o(λ).

The second bound is the one-step-earlier saving from Orders20,
also valid for the initial integral input. Since u≥1, we have
log b₀=eλ+o(λ). Thus log a₀=o(λ). Mark instead the union
of the poles of u and D. The count is negligible, so the union
has size at most two. Therefore u has the same two poles,
each of order e/2 by conjugacy.

## Excluding equality

Choose a coordinate z over the algebraic closure with these
poles at zero and infinity, and write δ=z d/dz. The functions
u,D are Laurent polynomials of pole orders e/2 and e at both
ends. The pole orders of L at both ends also agree; write l
for this common positive order.

Equality in (3) means Ω has order exactly six at each simple
zero of u. All 4e zeros of 1+u⁴ are simple and must give
simple poles of Ω, hence simple zeros of X. The other poles
of Ω have order e+2 by (2). There are no other zeros or poles.
The divisor therefore gives a nonzero constant c such that

    Ω = c u⁶/(1+u⁴) (dz/z)².                                        (4)

At a zero of 1+u⁴ compare the simple pole from −dD ω with
(4). This gives

    4 δD δu + c u³ = 0

there. The left side has pole orders at most 3e/2 at zero
and infinity and no other poles. It has at least 4e distinct
zeros, so must vanish identically. But at infinity this
identity gives

    c = −2e² lim D/u²,

whereas (2) and (4) give c=(e²/2+el) lim D/u². The limit
is nonzero, a contradiction. This proves finiteness.

The argument does not bound the exceptional list effectively.
For h=2, inequality (3) alone leaves room, including the case
of two consecutive pure square steps.

## Two consecutive squares with a bounded earlier cofactor

There is a further consequence when h=2. Suppose u itself
comes from one earlier step with bounded cofactor M, either

    u = M v^j / F(v),   F(v)=1+v^j,    j≥2 a fixed power of two,
    u = M v² / F(v),    F(v)=1−v+v²,   j=2.

Here v is now the reciprocal critical input at that earlier
step, unrelated to the smaller combination used in (1).
The pure cofactor M is at least two, the mixed one at least
three. Then **only finitely many reduced t are possible**
even if D and L are both unbounded. Thus for an unbounded
obstruction family through two consecutive squares, either
u is the initial 4J and tends to infinity, or the preceding
cofactor must tend to infinity. In the latter case u also
tends to infinity since v≥1.

Fix M by subselection. The parameter v is algebraic over the
existing exceptional curve, hence the enlarged curve is
again rational by the integral parameter D. Put

    G(v)=F(v)²+M²v^(2j),    X=G(v)/(L M² v^(2j)).

Repeat (1)–(3) with v in place of u, 2j in place of h and
G in place of 1+u^h. Only the degree, nonzero constant and
nonvanishing at the real limit are used in those counts.
At a pole of D the function v cannot vanish since v≥1 on
the sequence and the poles are conjugate if necessary. Also
v satisfies the same earlier radical saving as u did,
since it is itself a reciprocal critical input. Thus 2j>4
is impossible, while 2j=4 forces equality throughout and v
to share the two poles of D.

Write e=deg v on the enlarged curve and retain δ=z d/dz
with those two poles at zero and infinity. As in (4),

    Ω = c v⁶/G(v) (dz/z)².

At each zero of G the residue calculation now gives

    δD δv = B(v),        B(T) = −c T⁶/G'(T) modulo G(T),

where B is the representative of degree below four. The
identity holds globally since there are 4e distinct points
and the pole degree of the difference is at most 3e.
For the two choices of F the leading coefficients of B/c
are respectively

    −(M²−1)/(4M²(M²+1)),
    −(8M⁴−9M²−3)/(2M²(M²+1)(16M²+9)).

Both are strictly negative. At infinity (2) gives

    c = (1+M²)(e²/2+el) lim D/v²,

whereas δD δv divided by v³ tends to (e²/2) lim D/v².
The global identity therefore requires a positive leading
coefficient for B/c. This contradiction proves the assertion.

The following exact symbolic check verifies the two remainders.

```python
import sympy as s
t, M = s.symbols('t M')
for f in (1+t*t, 1-t+t*t):
    g = f*f + M*M*t**4
    b = s.rem(-t**6*s.invert(s.diff(g,t),g,t),g,t)
    print(s.factor(s.Poly(b,t).LC()))
```
