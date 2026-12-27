# The three half-mass faces of the four-row cycle

Use the four-row notation of [Four62](Four62.md).  Thus

    u_2+u_3+u_4=1,       0<u_j<=1/2,

and the limiting heights are

    x_1=1,
    x_2=1+u_2,
    x_3=1+u_2+u_3,
    x_4=2.

[Pair62](Pair62.md) shows that in the physical equality regime one extra
payment has mass one half and that a second one cannot.  This note applies
the weighted certificate exactly on each of the resulting three faces.
It narrows all three intervals and gives a one-sided bad-approximation
condition on the two faces with a rational incoming share.  It does not
exclude the faces completely.

## A product reduction for every degree choice

For positive degree pairs `(a_j,b_j)`, let `w_j` be the weights in
[Weighted62](Weighted62.md).  Their sum telescopes to

    w_2+w_3+w_4
      = 2 b_2 b_3 b_4-a_2 a_3 a_4.                             (1)

This is an integer.  If it is positive, the maximum suffix term in the
weighted certificate is at least one.  If it is negative, the sum of the
negative parts is at least one.  Therefore a degree choice can give a new
exclusion only when

    a_2 a_3 a_4=2 b_2 b_3 b_4.                                 (2)

This reduces the search from six independent degrees to rational
factorisations of two.

## Exact intervals on the three faces

First take `u_2=1/2` and put `t=u_3`, so `u_4=1/2-t`.
The degree triples

    (3,2), (1,1), (4,3)

give weights `(0,8t,-8t)`.  The right side of the weighted certificate
is `8t`, so `t>=1/8`.  The triples

    (3,2), (4,3), (1,1)

give weights `(0,-6d,6d)`, where `d=1/2-t`.  Their cost is `12d`,
so `d>=1/12`.  Hence

    u_2=1/2  implies  1/8<=u_3<=5/12,
                        1/12<=u_4<=3/8.                         (3)

Next take `u_3=1/2` and put `t=u_2`.  The triples

    (1,1), (3,2), (4,3)

have cost `12t`.  The triples

    (3,2), (4,3), (1,1)

have cost `16(1/2-t)`.  Therefore

    u_3=1/2  implies  1/12<=u_2<=7/16,
                        1/16<=u_4<=5/12.                        (4)

Finally take `u_4=1/2` and put `t=u_2`.  The choices

    (1,1), (3,2), (4,3)

and

    (3,2), (1,1), (4,3)

give costs `12t` and `16(1/2-t)` respectively.  Thus

    u_4=1/2  implies  1/12<=u_2<=7/16,
                        1/16<=u_3<=5/12.                        (5)

Every endpoint displayed in (3)--(5) is rational.  In fact the free
parameter on any face must be irrational, since rational masses make all
three height ratios rational and exact degree choices make every weight
zero.  The interval endpoints are consequently not attained.

## Coupled approximation on the first face

On the face `u_2=1/2`, put

    alpha=x_3/x_2=1+2t/3.

For any coprime positive integers `a,b`, set

    g=gcd(4b,3a)

and take degree pairs

    (a_2,b_2)=(3,2),
    (a_3,b_3)=(a,b),
    (a_4,b_4)=(4b/g,3a/g).

They satisfy (2).  The first weight is zero and the other two are opposite,

    w_3 = (12b/g)(b alpha-a),       w_4=-w_3.                   (6)

The weighted certificate therefore gives the one-sided restrictions

    b(b alpha-a) >= g/12       when b alpha>a,
    b(a-b alpha) >= g/24       when b alpha<a.                  (7)

In particular `alpha` is badly approximable.  This recovers the qualitative
bad-approximation conclusion of [CycleResultant61](CycleResultant61.md),
with explicit constants and congruence-sensitive factors `g`.

## Coupled approximation on the last face

On the face `u_4=1/2`, put `alpha=x_2=1+t`.  For coprime `a,b`, set

    g=gcd(3b,2a)

and use

    (a_2,b_2)=(a,b),
    (a_3,b_3)=(3b/g,2a/g),
    (a_4,b_4)=(4,3).

Again (2) holds.  Now

    w_2 = (12b/g)(b alpha-a),       w_3=-w_2,       w_4=0,

so exactly the two inequalities in (7) hold with this new `g`.  Thus the
free parameter on the last face is also explicitly badly approximable.

On the middle face `u_3=1/2`, all three incoming shares are irrational
when the free parameter is irrational.  There is no rational share to fix
one degree pair exactly, and the same reduction does not leave a single
one-dimensional approximation error.

## Why the present certificate stops

Condition (2) shows that every potentially excluding degree choice is a
rational factorisation of the exact total growth two.  On the first and
last faces this becomes the one-dimensional approximation condition (7).
Badly approximable quadratic irrationals are compatible with inequalities
of this strength, so Dirichlet approximation alone cannot finish the
exclusion.

A numerical enumeration through degree 64 at selected quadratic irrational
test points left points on the middle and last faces.  This was only an
exploratory obstruction check, not an exhaustive or permanent certificate.

The surviving problem is therefore arithmetic rather than interval
coverage.  One needs a second modular identity incompatible with the
coupled bad approximation in (7), or a unitary-perfect restriction that
rules out the corresponding quadratic height proportions.
