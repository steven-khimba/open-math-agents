# Signed 5-adic spacing of balanced divisor products

Let \(D\) be an odd divisor of \(5^e+1\) with \(1<D<5^e+1\). There are two global restrictions on its shifts.

- If \(j=v_5(D+1)>0\), then \(26j\le7e+5\).
- If \(j=v_5(D-1)>0\), then \(26j\le7e+4\), or \(3\mid e\) and the two complementary factors are \(5^{e/3}+1\) and \(5^{2e/3}-5^{e/3}+1\).

For \(e=556\), the exact signed spacing certificate below gives
\[
 \max\{v_5(D-1),v_5(D+1)\}\le144.
\]
This applies to a single primitive terminal or any nonempty product of primitive terminals. It does not require the factorization of \((5^{556}+1)/626\), bounds on the number of terminals, or bounds on ordinary branching.

## Global cap in base 5

Let \(T=5^j\). On the minus-one side write the complementary factors as \(AT-1\) and \(BT-1\), where \(A\) is even and \(B\) is odd. The possibility \(B=1\) would force \(4\mid 5^e+1\), so \(A,B\ge2\). Expansion shows \(2j\le e\) and
\[
 A+B=KT,\qquad AB=5^{e-2j}+K.
\]
The inequality \(AB\ge2(A+B)-4\) shows \(e>3j\) if \(j\ge2\). The case \(j=1\) satisfies the claimed global bound directly.

On the plus-one side write the factors as \(AT+1\) and \(BT+1\), with \(A,B\ge1\). Their product gives \(2j\le e\) and
\[
 A+B=KT,\qquad AB=5^{e-2j}-K.
\]
Because \(A+B\le AB+1\), these identities imply \(3j\le e\).

In either sign the claimed cap is automatic when \(4j\le e\). Otherwise set
\[
 r=e-3j,\qquad X=5^r,\qquad U=\min(A,B).
\]
On the minus-one side, \(X\ge5\). In this range \(K\le(TX+4)/(2T-1)\le2X/3\), hence \(K/T\le2/15\). Also \(KU\le2X+2K/T<2X+1\), so \(KU\le2X\). Define \(L=KU-X\), which satisfies \(TL=U^2+K>0\). Since \(K^2(T-K)\le(KU)^2\),
\[
 K^2L\le (4+8/13)X^2/T < 5X^2/T.
\]

On the plus-one side, the product bound gives \(K\le (TX+1)/(T+1)\le X\) and \(KU<2X\). The same \(L=KU-X\) now satisfies \(TL=U^2-K\). The right side exceeds \(-T\) and is an integral multiple of \(T\). If \(L=0\), then \(K=U^2\) and \(X=U^3\), yielding exactly the asserted cyclotomic factor pair. Otherwise \(L>0\), \(K^2 L<4X^2/T\), and the inequality \(U^2-K\ge T\) gives \(X\ge5\). In both signs \(K\) is prime to five, since \(A\) is prime to five by the exact valuation, \(B\equiv-A\pmod5\), and \(TL=U^2\pm K\).

Put \(a=2r-j\), \(b=j-r\), \(Y=5^b\). The preceding bounds give \(a\ge0\), \(b>0\), and \(K^2L<5\cdot5^a\). Let \(\sigma=1\) on the minus-one side and \(\sigma=-1\) on the plus-one side. The identities
\[
 TK^2L=(X+L)^2+\sigma K^3,\qquad
 XM=L^2+\sigma K^3,\qquad YN=2L+M,\qquad
 K^2L=5^a+N
\]
define integers \(M,N\). For \(\sigma=1\), both are positive. For \(\sigma=-1\), \(M=0\) would make \(L^2=K^3\) and \(5\nmid L\), contrary to \(Y\mid 2L\). If \(N=0\), then \(K=1,L=5^a\) because \(K\) is prime to five, giving \(M=(L^2-1)/X\ge0\), contrary to \(2L+M=0\). Thus \(M,N\ne0\) in both cases.

Reduction gives \(Y\mid M^2+4\sigma K^3\). This multiple is positive on the minus-one side. On the plus-one side, a vanishing multiple would give \(K=c^2\), \(M=2\eta c^3\) for \(\eta=\pm1\), with \(5\nmid c\). Then \(X\mid(L-\eta c^3)(L+\eta c^3)\) and \(Y\mid L+\eta c^3\), so \(X\mid L+\eta c^3\). The latter integer is nonzero. Hence \(X\le L+c^3\). If \(c\ge2\), the bound \(c^4L<4X^2/T\le4X/5\) implies \(L<X/20\) and \(c^3\le(4X/5)^{3/4}\), contradicting that inequality. If \(c=1\), it forces \(X=5,L=4\), which gives \(M=3\) instead of \(M=\pm2\).

On the minus-one side, if \(K^3\ge X/2\), the bound \(K^2L<5\cdot5^a\) gives \(5^b<23\cdot5^{a/2}\), hence \(5^{3b-2a}<12500\). Otherwise \(L^2>X/2\), and with \(S=5^{a-b}\) one has \(K^4\le50S\), \(M\le25S+1/2\le50S\). The nonzero multiple of \(Y\) is therefore at most \(12500 S^2\). This again gives \(5^{3b-2a}\le12500<5^6\), proving \(26j-7e=3b-2a\le5\). This is the base-five version of the [earlier negative-shift argument](core-root-global-charge-cap.md).

On the plus-one side, if \(K^3\ge X/2\), use \(K^2L<4\cdot5^a\) to get \(5^{3b-2a}\le4096\cdot 5^{-a/2}\). For \(a\ge1\) this is below \(5^5\); for \(a=0\), the same bounds give \(b\le1\). Otherwise \(L^2>X/2\) and \(0<M\le16S\), \(K^4\le32S\). The absolute nonzero multiple of \(Y\) is at most \(\max(256S^2,4(32S)^{3/4})\). For \(S\ge1\) this is at most \(256 S^2\), and for \(S\le1/5\) it is below 25, forcing \(a=0,b=1\). In both branches \(26j-7e\le4\).

## Exact base-five check in the exceptional exponent

At \(e=556\), the general bounds leave only \(145\le j\le149\) to exclude for the claimed cap. Keep the notation above and split according to whether \(K^3\ge X/2\).

In the dominant-cube case, bound \(K\) below by \(\lceil(X/2)^{1/3}\rceil\) and above by \(\lfloor\sqrt{5\cdot5^a}\rfloor\). These bounds and \(K^2L<5\cdot5^a\) give upper bounds on \(L\) and \(|M|\). If \(2L+|M|<Y\), then \(N=0\), which is impossible. Otherwise \(|M|\ge Y-2L\), which makes \(K^3\ge X(Y-2L)-L^2\). Apply the resulting stronger lower bound on \(K\) to obtain smaller upper bounds on \(L\) and \(|N|\). The replay verifies that \(|N|^3+L^7<5^a\) whenever it needs this second step. On the other hand, the exact identities give \(5^a\mid N^3-L^7\). Equality would give \(L=u^3,N=u^7\) and \(u^3(K^2-u^4)=5^a\). Hence \(u\) is a power of five. Since \(K\) is prime to five, this forces \(K^2=2\) or \(K^2=1+5^g\) with \(g>0\). The latter is also impossible because the coprime odd integers \(K-1,K+1\) would have product \(5^g\).

In the smaller-cube case, \(L^2>X/2\) and \(K^4<50\cdot5^{a-b}\). Define
\[
 V=K^2L/5^a,\qquad z=1/(K^2Y),\qquad \epsilon=K^3/5^{2a+2b}.
\]
Then \(V=(1+zV)^2+\sigma\epsilon\) and \(0<V<5\). For a degree \(d\) from one to four, take \(P_d(z)\) to be the initial terms through degree \(d\) of \(1+2z+5z^2+14z^3+42z^4\). The residual \(F_d=(1+zP_d)^2-P_d\) has only nonnegative terms and vanishes through degree \(d\). If \(C_d\) is the sum of its coefficients, then
\[
 |V-P_d|\le2(C_d z^{d+1}+\epsilon)
\]
by subtraction of the two equations, since \(1-z(2+z(V+P_d))>1/2\) in the checked range. When \(a\ge db\), the number \(5^aK^{2d}(V-P_d)\) is an integer. The replay covers the entire allowed range of \(K\) by intervals and chooses a degree for which the absolute value of this integer is less than one. If \(\sigma=1\), equality is impossible because the residual and perturbation are positive. If \(\sigma=-1\), equality would require \(F_d=\epsilon\). As \(5\nmid K\) and \(b\) exceeds the valuation of the leading coefficient of \(F_d\), that highest-degree term alone gives \(v_5(F_d)\). Each chosen degree has a different valuation from \(\epsilon\), so equality is again impossible.

Run `python3 results/cyclotomic/check_q5_e556_balanced_precision.py`. [Output](q5-e556-balanced-precision.out)
