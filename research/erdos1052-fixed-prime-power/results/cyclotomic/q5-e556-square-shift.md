# The square shift at a seed divisor

Let \(q\ge5\) be an odd prime, let \(e>0\) be even, and let \(p>0\) divide \(q^e+1\). Then
\[
 12v_q(p^2+1)\le7e+5.
\tag{1}
\]
For \(q=5,e=556\), the exact interval certificate below improves (1) to \(v_5(p^2+1)\le300\). This controls the possible proximity to the non-real fourth roots of unity modulo powers of 5, in addition to the [real signed-shift bounds](q5-e556-balanced-precision.md). It does not require the factorization of the primitive seed.

## Complementary factor identities

Write \(j=v_q(p^2+1)\). If \(j\ge e\), the complementary factor also has square congruent to minus one modulo \(q^e\), because the product is one modulo \(q^e\). The smaller factor has square plus one at most \(q^e+2\), so its square plus one would equal \(q^e\). This is impossible for even \(e>0\), since \(q^e\) is itself a square greater than one. Thus \(j<e\), and the complementary factor has the same valuation \(j\). Interchange the factors if necessary, writing \(p\le C\) and \(pC=q^e+1\).

The bound is automatic when \(2j\le e\). Otherwise set
\[
 T=q^j,\quad R=q^{e-j},\quad L=(p^2+1)/T,\quad K=(p+C)/T.
\]
The sum defining \(K\) is a multiple of \(T\) since \(C\equiv p^{-1}\equiv-p\pmod T\). Both \(K,L\) are positive integers and
\[
 Kp=R+L,\qquad TK^2L=(R+L)^2+K^2.
\]
Since \(p^2\le pC\), \(Kp\le2R+2/T<2R+1\), so \(Kp\le2R\). Also \(p^2\ge T-1\), hence
\[
 K^2L\le \frac{4R^2}{T}\left(1+\frac{1}{T-1}\right)<5R^2/T.
\]
Here \(T\ge q^2\) since \(2j>e\) and \(e\) is even. Put \(a=2e-3j\), \(b=2j-e\), and \(Y=q^b\). Positivity gives \(a\ge0\), since \(K^2L<5q^a\) and \(q\ge5\). In particular \(Y\mid R\). The identity for \(TK^2L\) gives a positive integer \(M=(L^2+K^2)/R\) and
\[
 YK^2L=R+2L+M,
 \qquad Y\mid M^2+4K^2.
\]

If \(K^2\ge R/2\), then \(R\le10q^a\), giving \(Y\le10\) and \(3b-2a\le3\). Otherwise \(L^2>R/2\). For \(S=q^{a-b}\) this gives \(K^4\le50S\), \(M\le25S+1/2\le50S\). Since \(50S\ge1\), the positive multiple \(M^2+4K^2\) of \(Y\) is at most \(12500 S^2\). Hence \(q^{3b-2a}\le12500<5^6\), and \(3b-2a=12j-7e\) gives (1).

## Exact interval certificate at 556

By (1), the remaining valuations to exclude are \(301\le j\le324\). For each, the large-\(K^2\) case is impossible since \(Y>10\). In the other case put
\[
 V=K^2L/5^a,\qquad z=1/(K^2Y),\qquad \epsilon=K^2/5^{2a+2b}.
\]
Then \(0<V<5\) and \(V=(1+zV)^2+\epsilon\). For a degree \(d\le\lfloor a/b\rfloor\), let \(P_d\) be the truncation of the Catalan solution \(V=(1+zV)^2\). Its coefficients begin \(1,2,5,14,42\). The residual \(F_d=(1+zP_d)^2-P_d\) has only nonnegative terms and vanishes through degree \(d\). Compute a coefficient bound \(C_d\) for \(F_d/z^{d+1}\) at \(z=1/25\), which bounds its value throughout the applicable \(z\) range. Subtraction gives
\[
 0<V-P_d\le2(C_d z^{d+1}+\epsilon),
\]
since \(1-z(2+z(V+P_d))>1/2\) and the residual and perturbation are positive. As \(a\ge db\), the quantity \(5^aK^{2d}(V-P_d)\) is a positive integer. An interval \([K_0,K_1]\) is therefore impossible whenever a degree satisfies the exact bound
\[
 2\left(C_d\frac{5^{a-(d+1)b}}{K_0^2}
       +\frac{K_1^{2d+2}}{5^{a+2b}}\right)<1.
\]
The replay covers the full range \(1\le K\le\lfloor(50\cdot5^{a-b})^{1/4}\rfloor\) by these intervals, except for two singleton cases \(j=309,K=1,2\). The defining identity for \(L\) is then the quadratic \(L^2+(2R-TK^2)L+R^2+K^2=0\), whose discriminant is not an integer square. This exhausts the indicated valuations in 1,516 intervals and two singleton checks.

Run `python3 results/cyclotomic/check_q5_e556_square_shift.py`. [Output](q5-e556-square-shift.out)
