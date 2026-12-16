# The abc route for Erdős problem 938

## Conclusion

The constant form of the abc conjecture gives a uniform, essentially sharp
lower bound for the common difference of a powerful three-term arithmetic
progression.  If

\[
  x-d,\quad x,\quad x+d
\]

are positive powerful integers, then for every \(\varepsilon>0\) there is a
constant \(c_\varepsilon>0\) such that

\[
  d > c_\varepsilon x^{1/2-\varepsilon}.
\]

If the three terms are consecutive in the ordered sequence of powerful
integers, the squares give the elementary upper bound

\[
  d \leq 2\sqrt{x-d}+2.
\]

These bounds do not resolve problem 938.  Wouter van Doorn's Pell family has
common difference asymptotic to twice the square root of its middle term, so
the abc estimate reaches the correct critical exponent for unrestricted
powerful progressions.  [Van Doorn's forum update of 23 November
2026](https://www.erdosproblems.com/forum/thread/938) excludes
every member of this particular 7-family from problem 938 by exhibiting an
intervening powerful integer.

## Normalisation and the gcd

Put

\[
  q=\gcd(x,d),\qquad x=qX,\qquad d=qD.
\]

Then \(\gcd(X,D)=1\).  An important point is that \(q\) is itself powerful.
Indeed, suppose that a prime \(p\mid q\) occurred to exponent one in \(q\).
Since \(qX=x\) is powerful, \(p\mid X\).  Hence \(p\nmid D\), and therefore
\(p\nmid X-D\).  The exponent of \(p\) in
\(q(X-D)=x-d\) would then be exactly one, contradicting powerfulness.

Let

\[
  P=(X-D)X(X+D).
\]

Every prime occurring to exponent one in \(P\) must divide \(q\).  Otherwise
one of \(q(X-D),qX,q(X+D)\) would contain that prime to exponent one.  Splitting
the primes of \(P\) according as their exponent is one or at least two gives

\[
  \operatorname{rad}(P)
  \leq \operatorname{rad}(q)\sqrt P
  \leq \sqrt q\,\sqrt P.
\]

The last inequality uses the powerfulness of \(q\).  This is the step that
prevents the common gcd from destroying the uniform estimate.

## Applying abc

Use the coprime sum

\[
  (X^2-D^2)+D^2=X^2.
\]

The first two summands are coprime because \(\gcd(X,D)=1\).  Moreover

\[
\begin{aligned}
  \operatorname{rad}((X^2-D^2)D^2X^2)
   &=\operatorname{rad}(PD)\\
   &\leq \operatorname{rad}(P)D\\
   &< \sqrt q\,X^{3/2}D,
\end{aligned}
\]

since \(P=X(X^2-D^2)<X^3\).

For \(0<\eta<1/3\), abc therefore supplies a constant \(K_\eta\) with

\[
  X^2
  <K_\eta(\sqrt q\,X^{3/2}D)^{1+\eta}.
\]

Rearranging gives

\[
  D>K_\eta^{-1/(1+\eta)}q^{-1/2}
       X^{(1-3\eta)/(2(1+\eta))}.
\]

Set

\[
  \alpha=\frac{1-3\eta}{2(1+\eta)}.
\]

As \(0<\alpha<1/2\), multiplication by \(q\) yields

\[
\begin{aligned}
  d=qD
  &>K_\eta^{-1/(1+\eta)}\sqrt q\,X^\alpha\\
  &=K_\eta^{-1/(1+\eta)}x^\alpha q^{1/2-\alpha}\\
  &\geq K_\eta^{-1/(1+\eta)}x^\alpha.
\end{aligned}
\]

For any \(0<\varepsilon<1/2\), choosing
\(\eta=\varepsilon/(2-\varepsilon)\) makes
\(\alpha=1/2-\varepsilon\).  For \(\varepsilon\geq1/2\), the assertion follows
from \(d\geq1\).

In particular, for every fixed \(\delta>0\), only finitely many powerful
three-term progressions can satisfy \(d\leq x^{1/2-\delta}\).  Apply the bound
with any \(0<\varepsilon<\delta\); the ratio of its lower bound to the proposed
upper bound tends to infinity.

## What consecutiveness adds

If these are consecutive terms of the powerful-number sequence, the only
powerful integer strictly between the endpoints is the middle term.  With
\(m=\lfloor\sqrt{x-d}\rfloor\), there cannot be two squares strictly between
the endpoints.  This implies

\[
  x+d\leq(m+2)^2.
\]

Consequently

\[
  2d\leq (m+2)^2-m^2=4m+4,
\]

and hence \(d\leq2\sqrt{x-d}+2\leq2\sqrt{x}+2\).

This leaves an exponent-level window rather than a contradiction.

## Sharpness from an unrestricted Pell construction

The known family is

\[
  (t-2)^2,\qquad (t-1)^2,\qquad t^2-2=7^3y^2,
\]

where \(t^2-7^3y^2=2\).  Its common difference is \(2t-3\).  Relative to the
middle term \(x=(t-1)^2\),

\[
  d=2\sqrt{x}-1.
\]

It also has \(\gcd(x,d)=1\), because
\(\gcd((t-1)^2,2(t-1)-1)=1\).  Thus even the primitive case reaches the
square-root scale for progressions of powerful integers.

This family does not give consecutive terms of the powerful-number sequence.
According to [van Doorn's 23 November 2026 update to the problem's forum
thread](https://www.erdosproblems.com/forum/thread/938),
every solution in this 7-family has an intervening powerful integer.  Its role
here is solely to show that no general lower bound can have exponent greater
than the critical square-root exponent for unrestricted powerful
progressions.  It is not an open
construction route for resolving problem 938.

## Status

This is a conditional partial theorem and an obstruction analysis.  It is not
a solution of Erdős problem 938 and should not be published or submitted as
one.
