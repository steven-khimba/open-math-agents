# The physical quarter return when the long-leg product is single

Work in the endpoint \(x=w=t=1/4\) of [Cube66](Cube66.md). The case in
which \(I\) is the single jump is excluded by the odd-even remainder in the
cubic expansion. This note treats the remaining alternative: \(P\) has one
row extra \(U\) of height \(t\), while \(I\) has no row extra of height
\(t\).

All logarithmic heights below are divided by \(H=A/2\). A small integer or
rational has numerator and denominator of logarithm \(o(H)\).

## The row extra in \(P\) is one physical payment

The positive row-extra jumps in \(I\) have total mass \(t\), and each is
strictly smaller than \(t\). Their physical constituent payments also have
individual limiting weights below \(t\). At a good cut tending to \(t\)
from below, these payments cross into the selected configuration and use
the entire entering budget \(t+o(1)\). This is the dyadic-capacity argument
of [Distance66](Distance66.md), applied first to finite sublists and then to
the vanishing tail.

If the row extra \(U\) were made of two substantial physical payments, or
of a family whose maximum stayed below \(t\), those payments would cross
the same diagonal cut in addition to the already exhausting \(I\)-payments.
The small-input estimate handles any vanishing remainder. Therefore

\[
 U=r_* L_*,\qquad \log r_*/H\longrightarrow t,qquad
 \log L_*=o(H),                                      \tag{1}
\]

where \(r_*\) is one physical payment. Absorb \(L_*\) into the other small
extra factors. Thus the single row jump may be treated as an individual
physical quarter input.

## Correction on the supplier trace

The argument below that the initial output has height exactly t is withdrawn. The trace can descend from a larger payment. Equations (2) and (3) with small path coefficients apply only if the initial output has height t. See [Return68](Return68.md) for the corrected trace and the exclusion of that equal-height case.

## Earlier attempted trace (conditional on no substantial drop)

The supplier of \(r_*\) has height \(t+o(1)\). Follow largest parents
backwards above a fixed good cut just below \(t\). The inputs belonging to
the smaller \(I\)-jumps already exhaust that cut. Hence the trace cannot
exit below it. A loop would have only negligible input from its complement,
contrary to the subset input bound. As in
[Physical65](Physical65.md), secondary inputs along the trace have aggregate
weight \(o(1)\).

The trace therefore reaches the selected two-path configuration. Its first
edge in forward order is an individual side output \(z_*\) of weight
\(t+o(1)\). The endpoint comparison and telescoping show that the connecting
path has total extra and side products of logarithm \(o(H)\). Its exact
composition is

\[
 I_*z_*=M_*U-B_*,                                  \tag{2}
\]

where \(I_*\) is positive odd, \(M_*\) is positive even, \(B_*\) is
positive odd, and all three are small. If the payment is direct, use
\(I_*=M_*=1\) and \(B_*=0\).

Since the short-leg side product \(m\) is small in the quarter endpoint,
\(z_*\) divides either the long-leg multiplier product \(a\) or the common
product \(G=lC\). In particular one of these two products contains an
individual physical jump of height \(t\).

## Cancelling the matched pair leaves another small odd defect

Write

\[
 P=U\bar P,qquad G a m=z_*J.
\]

Here \(\bar P\) is small, \(J\) has height \(t+o(1)\), and \(J\) is even.
The second defect of Theta64 is

\[
 T'=G a m-PQI=z_*J-U\bar P QI.
\]

Multiply by \(I_*\) and use (2). The exact result is

\[
 C_*U=I_*T'+JB_*,qquad
 C_*=JM_*-I_*\bar P QI.                         \tag{3}
\]

The right side of the first equation is positive, so \(C_*>0\). It has
logarithm \(o(H)\), since its numerator has height at most \(t+o(1)\) and
\(U\) has height \(t+o(1)\). Moreover \(C_*\) is odd. For a nonempty trace,
\(JM_*\) is even and \(I_*\bar P QI\) is odd. In the direct case \(J\) is
even and the same conclusion holds.

Thus the physical quarter pair can be peeled from \(T'\) without losing
positivity or parity. Equation (3) is an additional exact small-defect
identity, not merely a height comparison.

## The long-leg offset and its parity remainder

Split the long leg at the row containing \(U\). Let \(B\) be the selected
payment entering that row. Cube66 gives \(B/U^4\) small. Write the two
compositions as

\[
 a_0B=P_0y+R_0,qquad
 a_1D=UP_1B+R_1.                                  \tag{4}
\]

The products \(P_0,P_1\) are positive odd and small. The offsets
\(R_0,R_1\) are positive odd. The marked row lies after the descent from
the initial long payment to height one, so the first composition is
nonempty and \(a_0\) is even. The suffix multipliers \(a_1\) are small, as
in the fifth-power construction of Cube66.

Put \(\kappa=B/U^4\). Direct substitution in (4), using
\(P=P_0UP_1\), gives

\[
 y=\zeta P^4-\sigma,qquad
 R=\sigma P+\varepsilon,qquad
 aD=\zeta P^5+\varepsilon,                       \tag{5}
\]

where

\[
 \zeta=\frac{a_0\kappa}{P_0^5P_1^4},qquad
 \sigma=\frac{R_0}{P_0},qquad
 \varepsilon=a_0R_1.                              \tag{6}
\]

This is the promised exact affine form of the long-leg offset.

Let \(K=N+l\). From

\[
 TD=GzR+PK,qquad T=Gaz-PQr,
\]

multiply the first equation by \(a\), eliminate \(Gaz\), and divide by
\(P\). One obtains

\[
 T\zeta P^4-T\sigma=Qr(\sigma P+\varepsilon)+aK.   \tag{7}
\]

Set \(h=\varepsilon/\sigma\). Polynomial division by
\(\sigma(P+h)=R\) gives

\[
 Qr=\frac{T\zeta}{\sigma}
       (P^3-hP^2+h^2P-h^3)+\frac{\Delta}{R},       \tag{8}
\]

with exact remainder

\[
 \Delta=T\zeta h^4-T\sigma-aK.                    \tag{9}
\]

The remainder cannot vanish. All denominators displayed in (6) are odd.
The rational \(\sigma\) is a two-adic unit, while \(\varepsilon\), \(h\)
and \(\zeta\) have positive two-adic valuation because \(a_0\) is even.
Also \(aK\) is even. After clearing the odd denominators, the first and
third terms of (9) are even and \(T\sigma\) is odd. Therefore

\[
 v_2(\Delta)=0,\qquad \Delta\ne0.                 \tag{10}
\]

This is the fifth-power analogue of the decisive cubic parity calculation,
but with the opposite logical role. Any spacing argument which forced the
remainder in (8) to vanish would immediately exclude the \(P\)-single
case.

## Why parity alone does not yet finish

In the cubic \(I\)-single case, the corresponding coefficients are small,
so rational spacing forces its remainder to vanish and parity contradicts
that equality. Here the prefix multiplier \(a_0\) carries the positive
long-leg side mass \(b\). Both \(\sigma=R_0/P_0\) and
\(h=a_0R_1P_0/R_0\) can have numerator or denominator of logarithmic height
comparable with \(bH\). Consequently the last term \(\Delta/R\) in (8) is
not known to be exponentially smaller than rational spacing for the cubic
prefix.

The new physical identity (3) does not by itself remove that denominator.
If \(z_*\mid a\), then the suffix after the marked row is small, so the
quarter factor lies in the prefix product \(a_0\). If \(z_*\mid G\), it
lies on the common segment instead. In either case (3) cancels the matched
factor from the global defect, but it does not determine its position inside
the reverse positive series for \(R_0/a_0\).

The remaining target is therefore precise. One must use (3), together with
the order of the physical quarter factor in \(a_0\) or \(G\), to show that
the reduced denominator of \(h\) is small enough for (8) to force
\(\Delta=0\). Equation (10) would then give the contradiction. Without an
order or gcd bound on \(R_0\), the \(P\)-single case remains open.
