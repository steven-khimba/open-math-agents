# Spacing for a shifted seed divisor and charge inside a core tree

Let \(q\ge2\) be an integer, \(e,j\ge1\), and let \(p>0\) divide \(q^e+1\). Suppose \(p\equiv-d\pmod{q^j}\) with \(d\ge1\). Then either
\[
 q^j<(4d)^6,
\]
or both bounds hold:
\[
 q^{7j-2e}\le7d^4,qquad q^{26j-7e}\le20\cdot18^5d^{25}.
\tag{1}
\]
No primality or squarefreeness of \(p\) is needed. The shift \(d\) permits application to an internal charged vertex through its terminal ancestor.

## Shifted factor identities

Put \(T=q^j\) and assume \(T\ge(4d)^6\). The complementary factor \(C=(q^e+1)/p\) satisfies \(dC\equiv-1\pmod T\), since \(pC\equiv1\pmod T\) as soon as \(j\le e\). In fact \(j\le e\) because otherwise \(0<p+d\le q^e+1+d\le T/2+1+d<T\), contrary to \(T\mid p+d\). Write
\[
 p=TA-d,\qquad dC=TB-1,
\]
with \(A,B\ge1\). Multiplication gives
\[
 T AB-A-dB=dq^{e-j}.
\tag{2}
\]
First suppose \(2j>e\). Then \(Z=q^{e-j}\le T/2\). Since \(TA-d\ge TA/2\) and \(TB-1\ge TB/2\),
\[
 AB\le 4d(q^e+1)/T^2\le8d Z/T\le4d,
 \qquad T\le8dZ.
\]
By (2), \(Z\mid A+dB\). Also \(A+dB\le d(AB+1)\le5d^2\). This gives \(T\le40d^3\), contradicting the assumed size of \(T\). Thus \(2j\le e\).

Put \(Q=q^{e-2j}\). By (2), there is a positive integer \(K=(A+dB)/T\). The two positive integers \(A,dB\) obey
\[
 A+dB=TK,\qquad A(dB)=d^2Q+dK,
 \qquad K(T-d)\le d^2Q+1.
\tag{3}
\]
The final inequality uses the sum bound \(A+dB\le A(dB)+1\). If \(e<3j\), then \(Q\le T/2\). Put \(U=\min(A,dB)\). Equation (3) and \(T-d\ge T/2\) give \(K\le d^2+2/T<d^2+1\), and \(U\le2A(dB)/(A+dB)\le d^2+2d/T<d^2+1\). Both integers are at most \(d^2\). Reducing (3) modulo \(Q\) gives \(Q\mid U^2+dK\), hence \(Q\le2d^4\) and \(T\le d^2Q+d+1\le4d^6\), again a contradiction. Therefore \(3j\le e\).

## Two divisibility bounds

The claims in (1) hold directly if \(4j\le e\). Otherwise set \(r=e-3j\), \(R=q^r\), \(a=2r-j\), \(b=j-r\), \(Y=q^b\). Then \(Q=TR\) and \(R\le T/2\). Equation (3) yields \(K\le3d^2R\) and \(U\le 2d^2R/K+2d/T<2d^2R+1\), so \(U\le2d^2R\). Reduce (3) modulo \(T\) to get \(T\mid U^2+dK\), thus
\[
 T\le U^2+dK\le7d^4R^2.
\tag{4}
\]
This is the first exponent bound in (1).

For the second, put \(L=KU-d^2R\). Equation (3) gives \(TL=U^2+dK>0\). If \(dK/T\ge1/2\), then \(Y=T/R\le6d^3\). From (4), \(q^{-a}=T/R^2\le7d^4\), so \(q^{3b-2a}\le6^3\cdot7^2d^{17}\), which suffices.

Otherwise \(KU\le2d^2R+2dK/T<3d^2R\). In particular \(K^2(T-dK)\le(KU)^2\) and, with \(H=18d^4\),
\[
 K^2L\le H R^2/T=H q^a.
\tag{5}
\]
Indeed \(TK^2L=(KU)^2+dK^3\), with \(K^2\le18d^4R^2/T\) and \(dK/T<1/2\). Since \(K^2L\ge1\), \(q^{-a}\le H\).

Expanding the square \((KU)^2=(d^2R+L)^2\) gives the integer \(M=(L^2+dK^3)/R>0\). Division of the expanded identity by \(R\) gives \(Y K^2L=d^4R+2d^2L+M\). Put \(Y_0=\gcd(Y,R)\). Then
\[
 Y_0\mid M^2+4d^5K^3,
 \qquad Y\le H Y_0,
\]
using \(M\equiv-2d^2L\pmod{Y_0}\), \(L^2+dK^3\equiv0\pmod{Y_0}\), and \(q^{-a}\le H\).

If \(dK^3\ge R/2\), (5) gives \(q^b\le 2dH^{3/2}q^{a/2}\), hence \(q^{3b-2a}\le8d^3H^5\). If \(dK^3<R/2\), then \(L^2>R/2\). Writing \(S=q^{a-b}\), one gets \(K^4\le2H^2S\) and \(M\le2H^2S\), using \(2H^2S\ge1\). The positive multiple of \(Y_0\) is bounded by \((1+4d^5)(2H^2S)^2\). Therefore \(q^{3b-2a}\le20d^5H^5\). The identity \(3b-2a=26j-7e\) proves (1).

## Application to an internal charge

In a core tree, take an ordinary vertex \(x\) with local charge \(j>0\), and write its path to a terminal \(p\) using the successive shifts \(y=mx-1\), where \(m\) includes the local dyadic multiplier, repeated-prime charge, and every side child. The composition is \(p=A_0x-B_0\) with \(A_0\) the product of those multipliers. Each multiplier is at least two, so \(0\le B_0<A_0\), including the empty path with \(A_0=1,B_0=0\). Since \(x\equiv-1\pmod{q^j}\), the terminal satisfies \(p\equiv-d\pmod{q^j}\) for \(d=A_0+B_0<2A_0\). If \(q^j\ge(8A_0)^6\), (1) implies
\[
 q^{7j-2e}\le112A_0^4,
 \qquad q^{26j-7e}\le20\cdot18^5(2A_0)^{25}.
\]
Thus a large internal charge has a quantitative lower bound on the multiplier product above it. This product accounts for both side subtrees and upward shifts. The argument does not bound the number or depth of those subtrees.

For example, consider \(q=5,e=556,w=34\). Each primitive terminal component has at least four ordinary vertices by the [factor-independent component check](q5-e556-primitive-components.md), and there are at least two such components. The inherited 313 component uses six dyadic units. A charged vertex in a primitive component with a neutral unary path above it therefore has at most \(78-6-4-1=67\) dyadic units above it. In this case \(A_0\le2^{67}\), so \(5^j\ge(8A_0)^6\) if \(j\ge181\). The first inequality would then give \(5^{7j-1112}\le112\cdot2^{268}\), which already fails for \(j=181\). Thus a local charge of 181 or more in this lane must have a charged ancestor or a fork above it.
