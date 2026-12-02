# Shared factors in two transfers from a square source

Consider a square physical row \(X^2\) followed by a path to a fork,
then exactly two unbranched arms. Let \(C_0\) be the dyadic cost
through the fork, and \(C_i\) the cost along arm \(i=1,2\). The exact
[path identities](erdos1052-square-source-path-cost.md#the-exact-path-equation)
give
\[
 X^2=2^{C_0}(2^{C_1}D_1-K_1)(2^{C_2}D_2-K_2)-K_0,
 \qquad 0<K_i<2^{C_i}\quad(i=0,1,2),
\]
where \(D_i>1\) is the odd terminal transfer of arm \(i\). Each arm
contains at least one physical row. The same equations apply if the
fork is at the source, with \(K_0=1\). Let
\[
 C=C_0+C_1+C_2,\qquad M=\gcd(D_1,D_2),\qquad d_i=D_i/M,
 \qquad R=\max(d_1/d_2,d_2/d_1).
\]

- If \(2^C D_1D_2\) is a square, then \(M\le5\cdot2^C R\), with
  arbitrary terminal prime support.
- If the transfers are supported on a fixed finite set \(S\), then
  for every \(\epsilon>0\)
  \[
  M\ll_{S,\epsilon}2^{(2+\epsilon)C}
                R^{1+\epsilon}(d_1d_2)^\epsilon.
  \tag{1}
  \]
  The implied constant may be ineffective.

In particular, for two powers of the same receiving prime with
\(D_1\le D_2\), the elementary square case requires
\(D_1^2\le5\cdot2^C D_2\). This restriction also holds if the prime
varies. For fixed receiving prime and unrestricted squareclass, (1)
gives \(D_1\ll 2^{(2+\epsilon)C}(D_2/D_1)^{1+2\epsilon}\).

## The discriminant of the two arms

Put \(L=2^C d_1d_2\), \(N_1=2^{C_0+C_1}d_1K_2\), and
\(N_2=2^{C_0+C_2}d_2K_1\). Expanding the fork equation gives a
quadratic in \(M\) of leading coefficient \(L\), linear coefficient
\(-N_1-N_2\), and constant coefficient \(2^{C_0}K_1K_2-K_0\).
Write \(L=d l^2\) with \(d\) squarefree and set
\(U=2LM\), \(W=2lX\). Completing the square gives
\[
 (U-N_1-N_2)^2-dW^2=\Delta=(N_1-N_2)^2+4L K_0>0.
\]
We have \(N_i<2^C d_i\), so \(N_1+N_2\le U/M\). Thus for \(M\ge2\)
the positive gap \(U-N_1-N_2-\sqrt d W\) is at most \(2\Delta/U\).
Also \(\Delta\le5\cdot2^{2C}\max(d_1,d_2)^2\). If \(d=1\) the
positive gap is an integer and is at least one, proving the first
bound. The case \(M=1\) already satisfies that bound.

## Applying the Subspace Theorem twice

For fixed \(S\), include 2 in the finite places and fix a nonsquare
\(d\) by passage to a subsequence. Use the integral four-vector
\((U,N_1,N_2,W)\) and the unnormalised product of local absolute
values. At infinity take the gap as a linear form along
with the coordinates \(U,N_1,N_2\), and at the finite places use all
coordinate forms. The real product is at most \(2\Delta N_1N_2\).
The finite absolute values of \(U\) multiply to \(1/U\), and each
\(N_i\) is an \(S\cup\{2\}\)-smooth integer times \(K_{3-i}\).
Cancelling those smooth factors bounds the full product by
\[
 O(\Delta K_1K_2/U)=O(2^{2C}R/M).
 \tag{2}
\]

If the ratio of \(M\) to the bound in (1) is unbounded, pass to a
sequence where it tends to infinity. Put \(B=2^C d_1d_2=L\) and
\(A=2^{2C}R\le B^2\). Eventually \(M/A\ge B^\epsilon\).
The maximum coordinate is comparable to \(U\) along the sequence.
Its log size is at most
\(\log(M/A)+3\log B+O(1)\), so (2) is bounded by a negative fixed
power of that maximum coordinate. The
[p-adic Subspace Theorem](https://www.numdam.org/item/CM_1992__82_3_245_0.pdf)
places these integer vectors in finitely many proper rational
subspaces. Equivalently, if stated over a number field, intersect the
exceptional subspaces with the rational space.

Along an unbounded subsequence in one such subspace, dividing its
equation by \(U\) and using \(W/U\to1/\sqrt d\) shows that the
coefficients of \(U,W\) vanish. The remaining equation fixes the
positive ratio \(N_1/N_2\). Now use the triple \((U,N_1+N_2,W)\)
with gap, \(U\), and \(N_1+N_2\) at infinity, and the coordinate
forms at the finite places. The sum \(N_1+N_2\) is a fixed rational
multiple of \(N_1\), so its real absolute value times its finite
absolute values is \(O(K_2)\) with constant allowed to depend on that
fixed ratio. The full product still satisfies (2) up to a constant.
The Subspace Theorem now gives a rational equation on these triples.
The same irrational limit makes the coefficients of \(U,W\) vanish,
and the positive sum \(N_1+N_2\) makes its coefficient vanish as well.
This contradicts a proper exceptional subspace and proves (1).

## Comparable terminal sizes with no common factor assumption

If the terminal support \(S\) is fixed, there is also a bound on the
smaller transfer itself, with either squareclass,
\[
 \log \min(D_1,D_2)\ll_S C+\log R+1.
 \tag{3}
\]
To prove it, put \(b_1=2^{C_0+C_1}K_2\),
\(b_2=2^{C_0+C_2}K_1\), and \(P=2^{C_0}K_1K_2-K_0\). The equation
is \(X^2=Y^2-b_1D_1-b_2D_2+P\), where
\(Y=\sqrt{2^C D_1D_2}\). Here \(Y>X\) since both arm roots are
positive and less than their leading terms. Put \(t=Y-X\).
Division by \(Y+X\) gives \(t\le3\cdot2^{C/2}\sqrt R\). Thus
\(u=P-t^2\) satisfies \(|u|\le10\cdot2^C R\). It is nonzero. Otherwise
\(t^2=P\), whereas \(b_1D_1+b_2D_2\ge2Y\sqrt{2^{C_0}K_1K_2}>2tY\)
by the arithmetic-geometric mean inequality and \(K_0>0\).

Suppose (3) fails and pass to a sequence with
\(C+\log R+1=o(\log\min(D_1,D_2))\). First consider integral \(Y\).
The three positive integers \(z_1=b_1D_1,z_2=b_2D_2,z_3=2tY\)
satisfy \(z_1+z_2-z_3=u\). All three coordinates have log
size asymptotic to \(\log\min(D_1,D_2)\). At infinity take the forms
\(z_1+z_2-z_3,z_1,z_2\). The finite coordinate forms remove the
smooth factors \(D_1,D_2,Y\), giving total product at most
\(|u|b_1b_2/Y\). This is a fixed negative power of the maximum
coordinate for sufficiently large members of the sequence. A rational
exceptional subspace therefore gives a fixed relation on the three
coordinates along a subsequence. It cannot be proportional to
\(z_1+z_2-z_3\) because \(u\ne0\).

Eliminate a coordinate with nonzero coefficient in that relation
using \(z_1+z_2-z_3=u\). The resulting relation is a fixed linear
combination of two coordinates equal to a fixed nonzero multiple of
\(u\). Both coefficients must be nonzero since each coordinate grows
faster than \(|u|\). Apply the Subspace Theorem in dimension two,
with that linear combination and one coordinate at infinity and
coordinate forms at the finite places. After the same smooth-factor
cancellation the product is at most a constant times \(|u|\) times
the small multiplier of the chosen coordinate, divided by the smooth
factor of the other coordinate. This again tends to zero as a fixed
negative power of the maximum coordinate. Thus the ratio of these
two coordinates is fixed along a further subsequence. Their fixed
linear combination is then zero or grows at their scale, contradicting
the nonzero remainder of smaller size.

For nonintegral \(Y\), write \(Y=\sqrt d\,Q\) and fix a nonsquare \(d\)
by passage to a subsequence. Use the integral coordinates
\[
 z_0=2Y^2,\qquad z_1=b_1D_1,\qquad z_2=b_2D_2,\qquad z_3=2QX.
\]
The nonzero algebraic gap is \(z_0-z_1-z_2-\sqrt d\,z_3=-u\). Use it and
\(z_0,z_1,z_2\) at infinity, and the coordinate forms at the finite
places. The finite absolute values remove the smooth factors
\(z_0,D_1,D_2,2Q\), so the total product is at most
\(|u|b_1b_2/(2Q)\). This again decays as a fixed negative power of
the maximum coordinate. A rational exceptional equation loses its
coefficients of \(z_0,z_3\) since \(z_3/z_0\to1/\sqrt d\) while
\(z_i/z_0\to0\) for \(i=1,2\). It therefore fixes the positive ratio
\(z_1/z_2\). Repeat on \((z_0,z_1+z_2,z_3)\) with the gap and the first
two coordinates at infinity. The sum is a fixed rational multiple of
\(z_1\), so the product is \(O(|u|b_1/Q)\) and again decays as a fixed
negative power. But a rational equation on the triple is impossible
by the same irrational limit and the nonzero sum. This proves (3).

The fixed-support hypothesis matters in the nonsquare case. For
example, \(C_0=C_1=C_2=1\), \(K_0=K_1=K_2=1\), \(d_1=1\),
\(d_2=3\) gives \(X^2=24M^2-16M+1\). Setting \(Y=4(3M-1)\)
changes this to \(Y^2-6X^2=10\). Starting at \((Y,X)=(8,3)\) and
multiplying \(Y+X\sqrt6\) by \(49+20\sqrt6\) repeatedly preserves
\(Y\equiv8\bmod12\) and gives unbounded integral \(M\) at fixed cost.
These are solutions to the quadratic relation. A unitary perfect
number would additionally have to satisfy primality at the simple
rows and the global valuation balance.
