# Exact carry constraints on nested large Fermat shifts

Let \(E=2^t\) with \(t\ge3\), and take the ordinary forest
with seed \(2^E+1\) in a pure binary Fermat witness. Suppose
a vertex with shift valuation \(a\ge4\) lies strictly below
one with shift valuation \(b\ge2\). Then
\[
  4a+3b\le2E+8 .
  \tag{1}
\]
In particular two nested shifts of the same size have
valuation at most \((2E+8)/7\). The bound is independent
of both arities and the number of intervening vertices.
A second comparison below proves \(a+b\le7E/12+3\).

There is also a complementary-product restriction near
\(a=b=2E/7\). If both \(a-2E/7\) and \(b-2E/7\) stay
bounded as \(E\to\infty\), their component must eventually
be the sole root component. The mark at the bottom and
the side product at the top mark each have bounded
odd multiplier.

## Transport and two carries

Write the lower marked vertex as \(v=2^aK-1\).
Let \(Cv-D\), with \(0\le D<C\), be the label of the
child of the upper marked vertex on this path. Let
\(U\) be the odd product of all other children and the
core-prime contribution at the upper marked vertex.
Transport its label to the root by \(x\mapsto Rx-S\)
with \(0\le S<R\). Let \(P\) be the product of all
other Fermat roots. Set
\[
 G=PRU,\quad A=GCK,\quad B=G(C+D),\quad T=P(R+S).
\]
Here \(C+D\) is odd: it is 1 on an empty intervening
path, and otherwise \(C\) is even and \(D\) odd.
The exact identity is
\[
 2^E+1=A2^{a+b}-B2^b-T .
\]
The [single-shift bound](fermat-half-span-transport.md)
gives \(a+b<E\). Put \(\beta=E-a-b\). The carries
\(m,n\) are positive integers determined by
\[
 T+1=2^b m,\qquad B+m=2^a n,\qquad A=2^\beta+n .
 \tag{2}
\]
Since \(T+1\le 2PR\le2G\le2B\) and \(b\ge2\),
\(m\le B/2\). Also \(B<2A/K\).
Consequently \(n<3A/(K2^a)\), so \(A<2^{\beta+1}\)
and \(n<6\cdot2^{\beta-a}/K\).
In particular \(n<2^\beta\), \(a\le\beta+2\),
and \(b\le\beta+1\).

Write \(c_0=v_2(C)\) and \(g_0=v_2(G)\). From (2),
\[
 v_2(n)=c_0+g_0,\qquad v_2(m)=g_0 .
\]
The transport coefficients satisfy \((C+D)A=CK B\).
Hence
\[
 Z=(C+D)n+CKm=CKn2^a-(C+D)2^\beta>0,
\]
and its 2-valuation is at least
\(\min(\beta,a+2c_0+g_0)\).

The inequality \(m2^b\le2PR\) gives
\(CKm\le2 A/(U2^b)\). Therefore
\[
 0<Z<\frac{4}{U}\,2^{\beta-b}
       \left(1+\frac{12\cdot2^{\beta-a}}{mK^2}\right).
 \tag{3}
\]
Since \(n\ge2^{c_0+g_0}\) and \(n<6\cdot2^{\beta-a}\),
we have \(2^{\beta-a-g_0}>1/6\).
Dropping \(U,K\) and using \(m\ge2^{g_0}\) in (3)
gives \(Z<72\cdot2^{2\beta-a-b-g_0}\).
Combining the lower and upper bounds yields
\[
 \min(\beta,a+2c_0+g_0)+g_0
        \le2\beta-a-b+6 .
 \tag{4}
\]
Using \(a\le\beta+2\) gives (1).
If \(\beta<a\), (4) gives \(b+g_0\le5\).
Hence \(\beta\ge a\) whenever \(b\ge6\), in which
case (1) improves to \(4a+3b\le2E+6\).
The stronger shape-dependent bound (4) includes the
dyadic cost between the marked vertices and above
the upper one.

## The quadratic carry and the complementary product

When \(\beta\ge a\), put \(l=\beta-a\) and
\(z=Z/2^a\). This is a positive integer. Multiplying
\(Z=(C+D)n+CKm\) by \(2^l\) and substituting
\((C+D)2^l=CKn-z\) gives the exact identity
\[
           n^2+m2^l=zG. \tag{5}
\]
In particular \(P\) divides its left side. For the
complementary bound below one can use (2) directly.
Since \(P\mid T\) and \(P\mid 2^E+1\), we have
\(m2^b\equiv1\pmod P\) and \(2^{2E}\equiv1\pmod P\).
Thus
\[
           m^7 2^{7b}\equiv 2^{2E}\pmod P .
\]
Equivalently, if \(\nu=2E-7b\ge0\), then
\(P\mid m^7-2^\nu\); if \(\nu<0\), then
\(P\mid 2^{-\nu}m^7-1\).
These integers are nonzero: an exact equality
would force \(\nu\) divisible by 7,
whereas \(E\) is a power of two.

If \(a,b=2E/7+O(1)\), then \(\beta=3E/7+O(1)\),
\(2(\beta-a)-b=O(1)\), and \(\nu=O(1)\).
Use \(Z\ge2^a\) in (3). Since
\(4\cdot2^{\beta-b-a}\) tends to zero and \(U\ge1\),
this yields \(U mK^2=O(1)\).
Thus \(m,U,K\) are all bounded. The nonzero seventh-power
difference bounding \(P\) is now bounded. Every prime
factor of the Fermat seed tends to infinity, so \(P=1\)
eventually, as claimed.

## A second comparison bounds the sum by \(7E/12+3\)

In fact, for any two nested shift valuations,
\[
                         a+b\le 7E/12+3 . \tag{6}
\]
To see this in the nontrivial range \(\beta\ge a\),
write \(F=CK,\ H=C+D,\ l=\beta-a\).
The same equations \(H2^l=Fn-z\) and
\(Hn+Fm=z2^a\) yield a second comparison:
\[
      Fz2^a-H^2 2^l=Hz+F^2m>0 .
\]
Thus \(2^{\min(a,l)}\) divides the positive right
side. We have \(F<4\cdot2^{\beta-b}/m\),
\(H\le2F\), and \(z<72\cdot2^{2\beta-2a-b-g_0}\).
Consequently
\[
  Hz+F^2m<592\cdot2^{2\beta-2b+\max(0,\beta-2a)} .
\]
Since \(592<2^{10}\), this implies
\[
 \min(a,\beta-a)\le
    2\beta-2b+\max(0,\beta-2a)+9 .
\]
If \(\beta\ge2a\), this is \(6a+5b\le3E+9\).
Adding \(a+2b\le E+1\) gives
\(a+b\le(4E+10)/7\).
If \(a\le\beta\le2a\), the second comparison instead
gives \(3b\le E+9\). With (1) this gives
\(a+b\le7E/12+11/4\).
The omitted small valuations \(a<4\) or \(b<2\)
follow from the single-shift bound. When \(\beta<a\),
(4) gives \(b\le5\) and the same single-shift bound
suffices. This proves (6).

If \(a+b=7E/12+O(1)\), the preceding inequalities
force \(a=E/4+O(1)\), \(b=E/3+O(1)\). Equation (3)
again gives \(U mK^2=O(1)\). This time \(P\) divides
the positive integer \(m^3+2^{E-3b}\) after clearing
a possible dyadic denominator. It is bounded, so
the seed is eventually prime and each marked odd
multiplier is bounded in this regime too.

### A third comparison when \(\beta\ge2a\)

In this range the sum improves to \(17E/30+2\).
Set \(w=(Hz+F^2m)/2^a\), a positive integer since
\(l\ge a\). The second comparison gives
\(Fz=H^2 2^{l-a}+w\). Eliminating \(z\) gives
\[
  Fw2^a-H^3 2^{l-a}=F^3m+Hw>0 .
\]
The right side is divisible by \(2^{\min(a,\beta-2a)}\).
Using \(w<592\cdot2^{3\beta-3a-2b}\),
\(F<4\cdot2^{\beta-b}/m\), and \(H\le2F\), its
size is less than
\(4800\cdot2^{3\beta-3b+\max(0,\beta-3a)}\).
Thus if \(\beta\ge3a\), we have \(8a+7b\le4E+12\).
Together with \(a+2b\le E+1\), this gives
\(a+b\le(5E+13)/9\).
If \(2a\le\beta\le3a\), the same comparison gives
\(5b\le2E+12\); combining with \(6a+5b\le3E+9\)
gives \(a+b\le17E/30+19/10\).

## The bounded-distance case of the sum bound is empty

In fact \(7E/12-a-b\to+\infty\) along every escaping
sequence. Otherwise pass to a subsequence with
\(a+b=7E/12+O(1)\), so \(a=E/4+O(1)\),
\(b=E/3+O(1)\), and \(l=E/6+O(1)\).
The earlier bounds give \(m,z=O(1)\).
Since \(a>l\) eventually, the second comparison gives
a positive integer \(w=(Hz+F^2m)/2^l=O(1)\).
Fix \(m,z,w\) and the bounded power of two
\(\lambda=2^{3l-2a}\) on a subsequence.

Put \(N=2^{a-l}\), which tends to infinity.
The two comparing equations are now
\[
           H^2=FzN-w,\qquad
           mF^2+zH=w\lambda N^2. \tag{7}
\]
They imply \(F/N\to f_0=\sqrt{w\lambda/m}>0\) and
\(H/N\to h_0=\sqrt{zf_0}>0\).
The second equation first gives
\(F-f_0N=O(1)\); the first then gives \(H-h_0N=O(1)\).
Using the second equation again,
\[
  F-f_0N=-\frac{zH}{m(F+f_0N)}
         = f_1+O(N^{-1}),
  \qquad f_1=-\frac{zh_0}{2mf_0}.
\]

Apply the \(2\)-adic Subspace Theorem to the primitive
integer triples \((F,N,1)\). At infinity take the forms
\(F-f_0N-f_1,\ N,\ 1\); at 2 take the coordinate forms.
The product of their absolute values is \(O(N^{-1})\),
since \(N\) is a power of 2. Thus an infinite subsequence
satisfies a fixed rational linear relation. It expresses
\(F=f_0N+f_1\) exactly on that subsequence, by the last
display and \(N\to\infty\). The second equation in (7)
then gives \(H=h_0N-mf_1^2/z\) exactly. Comparing
constant terms in the first equation of (7) would give
\((mf_1^2/z)^2=-w\), impossible.
[Schlickewei's form of the Subspace Theorem](https://matwbn.icm.edu.pl/ksiazki/aa/aa31/aa3148.pdf)

The [quadratic carry and power congruence](FermatNestedShiftCarries.lean)
are checked in Lean. The exclusion at bounded distance
from \(7E/12\) uses the classical theorem above.
