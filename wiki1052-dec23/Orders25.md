# Two consecutive pure squares give only finitely many exceptions

Under the conditional hypotheses of [Orders20](Orders20.md),
**only finitely many reduced critical values t obstruct the
quadratic test when the last two pure steps are squares**.
Both cofactors may vary freely. This removes the residual
two-pole case of [Orders24](Orders24.md) for a pure preceding
step. The linear term in the mixed preceding step requires
separate treatment.

## A Laurent normalisation

Assume a remaining curve exists. Use Orders24 with s=2,
g=0. Take the two poles to zero and infinity, and pull
back by z↦z² so that all half-orders below are integers.
Write δ=z d/dz. In the new coordinate let the pole orders
of u,L,D at each end be k,m,2r respectively. These are
positive and m≠r by Orders24. Put f=1+u².

Rescale the four independent coordinates of Orders24
by the same factor to get Laurent polynomials x,y,h,j
with

    xh=f+iLu²,      yj=f−iLu²,      xy=fv,      hj=fw.
    h δx+j δy=δf.                                                  (1)

Indeed before the rescaling the right sides of the four
product identities have a common multiplier ZKA², using
the forms of Orders24 in an affine chart. This multiplier
has zeros and poles only at the two ends since u,L have
no other poles. It is a Laurent monomial and its square
root exists after the pullback. The last identity follows
from the invariant contact relation and xh+yj=2f.

At each end x and y have identical signed pole order

    a=k+(m−r)/2.

This follows from xy=fv and the fact that x/y=C/I is
a unit there. In fact x/y agrees with its value there to
**exactly** order m. Its logarithmic differential is
i dv/(tv), and v has nonzero signed pole order m−r.
Since x,y are independent Laurent polynomials, a>0.

## Differentiation lowers the degree too far

At each zero of u the four projective ratios are stationary
by Orders24. In our normalisation all four entries are
units there and xh=f+iLu² is also stationary. Thus each
entry has vanishing derivative there. As the zeros of u
are simple, the four functions

    G=δx/u,      T=δy/u,      H=δh/u,      J=δj/u

are Laurent polynomials. Both G and T have exact signed
pole order b=a−k=(m−r)/2 at both ends since a>0. Hence
b≥0 and in fact b>0 by m≠r.

At either end write c for the limiting value of x/y.
The difference x−cy has signed pole order a−m, so
δx−cδy has signed pole order at most a−m. It follows
that G/T−c vanishes to order at least m. Yet G/T has
degree at most 2b=m−r<m. Consequently G=cT identically.

Now (1) gives

    T (ch+j) = 2δu.

The Laurent polynomial ch+j therefore has signed pole
order k−b at both ends. Its derivative divided by u is
cH+J, a Laurent polynomial of signed pole order at most
−b at both ends. Thus cH+J vanishes identically. This
makes ch+j constant, while x−cy is already constant.
The four coordinates are then linearly dependent, contrary
to Orders24. This proves finiteness.
