# The additive boundary for the \(45/173\) core-root cap

Fix an odd prime \(q\ge7\). Let \(p\) be an odd divisor of \(q^e+1\) and \(q^j\mid p+1\), \(j>0\). The [fifth-order cap](core-root-global-charge-precision.md) gives \(173j\le45e+O_q(1)\). Its additive boundary is excluded:
\[
 45e-173j\ \longrightarrow\ +\infty
\]
along every sequence of such divisors with \(e\to\infty\).

## The limiting shape of an extremal sequence

Suppose instead that \(173j-45e=O_q(1)\) along an unbounded subsequence. Use \(a=2e-7j\), \(b=4j-e\), and the variables \(K,L,M,N\) from the cap proof. Then
\[
 a=\frac{31}{7}b+O_q(1),\qquad b\longrightarrow\infty .
\]
The case \(K^3\ge MX/2\) is excluded because it gives \(a\ge5b-O_q(1)\). In the \(L^2\) branch, the plain fifth-order spacing first gives \(K^{11}\gg_q q^{a+2b}\). The spacing modulo \(K^2\) then gives \(K^9\gg_q q^{a+2b}\). Finally the spacing modulo \(K^4\) has all terms tending to zero except possibly \(q^{a-3b}/K^2\). This forces \(K^2\ll_q q^{a-3b}\). Together these imply
\[
 \log_q K=\frac57 b+O_q(1).
\]

Here \(a>4b\) for large \(b\), so the fifth-order remainder is the positive integer
\[
 {\cal R}=K^{10}L-K^8q^a-2K^6q^{a-b}
              -5K^4q^{a-2b}-14K^2q^{a-3b}-42q^{a-4b}.
\]
It satisfies
\[
 0<{\cal R}\ll_q q^{a-5b}/K^2+K^{11}q^{-a-2b}.
\]
The integer
\[
 Z=\frac{{\cal R}+14K^2q^{a-3b}+42q^{a-4b}}{K^4}
\]
is positive and bounded, by the same fifth-order estimates. The displayed equality rearranges to
\[
 Z K^2-14 q^{a-3b}=\frac{{\cal R}+42q^{a-4b}}{K^2}>0 .
\]
The right side is bounded. Indeed \(K^9q^{-a-2b}=O_q(1)\) by the limiting exponent of \(K\), and all other terms after division by \(K^2\) tend to zero.

## Restricted-denominator approximation

Pass to a further subsequence where \(Z\) is fixed and \(a-3b=2t+\eta\) has fixed parity \(\eta\in\{0,1\}\). Then \(t\to\infty\), and
\[
 0<\frac{K}{q^t}-\sqrt{\frac{14q^\eta}{Z}}=O_q(q^{-2t}).
\]
The reduced denominators are powers of the fixed prime \(q\). They must be unbounded, since the values converge and the inequality is strict. If the target is rational, elementary rational separation contradicts this approximation. If it is irrational, Ridout's restricted-denominator refinement of Roth's theorem excludes the infinitely many approximations of exponent greater than 1. This proves the unbounded additive gap. [Ridout, *Rational approximations to algebraic numbers*](https://doi.org/10.1112/S0025579300001182)

For a true charge \(j=v_q(p+1)\), the parameters also satisfy useful unit restrictions. Write \(p=Aq^j-1\), \((q^e+1)/p=Bq^j-1\), and \(A+B=Kq^j\), \(AB=q^{e-3j}q^j+K\). Since \(q\nmid A\), reducing these two equations modulo \(q\) shows \(q\nmid B,K\). Moreover \(A,B\) are coprime. Any common prime would divide \(K\), then divide \(q^{e-2j}\), and neither admits \(q\). It follows that \(\gcd(K,L)=\gcd(K,M)=\gcd(K,N)=1\) from the defining equations. These conditions can be included in an exact finite charge screen. The irrationality argument above does not need them, since cancellation can only reduce the power-of-\(q\) denominator.
