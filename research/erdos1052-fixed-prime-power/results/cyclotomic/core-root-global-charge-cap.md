# A global cap on the charge of a core seed root

Let \(q\ge7\) be odd, \(e>0\), and let \(p\) be an
odd divisor of \(q^e+1\) whose shift \(p+1\) is
divisible by \(q^j\), with \(j>0\). Then
\[
 26j\le 7e+4.
\]
In a unitary perfect balance this applies to every
charged prime dividing the core seed, independently
of its ordinary children and their subtrees. The
argument uses only integer factorization and two
successive divisibility constraints.

Write \(T=q^j\) and \(p=AT-1\), where \(A\ge2\) is
even. Since \(p\le q^e+1\), one has \(e>j\).
The complementary factor is \(q^e+1\) divided by
\(p\), so it is even and is \(-1\bmod T\).
Write it as \(BT-1\) with \(B\) positive odd.
If \(B=1\), then \(q-1\mid BT-1\mid q^e+1\), which
would give \(q-1\mid2\). Thus \(B\ge3\).

Expanding the product gives \(q^{e-j}=TAB-A-B\).
Since \(A,B\ge2\), \(A+B\le AB\), so the right side
is at least \(T\). Therefore \(e\ge2j\) and there is
an integer \(K\ge1\) with
\[
 A+B=KT,\qquad AB=q^{e-2j}+K.
\]
The bound \(AB\ge2(A+B)-4\) gives
\(q^{e-2j}\ge(2T-1)K-4\ge2T-5>T\).
Hence \(e>3j\). The desired conclusion is immediate
if \(e\ge4j\), so assume \(r=e-3j\) satisfies \(0<r<j\)
and set \(X=q^r\). The same inequality now gives
\(K\le X\).

Take \(U=\min(A,B)\). The smaller factor is no larger
than twice the product divided by their sum, so
\(KU\le2X+2K/T<2X+1\), using \(X\le T/q\).
As \(KU\) is integral, \(KU\le2X\). The quadratic for
\(A,B\) gives the exact positive integer
\[
 L=KU-X,\qquad TL=U^2+K.
\]
Thus \(K^2(T-K)\le K^2U^2\le4X^2\), and
\[
 K^2 L \le \frac{4X^2+K^3}{T}
 \le \frac{(4+2/3)X^2}{T}
 < 5q^{\,2r-j}.
\]
The second inequality uses \(K/T\le1/7\) and
\(K^3\le4X^2K/(T-K)\).

Put \(a=2r-j\) and \(b=j-r\), so \(r=a+b\).
The preceding bound implies \(a\ge0\), since \(q\ge7\)
and \(K^2L\ge1\). Hence \(0<b\le r\).
Substitution of \(KU=X+L\) gives
\[
 TK^2L=(X+L)^2+K^3.
\]
Reduction modulo \(X\) gives \(L^2+K^3=XM\) with
\(M>0\) integral. Dividing the identity by \(X\)
gives \(q^b K^2L=X+2L+M\), so \(2L+M\) is divisible
by \(q^b\). Consequently
\[
 q^b\mid M^2+4K^3,
\]
because \(M\equiv-2L\bmod q^b\) and \(q^b\mid X\).

If \(K^3\ge X/2\), then \(K^2<5q^a\) gives
\(q^b<23q^{a/2}\). Since \(a\ge0\), this yields
\(q^{3b-2a}<23^3<12500\).

Otherwise \(L^2>X/2\), because \(M\ge1\). The bound on
\(K^2L\) then gives \(K^4\le50q^{a-b}\), so
\(50q^{a-b}\ge1\). Also
\[
 M=\frac{L^2+K^3}{X}
 \le 25q^{a-b}+\frac12
 \le 50q^{a-b}.
\]
Since \(K^3\le(50q^{a-b})^{3/4}\le(50q^{a-b})^2\),
the positive multiple \(M^2+4K^3\) of \(q^b\) is at
most \(12500q^{2(a-b)}\). Thus again
\(q^{3b-2a}\le12500\). Finally
\(3b-2a=26j-7e\) and \(q^5\ge7^5>12500\), giving
\(26j-7e\le4\) as claimed.

The hypothesis holds whenever the ordinary root's
shift contributes \(j\) copies of the repeated prime
to the balance. Related restrictions on the size of
its child product are in the [core seed congruence
note](core-seed-leaf-congruence.md).
