# A wider interval below every fixed Pell orbit for each cube class

Fix a squarefree \(D\) and a positive norm-two Pell orbit
\[
x_n=A\lambda^n+A'\lambda^{-n},\qquad AA'=1/2,
\]
where \(A,A'\) are positive conjugates in \(K=\mathbb Q(\sqrt D)\) and \(\lambda>1\) is a quadratic unit of norm one. In particular these hypotheses hold for the [two-square candidate orbits](dec16-pell-core-dynamics.md).

For any fixed positive integer \(a\) and \(0<\varepsilon<1/3\), there are no positive integers \(b\) satisfying
\[
0\le x_n-a b^{3/2}\le x_n^{1/3-\varepsilon}
\]
once \(n\) is sufficiently large, with the threshold allowed to depend on \(a\), the orbit and \(\varepsilon\). The same holds for any prescribed finite list of \(a\). This extends the [fixed square coefficient exclusion](covers.md#a-uniform-consequence-for-unrestricted-intruders) for the 23 family to all these orbits and from a fixed root interval to a growing one.

## Proof

Put \(U=A\lambda^n\) and \(V=A'\lambda^{-n}=1/(2U)\). Both \(x_n\) and \(a b^{3/2}\) are asymptotic to \(U\) if the displayed inequalities hold along an unbounded sequence. By the mean value theorem for \(z\mapsto (z/a)^{2/3}\),
\[
|b-(U/a)^{2/3}|=O_a(U^{-\varepsilon}).
\]
Write \(n=3k+r\) with \(0\le r\le2\). Then \(T=(U/a)^{2/3}=\delta(\lambda^2)^k\) with the positive real \(\delta=(A\lambda^r/a)^{2/3}\). We work separately in the three residue classes.

If \(\delta\notin K\), the polynomial \(Z^3-(A\lambda^r/a)^2\) is irreducible over \(K\). Indeed, since \(K\) is real, its sole real root \(\delta\) is its only possible root in \(K\). The other roots \(\delta e^{\pm 2\pi i/3}\) give conjugates of \(T\) over \(K\) of absolute value \(T>1\) for large \(k\). In particular \(T\) is irrational and fails the pseudo-Pisot condition. The [Corvaja–Zannier Main Theorem](https://arxiv.org/abs/math/0403522), with \(u=(\lambda^2)^k,\ q=1\), now gives \(\|T\|\ge\lambda^{-\varepsilon k}\) eventually, since \(H(u)=\lambda^k\). The bound \(O(U^{-\varepsilon})=O(\lambda^{-3\varepsilon k})\) contradicts this.

If \(\delta\in K\), its conjugate is positive because its cube is \((A'\lambda^{-r}/a)^2\). Hence \(T'=(V/a)^{2/3}>0\) is \(O_a(U^{-2/3})\). Choose a positive integer \(d\) such that \(d\delta\) is an algebraic integer. Since \(\lambda\) is a unit, \(d(T+T')\) is a rational integer. The approximation forces \(b=T+T'\) eventually, as their difference is in \(d^{-1}\mathbb Z\) and tends to zero. But then
\[
a^2 b^3=U^2+V^2+3a^2TT'(T+T')
=x_n^2-1+3(a^2/4)^{1/3}(T+T')>x_n^2
\]
for all sufficiently large \(n\). This contradicts \(a b^{3/2}\le x_n\).

## What remains

Any powerful number has a unique representation \(a^2b^3\) with \(a\) cube-free. If a prime has exponent \(e\) in the powerful number, choose its exponent \(i\) in \(a\) in \(\{0,1,2\}\) with \(2i\equiv e\pmod3\). Then \(e-2i\ge0\), since \(e\ne1\). Thus any proposed sequence of intruders must eventually leave every prescribed finite list of cube classes, even in the above growing interval in square-root coordinates. In particular its cube parameters satisfy \(b=o(x_n^{2/3})\). In the possible quadratic exception the trace produces a value on the upper side of \(x_n^2\), so it cannot obstruct the progression. The argument gives no uniform threshold over growing cube-free coefficients \(a\), which is needed to deduce a clean subsequence.
