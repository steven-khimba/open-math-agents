# Product spacing strengthens the core-root charge cap

Let \(q\ge7\) be an odd prime. If \(p\) is an odd divisor of \(q^e+1\) and \(q^j\mid p+1\), \(j>0\), then
\[
 1766j\le459e+O_q(1).
\]
The proof combines two positive rational spacings from the [fifth-order core charge bound](core-root-global-charge-precision.md) to make a product in which the growing parameter \(K\) cancels exactly.

Use the notation of that bound: \(a=2e-7j\), \(b=4j-e\), and positive integers \(K,L\) in the interesting range \(3j<e<4j\). The branch with \(K^3\) the larger summand already gives \(a\ge5b-O_q(1)\). We work in the other branch. Put \(d=7a-31b\). The preceding cap gives \(d\ge-O_q(1)\). We may also assume \(a\le319b/70\), as the proposed result is immediate otherwise. The fifth-order comparisons in that range give
\[
 K^9\gg_q q^{a+2b},\qquad K^2\ll_q q^{a-3b}.
\]
For the lower bound first use the plain fifth-order spacing to obtain \(K^{11}\gg_q q^{a+2b}\), and then use the comparison modulo \(K^2\). For the upper bound use the comparison modulo \(K^4\), in which the \(K^7/q^{a+2b}\) and \(q^{a-4b}/K^4\) terms tend to zero in the stated range.

Write \(z=1/(K^2q^b)\), \(W=K^2 L/q^a\) and \(\epsilon=K^3/q^{2a+2b}\), so \(W=(1+zW)^2+\epsilon\). For \(P=1+2z+5z^2+14z^3+42z^4\), subtracting its polynomial identity gives
\[
 W-P=\epsilon+O(z\epsilon+z^5),\qquad W-P>\epsilon .
\]
Indeed the positive polynomial residual \((1+zP)^2-P\) is \(O(z^5)\), and the difference coefficient \(z(2+z(W+P))\) is positive and \(O(z)\), bounded by \(1/2\).

Since \(a>4b\) for large \(b\), the fifth-order remainder \(\mathcal R=K^{10}(L-q^aP/K^2)\) is a positive integer. Its more precise estimate is
\[
 \mathcal R=\frac{K^{11}}{q^{a+2b}}+
 O\left(\frac{K^9}{q^{a+3b}}+\frac{q^{a-5b}}{K^2}\right),
 \qquad
 \mathcal R>\frac{K^{11}}{q^{a+2b}} .
\]
The following are positive integers by the same divisibility comparisons modulo \(K^2,K^4\):
\[
 V=\frac{\mathcal R+42q^{a-4b}}{K^2},\qquad
 Z=\frac{\mathcal R+14K^2q^{a-3b}+42q^{a-4b}}{K^4}.
\]
Set \(V_0=K^9/q^{a+2b}\) and \(Z_0=14q^{a-3b}/K^2\). Then \(V>V_0>0\) and \(Z=Z_0+V/K^2>Z_0>0\). In particular
\[
 0<V^2 Z^9-V_0^2Z_0^9=V^2 Z^9-14^9q^d.
\]
The rightmost difference has a bounded denominator because \(d\ge-O_q(1)\), so it is bounded below by a positive constant depending only on \(q\).

On the other hand, the bounds on \(K\) give
\[
\begin{aligned}
 \frac{V-V_0}{V_0}
 &\ll_q q^{-b-2(a+2b)/9}
       +q^{(5a-53b)/9}
       +q^{d/9-b},\\
 \frac{Z-Z_0}{Z_0}
 &=\frac{V}{14q^{a-3b}}
   \ll_q q^{(5a-25b)/2}.
\end{aligned}
\]
For the first line divide the three error terms in \(V\) by \(V_0\) and use the lower bound on \(K^9\). The errors tend to zero throughout the range under consideration. For the second line use \(V=O_q(V_0)\), and \(V_0\ll_q q^{d/2}\) from the upper bound on \(K^2\).

Multiplying the relative errors by \(O_q(q^d)\) bounds the positive product difference. Under \(a\le319b/70\), all the resulting exponents are negative by a fixed multiple of \(b\), except possibly
\[
 \frac{10}{9}d-b=\frac{70a-319b}{9}.
\]
For the term from \(Z\), for example, the exponent is \((19a-87b)/2\le-29b/140\). Hence taking \(a\le319b/70-C_q\) for sufficiently large fixed \(C_q\) would make the positive product difference too small for its bounded denominator. This proves \(70a\ge319b-O_q(1)\), equivalent to the claimed charge cap.

## A second product spacing

The same parameters give the further bound
\[
 11443j\le2974e+O_q(1).
\]
We may now assume \(a\le2068b/453\). The preceding result gives \(a\ge319b/70-O_q(1)\). In particular \(d=7a-31b>0\) for large \(b\), so
\(\Delta=V^2Z^9-14^9q^d\) is a positive integer. Put
\[
 x_0=\frac{42q^{a-4b}}{K^2 V_0},\quad
 x_1=\frac{V-V_0}{V_0}-x_0,\quad x=x_0+x_1,\quad
 y=\frac{Z-Z_0}{Z_0}.
\]
The refined estimate of \(\mathcal R\) gives \(x_1>0\). The exact expansion
\[
 \Delta=V_0^2Z_0^9\big((1+x)^2(1+y)^9-1\big)
\]
has a positive leading comparison
\[
 \Delta_0=2x_0 V_0^2 Z_0^9=6V_0 Z_0^{10}q^{-b},
 \qquad \Delta>\Delta_0 .
\]
In this narrower range, \(q^d x_1\) and \(q^d y\) tend to zero by the bounds in the first comparison. For example the exponent for \(q^d y\) is \((19a-87b)/2\), strictly negative at \(a=2068b/453\). Since \(\Delta\ge1\) and \(\Delta=O_q(\Delta_0)+o(1)\), we get \(\Delta_0\gg_q1\). Its exact expression is a fixed positive constant times \(q^{9a-33b}/K^{11}\), sharpening the upper bound to
\[
 K^{11}\ll_q q^{9a-33b}.
\]

The binomial expansion of \((1+x)^2(1+y)^9\) also gives
\[
 0<\frac{\Delta-\Delta_0}{\Delta_0}
 \ll_q x_1/x_0+y/x_0+x+y ,
\]
since \(x,y\to0\). Direct comparison of the two error terms in \(V\) with the term defining \(x_0\), and use of \(V=O_q(V_0)\), now give
\[
 x_1/x_0\ll_q q^{(59a-286b)/11}+\frac1{K^2q^b},
 \qquad
 y/x_0\ll_q q^{(136a-627b)/11}.
\]
Indeed the respective expressions before applying the sharpened bound are \(K^9q^{b-2a}+1/(K^2q^b)\) and \(K^{20}q^{-4a+3b}\). These ratios also tend to zero in the stated range.

Set \(d_2=70a-319b\), which is bounded below by the first product spacing. Here the exact cancellation is
\[
 \Delta_0^9 V_0^{11}=6^9 14^{90}q^{10d-9b}
                   =6^9 14^{90}q^{d_2}.
\]
Thus \(\Delta^9V^{11}-6^9 14^{90}q^{d_2}\) is strictly positive with bounded denominator. Its size is \(O_q(q^{d_2})\) times the sum of the relative error bounds just given and the earlier bounds on \(x,y\). Under \(a\le2068b/453\) every resulting exponent is negative by a fixed multiple of \(b\), except possibly
\[
 d_2+\frac{136a-627b}{11}=\frac{906a-4136b}{11}.
\]
This bounds \(453a-2068b\) from below by a constant depending on \(q\). Substituting \(a=2e-7j\), \(b=4j-e\) gives the claimed inequality.
