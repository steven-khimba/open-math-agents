# Frontier thickness from the next visits of growing paths

Let \(T\) be an infinite forest of ordinary prime labels, with
each label having at most one supplier and every ordinary child
dividing its parent's shift. The shift can also have arbitrary
repeated factors; their allowed set need not be finite. Assume the
real gain \(R=\prod_{p\in T}(1+1/p)\) is rational. At the numerical
cut through \(x\in T\), let \(Q(x)\) be the product of the
ordinary frontier roots. Let
\[
  \Lambda=\limsup_{x\in T,\ x\to\infty}
                  \frac{\log Q(x)}{\log x}.
\]
Suppose \(1<L<2\) and \(\Lambda<L\). Eventually the growth must
take place on finitely many unary paths. If at least \(k\ge2\)
of them grow infinitely, there is some \(r\in[1/(L-1),L]\)
such that
\[
 r(L-1)\ge 1+L(2-L)\sum_{j=1}^{k-2}r^j.                 \tag{1}
\]
In particular, at least three growing paths require
\(\Lambda\ge1.839286755\ldots\), the real root in \((1,2)\)
of \(X^3-X^2-X-1\). At least four require
\(\Lambda\ge1.927561975\ldots\), the real root of
\(X^4-X^3-X^2-X-1\) in that interval.

## Recovering the tail without a finite palette

Write \(H=\log Q(x)\). The numerical cut is downward closed and
its gain is \(W/Q(x)\) for an integer shift numerator \(W\). The cut
gain is below \(R\) and tends to \(R\), so \(\log W=H+O_R(1)\).
If \(R=\alpha/\beta\) is reduced,
\[
 R-W/Q(x)\ge1/(\beta Q(x)).
\]

When a new leaf \(y\) enters immediately after largest label \(x\),
the new frontier contains both \(y\) and \(x\). Thinness therefore
gives \(\log y\ge \log x/(L-1)\). Successive leaves are
power-spaced, so the sum of reciprocals of future leaves after any
cut, from the first such leaf onwards, is at most a constant times
the reciprocal of that first leaf.

For any numerical cut with next label \(y\), the omitted labels are
covered by upward paths from the first external supplier of each
cut root and from the omitted leaves. To see the cover, descend from
an omitted label down any child path until its last omitted label.
It is an omitted leaf or has a child in the cut. In the latter
case that child is a cut root. The log gain along a path starting
at \(z\) is \(O(1/z)\), since each supplier is at least twice its
odd child minus one. The number of cut roots is \(O(H)\) and each
path in the cover starts at a label at least \(y\). Thus the log
gain of the tail is \(O((1+H)/y)\), and comparison with the
integer gap proves
\[
 v=\log y\le H+O_R(\log(2+H)).                            \tag{2}
\]
At a leaf the new cut also gives \(H+v\le Lv\), contradicting
(2) at large labels. There are finitely many leaves, and every
fork decreases the number of roots. All sufficiently late
updates are therefore unary on finitely many paths.

## Every growing path must be large enough at its next visit

For a late unary update let \(u\) be the logarithm of the head
being replaced and \(v\) the logarithm of the new head. The
new total is \(H'=H-u+v\le Lv\). Equation (2) gives
\[
 u\ge (2-L)H-o(H),\qquad H'/H\le L+o(1).                \tag{3}
\]
Thus an unattended path cannot wait through arbitrarily many
increases of the total mass. A switch updates a different path
from the one whose head is currently the largest. It retains that
largest head, of mass at least \(H/L\). Since the retained mass is
\(H-u\) and \(v\ge (H-u)/(L-1)\), the new total is at least
\(H/(L-1)\). There are infinitely many switches when \(k\ge2\).
Set \(r=\liminf H'/H\) over switch updates. By (3),
\(1/(L-1)\le r\le L\).

At a switch, order any \(k-2\) growing paths other than the old
largest and the path being updated by the times they next update.
The \(j\)-th such path waits through at least \(j\) switches,
including the current one. Its head remains constant until that
visit. For fixed \(k\), its mass at the current cut is at least
\((2-L-o(1))(r-o(1))^jH\), by (3) at that future visit and the
definition of \(r\). All intervening unary updates increase the
total as well. The mass retained at the current switch is
therefore at least
\[
 H-u\ge \left(1/L+(2-L)\sum_{j=1}^{k-2}r^j-o(1)\right)H.
\]
Use \(H'\ge L(H-u)/(L-1)\) and take a liminf to obtain (1).
The argument makes no restriction on the gap between switches.

## Explicit consequences of the polynomial test

For \(k=3\), put \(f_L(r)=(1+L(2-L)r)/(L-1)-r\).
This is affine in \(r\), positive at zero, and positive at
\(r=L\) when \(L\) is below the root of
\(L^3-L^2-L-1\). Thus (1) is impossible on the required interval.

For \(k=4\), replace \(r\) in the sum by \(r+r^2\). At the
quartic root \(\lambda\), the derivative of \(f_\lambda\)
at \(r=\lambda\) is strictly negative. Indeed
\(1.92<\lambda<1.93\) and
\[
 \lambda(2-\lambda)(1+2\lambda)/(\lambda-1)
   < 1.93\cdot0.08\cdot4.86/0.92 < 1.
\]
The same strict sign holds for \(L\) close enough below the root.
The derivative is increasing in \(r\), so \(f_L\) decreases
throughout \([0,L]\). But \(f_L(L)>0\) below the root.
If \(\Lambda\) were strictly below the root we could choose just
such an \(L\) between them.

For \(k\ge3\), Bernoulli's inequality yields a simpler
closed-form bound. As \(r>1\), writing \(m=k-2\),
\[
 L(2-L)\sum_{j=1}^m r^j\le r(L-1)-1 < r-1,
 \qquad \sum_{j=1}^m r^j\ge (r-1)m(m+1)/2.
\]
Consequently \(\Lambda(2-\Lambda)\le
2/((k-2)(k-1))\) whenever \(\Lambda<2\). The polynomial
test itself is stronger and only involves a single variable
\(r\) in a bounded interval. These are restrictions on rational
limiting forests, including limits with a varying repeated
palette whenever their real gain is known to be rational.

The two polynomial implications are checked in
[FrontierVisitPolynomial.lean](FrontierVisitPolynomial.lean).
