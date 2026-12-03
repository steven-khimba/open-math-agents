# A sharper cap on the charge of a core seed root

Fix an odd prime \(q\ge7\). If \(p\) is an odd
divisor of \(q^e+1\), and \(q^j\mid p+1\) for \(j>0\),
then
\[
 173j\le45e+O_q(1).
\]
In particular the bound applies when \(p\) is an
ordinary root of the repeated prime power, with any
number of ordinary children. The proof uses real
polynomial approximation and integer divisibility.

## Exact identities

Use the factorization and notation of the
[earlier cap](core-root-global-charge-cap.md). It
suffices to consider \(3j<e<4j\). Set
\[
 r=e-3j,\quad a=2r-j,\quad b=j-r,\quad
 X=q^{a+b},\quad Y=q^b,\quad T=q^{a+2b}.
\]
The two factors of \(q^e+1\) are \(AT-1\) and \(BT-1\),
with \(A,B\ge2\) and
\[
 A+B=KT,\quad AB=TX+K,\quad
 L=K\min(A,B)-X>0,\quad K^2L<5q^a.
\]
Thus \(a\ge0\), \(b>0\) and \(K^2<5q^a\). The equation
\(TK^2L=(X+L)^2+K^3\) gives positive integers \(M,N\)
with
\[
 MX=L^2+K^3,\qquad YN=2L+M,\qquad LK^2=q^a+N .
\]
Indeed the first divisibility follows modulo \(X\);
divide the main equation by \(X\) for the other two,
using \(Y\mid X\).

## When \(K^3\) is the larger summand

Suppose \(K^3\ge MX/2\). Since \(M\ge1\),
\(K\gg_q q^{(a+b)/3}\), hence
\(L\ll_q q^{(a-2b)/3}\). Positivity of \(L\) gives
\(a\ge2b-O_q(1)\). Also
\(M\le2K^3/X\ll_q q^{(a-2b)/2}\).
Consequently \(Y\le2L+M\ll_q q^{(a-2b)/2}\) and
\(a\ge4b-O_q(1)\).

Suppose in addition \(a\le5b-C_q\) for a sufficiently
large fixed \(C_q\). The first bound on \(L\) makes
\(2L\le Y/2\). Hence \(M\ge Y/2\) and
\(K^3\gg_q q^{a+2b}\). It follows that
\(L\ll_q q^{(a-4b)/3}\) and, using the earlier upper
bound on \(M\), \(N\ll_q q^{(a-4b)/2}\).

Modulo \(q^a\), the two equations for \(K^2\) and
\(K^3\) give
\[
 q^a\mid N^3-L^7 .
\]
This difference cannot vanish. If \(N^3=L^7\), write
\(L=t^3,N=t^7\) by prime factorization. The equation
for \(LK^2\) gives \(t^3(K^2-t^4)=q^a\); since \(q\)
is prime this forces \(t=q^g\) for some \(g\ge0\).
Thus \(K^2=q^{a-3g}+q^{4g}\). Equal exponents give
an odd 2-adic valuation. For unequal exponents,
the smaller exponent must be even, and removing
that square power would make \(1+q^d\) a square
for some \(d>0\). This is impossible for \(q\ge7\):
if \(v^2-1=q^d\) then \(v\) is even and the coprime
odd factors \(v-1,v+1\) must both be powers of \(q\).
The only possibility is \(v=2\), which would give
\(q^d=3\).

Since \(a\ge4b-O_q(1)\), the size bound now gives
\[
 q^a\le N^3+L^7\ll_q q^{7(a-4b)/3},
\]
so \(a\ge7b-O_q(1)\). Together with \(a\le5b-C_q\)
this bounds \(b\). We have proved \(a\ge5b-O_q(1)\)
in this branch.

## When \(L^2\) is the larger summand

Now suppose \(L^2\ge MX/2\). Then \(L^2\ge X/2\),
so \(K^2L<5q^a\) gives \(K^4\le50q^{a-b}\).
In particular \(a\ge b-O_q(1)\).

Put \(z=1/(K^2Y)\), \(\epsilon=K^3/X^2\) and
\(W=K^2 L/q^a\). The main equation is
\[
 W=(1+zW)^2+\epsilon,\qquad 0<W<5,\quad 0<z\le1/7.
\]
For \(k=2,3,4,5\), truncate the series with coefficient
list \(1,2,5,14,42\) after its first \(k\) terms and
write the polynomial as \(P_k(z)\). The residual
\((1+zP_k)^2-P_k\) is positive and \(O(z^k)\) on
this interval. Factoring the difference from the
exact equation shows \(0<W-P_k=O(z^k+\epsilon)\):
the coefficient of \(W-P_k\) moved to the right
is \(z(2+z(W+P_k))<1/2\). The general comparison and
the explicit orders four and five are
[checked in Lean](RootChargeCatalan.lean).

After rescaling, \(L\) exceeds the rational
\(\sum_{i=0}^{k-1} c_i q^{a-ib}/K^{2i+2}\) by
\[
 O\left(\frac{q^{a-kb}}{K^{2k+2}}+
          \frac{K}{q^{a+2b}}\right).
\]
If \(a\ge(k-1)b-O_q(1)\), multiplying this positive
difference by \(K^{2k}q^{\max(0,(k-1)b-a)}\) gives a
positive integer. The extra power of \(q\) is bounded
in this range, so ordinary integer spacing gives
\[
 1\ll_q q^{a-kb}/K^2+K^{2k+1}/q^{a+2b}. \tag{1}
\]
For \(k=2\), the upper bound on \(K\) makes the second
term \(O_q(q^{(a-13b)/4})\); this yields
\(a\ge2b-O_q(1)\). Then \(k=3\) gives
\(a\ge3b-O_q(1)\) since the second term is
\(O_q(q^{(3a-15b)/4})\).

For \(k=4\), the positive integer numerator plus its
last subtracted term, \(14q^{a-3b}\) times the same
bounded scaling factor, is divisible by \(K^2\).
Consequently
\[
 1\ll_q q^{a-4b}/K^4+
        K^7/q^{a+2b}+q^{a-3b}/K^2. \tag{2}
\]
If \(a\le4b-C_q\) for a large fixed \(C_q\), the
first term of (1) is small and (1) forces
\(K^9\gg_q q^{a+2b}\). In (2) the middle term is
then bounded above using \(K^4\le50q^{a-b}\), by
\(O_q(q^{(3a-15b)/4})\). The last term, using the
lower bound on \(K^9\), is
\(O_q(q^{(7a-31b)/9})\). Both decay as \(b\) grows
when \(a\le4b\). Thus (2) rules out this range for
unbounded \(b\), proving \(a\ge4b-O_q(1)\).

Now use \(k=5\). Adding the last term of the
positive numerator gives a multiple of \(K^2\);
adding the last two gives a multiple of \(K^4\).
These two spacings give, respectively,
\[
\begin{aligned}
 1&\ll_q q^{a-5b}/K^4+
            K^9/q^{a+2b}+q^{a-4b}/K^2,\\
 1&\ll_q q^{a-5b}/K^6+
            K^7/q^{a+2b}+q^{a-4b}/K^4+q^{a-3b}/K^2.
\end{aligned}
\]
Suppose \(a\le(31/7)b-C_q\). Then (1) forces
\(K^{11}\gg_q q^{a+2b}\). This makes
\(q^{a-4b}/K^2=O_q(q^{(9a-48b)/11})\) decay, so the
first new spacing forces \(K^9\gg_q q^{a+2b}\).
In the second spacing the middle terms are now
\(O_q(q^{(3a-15b)/4})\) and
\(O_q(q^{(5a-44b)/9})\), respectively.
The last term is \(O_q(q^{(7a-31b)/9})\). Taking
\(C_q\) large gives a contradiction for unbounded
\(b\), and bounded \(b\) is absorbed into the additive
constant. Thus \(7a\ge31b-O_q(1)\).

Since \(a=2e-7j\) and \(b=4j-e\), this last inequality
is \(173j\le45e+O_q(1)\). The same bound follows
from the stronger \(a\ge5b-O_q(1)\) in the other
case. The comparison lemmas are kernel checked;
the integer-identity and spacing argument above is
an ordinary mathematical proof.
