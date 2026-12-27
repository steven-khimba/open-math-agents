# A further restriction when the two incoming weights are 1 and 1/2

Under the Top64 hypotheses suppose x=0 and u=1/2. Then d=0
by [Dyadic65](Dyadic65.md) and [Zero65](Zero65.md), since any
d>0 forces the exceptional case. We claim in addition

    b>0,     s>1/2.

That is, both legs must have substantial side outputs. Here
P,I,T,T',λ,l,C are small in the sense of Zero65. So is J
of Theta64 equation (4), since it has subexponential absolute
size and denominator. Q and r have height 1/2.

## The two endpoints

If s=1/2, m,S are small. Then r=h+(1+P Q I/T')B with
h=IT/T' and B=S/m small and positive. Furthermore

    l C m R=T I λ r−J,
    I P (N+l)=J r+l C S R.

It follows that r and N+l are both affine in Q with small
rational coefficients and r has positive constant term.

If b=0, a,R are small. Now

    T I λ r=(P Q I+T') R/a+J,
    I P (N+l)=(J+T' R/a)r−I T R/a,

where the second line uses T' r=IT+l C a S.
Thus r and N+l are again affine in Q with small rational
coefficients. The constant term of r is positive since
J+T'R/a>0 by the second line.

## Excluding either endpoint

Use the common segment of Zero65. Its multipliers have negligible
total log height since d=0. All the extra mass 1/2 therefore
appears in a single positive series

    (N+l)/Q = Σ_i (∏_{j<i} c_j)/(∏_{j≤i} U_j)=α+β/Q,

with small rational α,β. The mass in individually vanishing
extras tends to zero by the small-input bound. If there are
two positive limiting jumps, choose the earlier, of size f with
preceding mass p. Then p+f<1/2. The corresponding prefix has
denominator height at most p and distance to α of height −p−f,
since the positive tail dominates β/Q. This violates rational
separation. Hence a single jump accounts for 1/2.

That case is impossible by the linear and cubic comparisons
in Zero65. They use only the positive affine relation of r to Q,
the small ratio D/r², and the negligible multiplier and extra
costs before the unique jump. All hold here.
