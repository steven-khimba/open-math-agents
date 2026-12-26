# A product of differentials excludes bounded preceding cofactors

Under [Orders20](Orders20.md), consider a pure step of fixed
power h followed by a pure square step, then the mixed endpoint
at a prime congruent to one modulo three. Write L=2D₀ for the
cofactor of the first of these two pure steps and 2D for that of
the square step. In the notation of Orders20 the earlier
quadratic test uses

    f=1+u^h,      t=L u^h/f,        t=b/a in lowest terms.

**For bounded L only finitely many reduced critical values t
can obstruct the test** in either of the following situations:

* h≥4, with arbitrary previous critical input u;
* h=2 and u integral, in particular u=4J at a seed or
  immediately after the earlier quadratic being tested.

There is no bound on D in advance. This complements the bounded
D result of Orders20. In particular with two pure steps from
an initial seed and the second power two, any unbounded family
of exceptions must have both pure cofactors unbounded after
passing to the threshold limit. The earlier finite tests are
ineffective. The result still permits finitely many exceptional
suffixes with bounded cofactors.

## A derivative with controlled poles

Suppose an unbounded sequence of exceptional t exists. Fix L
by taking a subsequence. Use the resulting genus-zero curve
of Orders20 with nonconstant functions t,D,u,R,S. Its defining
identities include

    (R+ζ S)² = 1+t²(1−2Dζ),       ζ primitive of order six,

and the conjugate equation. The poles of D form one rational
point or a conjugate pair. No pole of D is a zero of u. If
u is finite there, pass to a real limit of the rational points
with D tending to infinity and u≥1. At the approached pole
the limiting value is at least one, so f does not vanish.
The same nonvanishing holds at its conjugate.

Define

    V=f(R+S),     W=f(R−S),     U=u^h,      A=1+L²,
    VW=1+2U+A U²=:P(U),
    Q=(dV/dU)(dW/dU).

Write e=deg u. At every zero of u of order m, the two roots
R+ζS and R+bar(ζ)S are each a sign up to terms of order
at least 2hm. Therefore with nonzero constants v,w, vw=1,

    V=v(1+U)+O(U²),       W=w(1+U)+O(U²).

Here the O notation bounds local orders and all differentiations
are in characteristic zero. In fact

    Q = 1+2L² U+O(U²).                                                (1)

To see this write V=v(1+U+E), W=w(1+U+F) with E,F of order
at least 2hm. The product gives E+F=L²U²+O(U³). Differentiate
with respect to U, losing at most hm in order; the product
of the two derivative errors has order at least 2hm. This
proves (1). In particular Q−1 is nonzero and has at least
he zeros with multiplicity.

We count poles at the ramification of u and at the poles of D.

* Away from poles of D and u, both V,W are regular. Indeed
  f(R+ζS) and its conjugate have regular squares
  f²+L²U²(1−2Dζ) and its conjugate, even where f vanishes.
* At any pole of D with u finite the product VW is a unit.
  Indeed P(U) is strictly positive on real values, and use
  conjugacy again. Thus V and W have opposite orders. In
  a local parameter their differentiated product has order
  at least −2. In general this permits two extra pole orders
  here, so we count such points separately below.
* At a pole of u, of order m, the orders of V,W sum to
  −2hm by their product. Each differentiation with respect
  to U increases order by at least hm, so Q is regular.

More precisely if l is the number of poles of D where u is
finite, the preceding calculation gives at most two additional
orders per such point beyond twice the ramification excess.
Let k₀,k∞ count distinct zeros and poles of u over the
algebraic closure. Riemann–Hurwitz leaves k₀+k∞−2 units
of ramification outside them. Consequently

    he ≤ 2(k₀+k∞−2)+2l.                                              (2)

The correction matters in the unrestricted case.

## Arbitrary u and h≥4

Since k₀,k∞≤e and l≤2, (2) excludes h>4. Equality for
h=4 requires l=2, all zeros and poles of u simple, and
equality at every point of the pole and zero counts. Take
a coordinate z over the algebraic closure with the two
poles of D at zero and infinity, and write δ=z d/dz.
Then the prescribed divisor forces

    Q−1 = c u⁴/(δu)²

for a nonzero constant c. Indeed at each simple pole of u the
orders cancel, at a simple zero the right side has order four,
at any other ordinary point the poles account exactly for
twice the ramification excess, and at zero and infinity the
factor z in the derivative adds the two extra pole orders.

Equation (1) now shows (δu)² is a nonzero constant up to
order four at each zero of u. Since δu is a unit there,
δ²u vanishes to order at least three. This accounts for
at least 3e zeros. Its only poles are the e simple poles of
u, each contributing at most three. But δ²u also vanishes
at zero and infinity since u is regular there. This is
impossible: δ²u is not identically zero by any pole of u.

## Integral u with h=2

Since u and D are both integral their poles coincide in one
rational point or a conjugate pair, by the curve argument
of Orders20. Hence l=0 and k∞≤2. Equality in (2) requires
two poles, every zero of u simple and every available order
attained. Use z with poles of u at zero and infinity. Both
pole orders are k=e/2. With the same δ as above we have

    Q−1=c u²/(δu)²

by checking divisors. This time (1) shows δ²u vanishes at
each simple zero, and δ²u has no other poles than those
of u with at most their orders. Thus δ²u/u is constant,
equal to k² by comparison at a pole. In Laurent polynomials
this means u=a z^k+b z^(−k) with ab nonzero. Put C=4ab,
so that (δu)²=k²(U−C). Matching (1) gives

    Q = 1−2L² C U/(U−C).                                             (3)

At either pole of u let m,n be the signed pole orders of V,W.
They sum to 4k. Each order is the same at the two conjugate
poles since V,W are rationally defined. They have no other
poles, so m,n are nonnegative. By the leading terms and
VW=P(U), the value of Q there is A mn/(4k²), including zero
when one function is regular at both poles and hence constant.
In particular (3) implies C is real and C≤1/(2L²).

Finally differentiate VW=P(U). The square of
(W dV/dU−V dW/dU)/2 is

    (1+A U)²−P(U)Q
       = L² U² [2+(4−A)C+A(1+2C)U]/(U−C).

Both U and U−C are squares over the algebraic closure of
the constant field in the rational parameter z. A linear
expression in U with nonzero slope can be a square only
if its zero is at 0 or C, since every other finite fibre
of U consists of simple points. The constant case would
require C=−1/2, giving Q at infinity equal to 1+L²=A,
so m=n=2k. This is impossible: at a common pole of D
and u the squared roots f²+L²U²(1−2Dζ) and its conjugate
have pole orders strictly greater than 4k. At least one of
V,W must have pole order greater than 2k.

The bracket evaluated at C equals 2P(C)>0 since C is real.
Its constant coefficient can vanish only for
C=2/(L²−3) since L≥2. But this exceeds 1/(2L²).
This excludes the last equality case, proving the result.

## Variable L must also have appreciable radical

In fact under either set of hypotheses, along any unbounded
obstruction sequence one must have

    log rad(L) ≫ log b₀,

where u=b₀/a₀ in lowest terms, as in Orders20. The implicit
positive constant may depend on the fixed preceding power.
Otherwise take a subsequence with the ratio tending to zero.
Use the same curve as before with L now nonconstant, since
the constant case has been excluded. Mark every pole of D or
L and every zero of L. The count is negligible by integrality
and the assumed radical bound. Therefore these marks occupy
at most two points. The pole of D and L is a single rational
point, and L has a single rational zero. This last point
cannot be a zero of f since h is even and u is rationally
defined. If u is integral its only pole must also be the
common pole of D and L.

The same Q can be used, with VW=(1+U)²+L²U². The pole and
zero count now gives

    he ≤ 2(k₀+k∞−2)+2l+1,                                           (4)

where l≤1 counts poles of D at which u is finite. We give
the details since both the varying coefficient and possible
coincidences of marks matter.

At each zero of u let m be its order and s≥0 the order of L.
The earlier expansions for V/f and W/f have errors of order
at least 2hm+2s. Differentiating with respect to U gives
Q−1 of order at least hm+2s. More precisely the first term
is d(L²U²)/dU, of order hm+2s with nonzero leading coefficient
in characteristic zero. All further terms have greater order.
Thus Q−1 is not identically zero.

At the unique zero of L of order s>0, if u is finite and
nonzero, write r for its local ramification index. The function
f is a unit here. Then V/f and W/f are constants up to order
2s and the derivatives with respect to U lose r orders.
The order of Q−1 is at least 2s−r when r≤2s, and at least
4s−2r when r>2s. Both bounds are at least 2s−1−2(r−1).
If u has a pole instead, t vanishes to order s and again
V/f and W/f are constant up to order 2s. Since differentiating
with respect to U gains the pole order of U, the order of
Q−1 is at least 2s.

At the unique pole of L of order n, the sum of orders of
V,W is −2n if u is finite (necessarily a nonzero unit),
or −2n−2hm at a pole of u of order m. Thus the earlier
bound on pole orders increases by at most 2n. Since the
zero and pole orders of L are equal, the gains and losses
cancel up to the single unit allowance in (4). All other
places obey the previous bounds. This proves (4).

For h≥4 the right hand side is at most 4e−1, impossible.
For integral u and h=2 we have k∞=1 and l=0, giving at
most 2e−1, also impossible. This proves the claimed radical
lower bound. It still allows L and D to vary simultaneously
with many distinct prime factors.
