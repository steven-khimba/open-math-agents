# Unconditional gcd bounds for intruders at two Pell indices

Use the [norm-two Pell orbit](dec16-pell-core-dynamics.md), with \(x_i=U_i+U_i'\), \(U_i=A_0\lambda^i\), \(U_iU_i'=1/2\), and \(K=\mathbb Q(\sqrt D)\). Let \(Q_0,Q_h\) be intruders at \(i,i+h\), with \(h>0\). Put \(U=U_i\), \(L=\lambda^h\) and \(G=\gcd(Q_0,Q_h)\). For \(U\ge2\) the following bounds hold with no abc assumption:
\[
G^2<4L^4U^3.
\]
If \(Q_h/Q_0\) is a square in \(K\), the stronger bound is
\[
G<4rL^2U,\qquad r=\operatorname{sf}(Q_0/G),
\]
where \(r=1\) if the ratio is a rational square and \(r\mid D\) otherwise. Here \(\operatorname{sf}\) denotes the squarefree part. Both statements concern arbitrary intruders, with no restriction on the lag.

## Proof

The inequalities defining the open interval give \(0<e,f<2\), where
\[
\sqrt{Q_0}=U-e,\qquad \sqrt{Q_h}=LU-f.
\]
Indeed, \(x_i-2=U+1/(2U)-2>U-2\), and \(x_i^2-2=U^2-1+1/(4U^2)<U^2\), with the same argument at \(i+h\).

The nonzero algebraic integer \(\alpha=(Q_h-L^2 Q_0)/G\) has \(|\alpha|<4L^2 U/G\) by the difference of the two squares. Its conjugate satisfies \(|\alpha'|<L^2U^2/G\): both positive terms in the difference are less than \(L^2U^2/G\). Non-vanishing follows because \(L^2\) is irrational, as its conjugate is \(L^{-2}\ne L^2\). The nonzero integer norm of \(\alpha\) then proves the first bound.

For the second bound write \(Q_0/G=a^2r,\ Q_h/G=d^2s\) with \(r,s\) squarefree. They are coprime by the definition of \(G\). If the ratio is a square in \(K\), then \(rs=1\) or \(rs=D\). To see this, a square root of a rational number in \(K\) is rational or a rational multiple of \(\sqrt D\), by examining the coefficient of \(\sqrt D\) in its square. Thus \(r\mid D\), and
\[
\beta=d\sqrt{rs}-La r=\sqrt{r/G}\, (Le-f)
\]
is an algebraic integer in \(K\). It is nonzero since otherwise \(L^2=Q_h/Q_0\). Its absolute value is less than \(2L\sqrt{r/G}\). At the other embedding the first term has the same absolute value as \(d\sqrt{rs}\), and the second term has absolute value \(L^{-1}ar\). Therefore \(|\beta'|<(L+L^{-1})U\sqrt{r/G}<2LU\sqrt{r/G}\). Its nonzero integer norm gives \(G<4rL^2U\).

## Consequences for squarefree cores

If \(Q_0=a_0^2b_0^3,\ Q_h=a_h^2b_h^3\) with squarefree \(b_0,b_h\), then \(g^3\mid G\) for \(g=\gcd(b_0,b_h)\). The unrestricted bound gives \(g^6<4L^4U^3\). The stronger bound applies if the cores are equal or their product has squarefree part \(D\). In those cases \(b_0/g\mid D\), so
\[
b_0^3<4D^4L^2U.
\]
For equal cores the factor \(D^4\) can be dropped. In particular, if \(b_0\ge x_i^\delta\) with fixed \(\delta>1/3\) and the two cores have the same square class in \(K\), repeated occurrences with \(i\to\infty\) satisfy
\[
\liminf \frac{h}{i}\ge\frac{3\delta-1}{2}.
\]
Here \(\log U=i\log\lambda+O(1)\). This yields an unconditional positive proportional lag for large cores. On the 23 orbit it improves the exponent \(\delta/3\) of the [conditional square-class lag bound](square-recurrence.md) when \(\delta>3/7\) and the cores are equal. The estimate allows many small cores and allows distinct cores with small gcd at nearby indices.
