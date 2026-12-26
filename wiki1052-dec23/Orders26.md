# The two pole limits exclude the mixed preceding step

Under the conditional hypotheses of [Orders20](Orders20.md),
**only finitely many reduced critical values t can obstruct
the quadratic test after a mixed step followed by a pure
square**. Neither cofactor needs a bound. The proof also
covers the two pure squares of [Orders25](Orders25.md).

## A determinant identity

Suppose an unbounded family exists. By [Orders24](Orders24.md)
we are in the two-pole equality case. Use the Laurent
normalisation of Orders25, which works unchanged with
f=1−u+u² or f=1+u². In particular with δ=z d/dz,
at zero and infinity u,L,D have pole orders k,m,2r
respectively, where k,m,r are positive and m≠r. Write

    A=(x,y),       B=(h,j),       t=L u²/f.

These pairs of Laurent polynomials satisfy, with primes
denoting δ and dots denoting bilinear scalar products,

    A·B=2f,       A′·B=A·B′=f′,
    xy=fv,        hj=fw,        vw=1+t²,
    δ log(x/y)=i v′/(tv),       δ log(h/j)=i w′/(tw).

Here δ log denotes the logarithmic derivative. The last
two identities are those for C/I and E/J in Orders24,
unaffected by the common rescaling. Define

    uS=det(A,A′),       uT=det(B,B′).

At all zeros of u the projective ratios are stationary.
Since those zeros are simple, S,T are Laurent polynomials.
This uses no separate stationarity of the coordinates.

We claim that

    S T′−S′ T = 2f (A′·B″−A″·B′)/u².                              (1)

Indeed write P=det(A,A′), Q=det(B,B′), g=A′·B′.
Then PQ=2fg−(f′)² by the determinant of scalar products.
More directly, the same determinant formula gives

    P Q′ = 2f A′·B″ − f′ A·B″,
    P′ Q = 2f A″·B′ − f′ A″·B.

The last terms agree since A·B″=A″·B=f″−g.
Subtracting and dividing by u² proves (1).

Consequently (S T′−S′ T)/f has no pole on the punctured
line. At zeros of u this follows from S,T being Laurent
and f=1. Everywhere else it follows from (1), including
at multiple zeros of f.

## Incompatible end values

The logarithmic derivatives above give

    S=−i f v′/(ut),      T=−i f w′/(ut).

Write ε=1 at infinity and −1 at zero. At each end v,w
have signed pole orders m−r,m+r respectively. Hence

    v′/v → ε(m−r),       w′/w → ε(m+r).

As f/u² tends to one and vw/t² tends to one, we have

    ST/f = −(f/u²)(vw/t²)(v′/v)(w′/w) → −(m²−r²).

The signed pole orders of S,T are k−r,k+r, respectively,
by the same formulas. Thus

    (S T′−S′ T)/f = (ST/f)(T′/T−S′/S) → −2εr(m²−r²).

These limits are finite, nonzero and opposite. Yet the
function on the left has no other poles, so it must be
constant on the projective line. This contradiction proves
the assertion.

Together with Orders22 for higher powers, the remaining
exceptional tests through any fixed preceding step in
Orders20 and a final pure square have only finitely many
reduced t. This finiteness is ineffective and does not
by itself exclude all bounded exceptional suffixes.

## Direct proof for every preceding power

The determinant argument yields a shorter proof of the whole
finiteness assertion using just Orders19 and Orders20. It
bypasses the intermediate curve restrictions of Orders21–25.

Suppose an unbounded family exists for a fixed preceding
step. On the rational curve of Orders20 let

    t=L u^h/f,    f=1+u^h (h≥2 a power of two)
                  or f=1−u+u² (h=2).

The poles of D consist of one point or a conjugate pair.
The poles of L are among these and, unless L is constant,
coincide with them by conjugacy. At each D pole, u is
either infinite or finite real and nonzero. Indeed rational
points with D tending to infinity approach a real pole
after subselection, u≥1 there along the sequence, and a
second pole is its real quadratic conjugate. In particular
f/u^h has a finite strictly positive limit at each D pole,
even if the finite conjugate value of u is negative.

Write p for the pole order of D, m for that of L (zero
if constant). These orders agree at conjugate poles.
There t has signed pole order m, with a nonzero real value
if m=0. Take the smaller and larger combinations v,w of
R±S as in Orders19. Since vw=1+t² their signed pole
orders are exactly

    α=m−p/2,       β=m+p/2.

The choice is the same at conjugate poles. In particular
β>0. Also v is nonconstant by the constant-combination
argument of Orders19, using integrality and ν₂(t)≥2.

With one pole put it at infinity and use δ=d/dz. With
two put them at zero and infinity and use δ=z d/dz.
Primes denote δ. Consider the rational function

    C = f (v′w″−v″w′)/(u^h t²).                                     (2)

This is nonzero. Otherwise w′/v′ is constant so w is
affine in v, impossible at a D pole by β>max(α,0).

### Regularity away from the D poles

At a zero of t of order q both v and w are constant
modulo order 2q by the square identities. The determinant
in (2) has order at least 4q−2, since the terms of
order 4q−3 cancel. Division by t² leaves order at least
2q−2. The factor f/u^h is regular except at a zero of u
of order b. There q≥hb≥2, so 2q−2−hb≥0.

At a pole of t of order q, v and w each have pole order
q by the square identities and their product. Subtract
a constant multiple of v from w to cancel the leading
term without changing the determinant. For q≥2 its pole
order is now at most 2q+2≤3q. For q=1 the modified w
is regular, so its derivatives are regular and the pole
order is at most three. But f/u^h=L/t vanishes to order
at least q since L is regular. Together with 1/t² this
cancels the full possible pole.

At all other points v,w are regular by the square
identities, and u cannot vanish. Thus (2) has no poles
away from the D poles.

### The two ends

First use the logarithmic derivative z d/dz as operator
at infinity and at zero if present. With ε=1 at infinity
and −1 at zero, the logarithmic-coordinate derivatives
satisfy

    v′/v → εα,    v″/v → α²,    w′/w → εβ,    w″/w → β².

This includes α=0. Hence (2) for this operator tends to

    ε αβ(β−α) lim [(f/u^h)(1+1/t²)].

The limit in brackets is finite and strictly positive
at each end. In the one-pole case the operator actually
chosen was d/dz. Its determinant is z^(−3) times the
logarithmic-coordinate determinant, so C tends to zero
at infinity. In the two-pole case both limits are finite
and either both zero or of opposite signs.

Thus C is regular everywhere and must be constant. None
of the listed end behaviours is compatible with a nonzero
constant. This proves conditional finiteness simultaneously
for all fixed preceding steps under consideration.
