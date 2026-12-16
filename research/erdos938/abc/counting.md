# A subpolynomial counting consequence of abc

This note checks a stronger consequence for powerful three-term arithmetic
progressions at the square-root scale.  It still does not settle Erdős 938.

Let

\[
 A=x-d,\qquad B=x,\qquad C=x+d
\]

be powerful, with \(0<d<x\), and suppose \(d\leq3\sqrt{x}\).  Put
\(g=\gcd(x,d)\), \(x=gX\), \(d=gD\), and

\[
 P=(X-D)X(X+D),\quad S=ABC=g^3P,\quad R=\operatorname{rad}(P).
\]

Write each original term uniquely as

\[
 A=a_-^2k_-^3,\quad B=a_0^2k_0^3,\quad C=a_+^2k_+^3
\]

with the \(k_i\) squarefree, and set \(K=k_-k_0k_+\).

## The valuation divisibilities

Prime by prime,

\[
 g^2R^2K\mid S,
 \qquad
 g^5R^4\mid S^2.
\]

Here is a complete valuation check.  Fix a prime and write

\[
 r=v_p(g),\qquad t_i=v_p(X+iD)\quad(i=-1,0,1),qquad
 s=t_-+t_0+t_+.
\]

Every \(r+t_i\) is either zero or at least two.  Also, as shown in the main
note, \(r\) is either zero or at least two.  The exponent of \(p\) in \(K\)
is the number \(h\) of odd integers among the three \(r+t_i\).

The first divisibility is the inequality

\[
 2r+2\mathbf 1_{s>0}+h\leq3r+s.
\]

If \(r=0\), every nonzero \(t_i\) is at least two, with one further unit when
it is odd, so \(s\geq2+h\).  If \(r\geq2\), the inequality follows directly
by separating \(s=0\), \(r=2\), \(r=3\), and \(r\geq4\).  In the only tight
small cases, parity gives \(h\leq s\) for \(r=2\), and \(h\leq2\) when
\(r=3,s=1\).

The second divisibility is

\[
 5r+4\mathbf 1_{s>0}\leq6r+2s.
\]

For \(r=0,s>0\), powerfulness gives \(s\geq2\).  For \(r\geq2,s>0\), one has
\(r+2s\geq4\).  The case \(s=0\) is immediate.

## The excess is subpolynomial

Apply abc to the primitive sum

\[
 (X^2-D^2)+D^2=X^2.
\]

Its radical is at most \(RD\).  For every \(\eta>0\),

\[
 X^2\ll_\eta(RD)^{1+\eta}.
\]

The short-difference assumption gives

\[
 D^2\leq 9X/g.
\]

It follows that

\[
 R^2\gg_\eta gX^{(3-\eta)/(1+\eta)}
              =gX^{3-4\eta/(1+\eta)}.
\]

Define the integer

\[
 E=\frac{S}{g^2R^2}=\frac{gP}{R^2}.
\]

Since \(P<X^3\),

\[
 E\ll_\eta X^{4\eta/(1+\eta)}.
\]

The valuation divisibilities imply

\[
 K\mid E,\qquad g\mid E^2.
\]

Thus, for every \(\varepsilon>0\), after choosing \(\eta\) sufficiently small,

\[
 g,K\ll_\varepsilon x^\varepsilon.
\]

## Separation after fixing the discrete data

Fix \(g\) and the ordered kernel triple \((k_-,k_0,k_+)\).  Take two distinct
progressions with centres \(x,y\in[Y,2Y]\), and differences \(d,e\).  The
number

\[
 F=2\sqrt{xy}
  -\sqrt{(x-d)(y-e)}
  -\sqrt{(x+d)(y+e)}
\]

is an integer.  For example,

\[
 \sqrt{(x-d)(y-e)}=a_-b_-k_-^3
\]

when the two first terms are \(a_-^2k_-^3\) and \(b_-^2k_-^3\), and similarly
for the other two square roots.

Put \(u=d/x\), \(v=e/y\), and

\[
 \phi(t)=(\sqrt{1-t},\sqrt{1+t}).
\]

Then

\[
 \frac{F}{\sqrt{xy}}
 =2-\phi(u)\mathbin{\cdot}\phi(v)
 =\frac12\lVert\phi(u)-\phi(v)\rVert^2.
\]

It is nonnegative, and it vanishes precisely when \(u=v\).  Equality of the
ratios, together with the common value of \(g\) and
\(\gcd(X,D)=1\), would make the two progressions identical.  Hence \(F\) is a
positive integer.

For large \(Y\), \(u,v\leq3/\sqrt Y<1/2\), and \(\phi\) is uniformly
Lipschitz.  Therefore

\[
 1\leq F\ll Y(u-v)^2,
\]

so

\[
 |u-v|\gg Y^{-1/2}.
\]

All the ratios lie in an interval of length at most \(3Y^{-1/2}\).  There are
therefore only \(O(1)\) progressions in \([Y,2Y]\) for fixed \(g\) and fixed
ordered kernel triple.

Finally, the number of possibilities for \(g\) and for ordered triples with
product \(K\ll x^\delta\) is \(x^{O(\delta)}\), up to divisor-function factors.
Taking the abc exponent \(\eta\), and hence \(\delta\), arbitrarily small proves
the conditional bound

\[
 \#\{\text{powerful three-term APs with }x\in[Y,2Y],\ d\leq3\sqrt x\}
 \ll_\varepsilon Y^\varepsilon
\]

for every \(\varepsilon>0\).

This estimate is compatible with an infinite family having logarithmic growth.
The particular 7-family discussed in the main note is now known to contain an
intervening powerful integer in every case, but the counting estimate itself
does not prove the finiteness requested by Erdős 938.
