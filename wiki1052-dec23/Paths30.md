# A repeatable linear alternative in a single pure gap

Use the binary start and conditional accounting of
[Runs27](Runs27.md). Write p=P(X)/(3J₀), P(X)=X²−X+1.
After the seed allow any string of completed blocks

    Q_i then S_i,      Q_i(Y)=(Y^h_i+1)/(2D_i),
    S_i(Z)=P(Z)/J_i     or     S_i(Z)=(Z+1)/M_i.                     (1)

Here h_i≥2 is a power of two, D_i,J_i are odd and one modulo
three, M_i is even and prime to three, and J₀ is odd and one
modulo three. As usual the intermediate values are actual odd
primes, and denominators have negligible log height. For the
linear choice the power output is 1 modulo four, so ord₂ M_i=1.
Use either choice at the positive residue modulo three.
Write T for the mixed choice and L for the linear one.

The following degree tests do not require completed blocks
themselves to have passed a degree test.

1. Append Q of power h, cofactor 2D with D≡1 modulo three.
   The **linear** mark Q(Y)+1 at its output persists in full
   on every required subdivision if

       v=ord₃(2D+1) is odd,    v<h,    (2D+1)/3^v ≡ −1 modulo 3.    (2)

   In particular D≡7 modulo nine suffices for every h.
2. At the output of any string (1), a new power mark of
   exponent H≥4 persists in full. For H=2 the same holds
   with just the following test on the last completed block,
   now using i for the imaginary unit and omitting indices.

       Last T      J ≠ 1.
       Last L      −(2D+1)+2D M i is nonsquare in ℚ(i).              (3)

   With an empty string the ordinary seed power test applies.
   At a last T with J=1 one can peel as in Runs27. At a last
   L failing (3), a factor of half the entire degree persists
   on every required subdivision.
3. At a mixed endpoint after an additional Q with D≡1 modulo
   three, **all inversions except possibly the seed** have full
   degree, even with linear blocks interspersed. If the seed
   passes, so does subdivision. For the very first such block
   the seed passes by [Descent29](Descent29.md).

Thus a single-gap path may use the full mixed choice whenever
that mark passes and use the linear choice instead under (2)
without losing its present rate. This can be done arbitrarily
many times, including directly after a previous linear choice.
Each completed block increases the rate at least twofold.

For example, under bounded tight radical the following behaviour
is impossible indefinitely from any fixed visible binary seed.
Take power steps at even exponents, take the linear step at
each intervening positive residue odd exponent, and suppose
these exponents continue alternating, each power cofactor has
D≡7 modulo nine, and each required Gaussian test passes.
The odd exponents here need not be multiples of three.
A missing persistent mark gives its usual diffuse charge.
The argument does not guarantee (2) or (3) and does not
continue the original word through an arbitrary proper factor.

## A monomial reduction and the linear endpoint

At three the complete blocks in (1) reduce respectively to

    Y^(2h_i),      −Y^h_i/M_i,

because P(Z)≡(Z+1)² and 2D_i≡−1. For the new linear mark
write V for the input to the final Q. Then V^h=−(2D+1).
The absolute 3-order of V is v/h. The reduced denominator h
forces local degree h, with residue field 𝔽₃ and total
ramification. Moreover 3 is square here, since V^h/3^v is
a unit reducing to one and v is odd. Hence −3 is nonsquare
and remains so in every totally ramified extension.

Invert the completed blocks. If the current output is U with
absolute order 0<r<1 having odd numerator and reduced denominator
equal to the current ramification index, the inverse of T gives

    4J_i U−3   of order r,     Z+1 of order r/2,

by the quadratic formula. Thus the quadratic extension is
totally ramified. The inverse of L gives Z+1=M_i U of order
r instead. The preceding pure inversion is

    Y^h_i = 2D_i(Z+1) − (2D_i+1).

The right side has the order of Z+1. The denominator therefore
grows by h_i and all these inversions have full degree.
At the seed the discriminant is −3 (1−4J₀ U) with U of
positive order. The unit in parentheses is locally square
and −3 is not. This proves full degree through the seed.

For the mixed test in part 3 start instead at a primitive sixth
root ζ. Its field has absolute index two at three, and
2Dζ−1 has absolute order 1/2. The same calculation gives every
degree up to the seed. Here −3 is already square, explaining
why the new linear target changes the seed test.

## The power endpoint does not accumulate square tests

For H≥4 use the norm and Fermat descent argument at the end of
[Paths27](Paths27.md). Each critical output is positive and
remains positive through all subsequent maps. A failed
inversion would make C^H+1 square for a positive rational C,
impossible. The field contains i, excluding the exceptional
negative four times fourth powers as well.

For H=2 start at i. If the final block ends in T, invert
P(Z)=J i. Its discriminant 4J i−3 has rational norm 16J²+9,
square only if J=1 by factoring the difference of squares.
For J≠1 this gives the full quadratic degree. At three the
two roots are already in the unramified quadratic completion
of ℚ(i), since the discriminant reduces to i, square in 𝔽₉.
The residue of Z+1 has order eight, since its square is i.
The next inversion Y^h=2D Z−1 has right side reducing to an
element of order eight, and each root reduces to order 8h.
It gives the full degree h locally.

If the final block ends in L, its whole inverse equation is

    Y^h = A = −(2D+1)+2D M i.

By the binomial criterion this has degree h over ℚ(i) if A
is nonsquare there. The residue of A has order four. Hence
every Y reduces to an element of order 4h≥8. The local
extension is unramified since the radicand is a unit and the
power is prime to three. The first inverse here can have
smaller local than global degree. This causes no further loss.

In both cases the current residue has order 2^s≥8 and the
residue field is exactly that generated by it over 𝔽₃.
Indeed the order of three modulo 2^s is 2^(s−2) for s≥3,
by repeated squaring. Simple lifting in the unramified
extension of that residue degree suffices for all inversions
so far, since the current residue recovers all previous ones.
At each earlier T, P(Z)=J U gives (Z+1)²=U in the residue
field and doubles the order. At each earlier L, Z+1=M U
preserves the order. The preceding Q then gives Y^h=−(Z+1)
in the residue field and multiplies the order by h. Each
increase multiplies the residue degree by the same factor.
Thus every earlier inversion is full. The seed discriminant
12J₀ U−3 has order exactly one in the unramified field
because U does not reduce to one.

When A is square in ℚ(i), write A=(u+iv)² with integral u,v.
Since D≡1 modulo four and M has order one at two, u is odd
and ord₂ v=1 by u²−v²=−2D−1 and uv=DM. Neither sign of
u+iv is a Gaussian square, since a Gaussian square with odd
real part has imaginary part divisible by four. Thus both
inverse factors Y^(h/2)=±(u+iv) have full degree h/2. The
same unramified residue argument gives all earlier degrees
for both. There are exactly two equal-degree rational factors
since each root recovers i. We select one below.

For the peeling case the shorter endpoint is a square test
directly after a Q. Indeed P(Z)²+1 is divisible by Z²+1.
The latter test persists by the closing power-run argument of
[Paths29](Paths29.md), since no internal T₋ is used. Peeling
changes the pattern of blocks and is outside the indefinite
alternation assertion.

## Dyadic tracking relative to the actual inputs

Suppose the full degrees are known down to the seed input.
Compare an inverse value U with the **actual rational row**
u at that position, and write r=ord₂(U−u). Start at the
terminal target −1, a primitive sixth root or a primitive
power root as appropriate. At −1 the field is unramified
and r=1 by the actual power output. At a sixth root the
field is unramified and r=0. At a primitive 2H-th root
for H even one has r=1/H with absolute index H.

Maintain either an unramified completion and integral r≥0,
or a ramified completion with r>0 of reduced denominator
equal to its full ramification index, a power of two. In the
latter case r can exceed one. An affine inverse adds ord₂ M.
For a T inverse at r>0 use the root reducing to one.
Factoring P(V)−P(v) and using the simple reductions zero
and one shows this preserves r, since the actual input v is
odd. At r=0 in an unramified field the inverse has simple
reduction in an unramified extension and cannot reduce to
one, so r stays zero.

For Q, compare V^h with v^h, starting with distance order
1+r. Take successive square roots, comparing to the matching
actual powers of v. At each square root let t be the current
order before extraction. If 0<t<2 the new order is t/2
by the two factors at opposite signs. With a fractional t
having full denominator, or with t=1 in an unramified field,
this forces full local quadratic ramification. If t>2 choose
the root of distance order t−1 with no field extension,
by simple lifting after writing the ratio of the root to
the actual comparison value as 1+2W. Indeed W²+W equals the
old relative difference divided by four and the branch at
zero has order t−2. At t=2 the same equation is unramified
and gives distance order one. This can happen only in the
unramified state. Full global degrees permit the indicated
local choices, proving the invariant.

At the seed inversion, if unramified, a unit root is available
by simple reduction. If ramified, the zero branch has order
exactly r. Indeed the actual seed p differs from 1/(3J₀)
by order m, whereas r<m at every fixed stage since all
increases are bounded by a fixed constant plus the sum of
the negligible cofactor bit lengths. The zero branch thus
has odd integral order in the local normalisation, unchanged
in parity on division by 2^b. The unit branch is available
separately. In the unramified case use the unit branch and
b odd for even subdivision indices. These exclude squares
and negative four times fourth powers whenever necessary.

For the split Gaussian case use the absolute norm instead for
the even subdivision test. Write the row before the square
as F(X)/C with F monic integral by clearing without cancellation.
The constant F(0) has the same 2-order as C by the actual odd
value. Hence F(0)²+C² has odd 2-order. One of the two monic
integral factors has constant of odd order, and its degree
is even. Its root norm still has odd order after division
by 2^b. For the unit branch needed below, both signs of u+iv
reduce to one at two, so all roots in the first split inversion
reduce to one. Earlier power inversions and L also give residue
one. At every earlier T choose the unit branch, available by
the full degrees.

Finally the unit branch has dyadic index a power of two since
all inverse fields are built by quadratic extensions. An odd
prime dividing a subdivision index and giving a power must
divide b, leaving only three in the allowed subdivisions of
Runs27. At three all inverse values are integral and the seed
roots are conjugate over the seed output field. The trace
argument of Runs27 excludes cubes. The trace s and norm v
of a cube root would reduce to one and satisfy s³−1=3sv,
forcing ord₃(s−1)=1/3 in a quadratic tower. The binomial
criterion finishes the proof.

## Exact polynomial checks

For a formal test take J₀=1, h=2 and D=25 throughout, and use
T with J=7, L with M=2 and S denoting L with M=26. Here
2D+1=51 satisfies (2) and −51+1300i=(25+26i)². For every
word of length at most two on these three letters, the final
polynomial F²+51 was irreducible. The polynomial F²+1 split
exactly when the last letter was S, then into two factors of
equal degree. In particular ST and SL recovered full degree.
These are formal controls over the rationals. They do not
test prime specialisations, subdivision or the height inputs.

```python
from itertools import product
from sympy import Poly, QQ, symbols
x = symbols('x')
p = Poly(x*x-x+1, x, domain=QQ).mul_ground(QQ(1,3))
for length in range(3):
    for word in product('TLS', repeat=length):
        f = p
        for c in word:
            z = (f*f+1).mul_ground(QQ(1,50))
            if c == 'T':
                f = (z*z-z+1).mul_ground(QQ(1,7))
            else:
                f = (z+1).mul_ground(QQ(1,26 if c == 'S' else 2))
        d = f.degree()
        for k in (1,51):
            split = k == 1 and word[-1:] == ('S',)
            factors = (f*f+k).factor_list()[1]
            assert [(g.degree(),e) for g,e in factors] == (
                [(d,1)]*2 if split else [(2*d,1)])
```
