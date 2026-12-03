# A \(6/23\) bound on a core seed root's charge

Let \(q\ge7\) be an odd prime. Suppose an odd prime \(p\mid q^e+1\) has \(j=v_q(p+1)>0\). Then
\[
 23j\le6e+150\log_q 10.
\]
There is no restriction on the odd cofactor of \(e\), on the dyadic height, or on the number, sizes, or shapes of the ordinary children of \(p\). The proof uses the elementary factor identities behind the [first charge cap](core-root-global-charge-cap.md) and a real Catalan expansion. It does not need a result on perfect powers or a Diophantine approximation theorem.

## Exact factor identities and positive parameters

Put \(T=q^j\) and \(p=AT-1\), where \(A=(p+1)/T\) is even and positive. If \(e<2j\), then either \(e<j\) and \(p>q^e+1\), or \(j\le e<2j\) and the positive integer \(q^{e-j}+A<p\) is divisible by \(p\). Both are impossible.

The complementary integer is even and is \(-1\pmod T\), so it is \(BT-1\) with \(B\) odd. Here \(B\ne1\) since otherwise \(q-1\mid T-1\mid q^e+1\), while \(q^e+1\equiv2\bmod q-1\). Hence \(A\ge2\) and \(B\ge3\). Multiplying the factors and reducing modulo \(T^2\) gives
\[
 A+B=KT,\qquad AB=q^{e-2j}+K
\]
for a positive odd integer \(K\). The elementary inequality \((A-2)(B-2)\ge0\) gives \(AB\ge2KT-4\). If \(e\le3j\), this would give \((2T-1)K\le T+4<2T-1\), impossible since \(T\ge7\). Thus \(e>3j\).

We can assume \(j>e/4\), since the desired bound is immediate otherwise. Write
\[
 r=e-3j,\qquad X=q^r,\qquad a=2r-j,\qquad b=j-r.
\]
Then \(0<r<j\), \(b>0\), \(r=a+b\), \(j=a+2b\), and \(e=4a+7b\). In particular \(X<T\), and \(AB=TX+K\). Let \(U=\min(A,B)\) and \(L=KU-X\). Substituting \(U(KT-U)=TX+K\) gives
\[
 TL=U^2+K.
\]
Thus \(L\) is a positive integer. Also \((2T-1)K\le TX+4\) gives \(K\le X\le T/q\). Since \(U\le 2AB/(KT)\), the integer \(KU\) is at most \(2X\). Therefore
\[
 K^2(T-K)\le4X^2,\qquad K^2\le5q^a,\qquad
 0<L\le \frac{5q^a}{K^2}.
\]
For the last inequality, use \(K^3\le4X^2 K/(T-K)\le2X^2/3\) and \(L=(U^2+K)/T\). The positivity of \(L\) shows \(a\ge0\), since \(a<0\) would give \(L\le5/q<1\).

Multiplying \(TL=U^2+K\) by \(K^2\) gives \(TK^2L=(X+L)^2+K^3\). Thus
\[
 M=\frac{L^2+K^3}{X}
\]
is a positive integer, and since \(X=q^{a+b}\), reducing the divided identity modulo \(q^b\) gives another positive integer
\[
 N=\frac{2L+M}{q^b}.
\]
The three exact relations are
\[
 K^2L=q^a+N,\qquad q^bN=2L+M,\qquad q^{a+b}M=L^2+K^3. \tag{1}
\]

## When \(K^3\) accounts for half the numerator of \(M\)

If \(K^3\ge X/2\), then \(L\le8q^{(a-2b)/3}\), so \(q^{a-2b}\ge1/8^3\). Also
\[
 M\le 64q^{-(a+7b)/3}+12q^{(a-2b)/2}.
\]
Because \(N\ge1\), we have \(q^b\le2L+M\). The preceding lower bound on \(q^{a-2b}\) makes \(2L+M\le1600q^{(a-2b)/2}\). Consequently \(a\ge4b-2\log_q1600\), which is stronger than needed.

## The fourth comparison when \(L^2\) accounts for half

Otherwise \(L^2\ge X/2\), since \(L^2+K^3=MX\) and \(M\ge1\). The bound on \(L\) gives
\[
 K^4\le50q^{a-b}. \tag{2}
\]
In particular \(q^{b-a}\le50\).

Eliminate \(N,M\) from (1), and write
\[
 Z=\frac{K^2L}{q^a},\qquad z=\frac1{K^2q^b},\qquad
 \epsilon=\frac{K^3}{q^{2a+2b}} .
\]
Then
\[
 Z=(1+zZ)^2+\epsilon,\qquad 0<Z\le5,\qquad 0<z\le\frac17 .
\]
For \(n=2,3,4\), take the truncations
\[
 P_2=1+2z,\qquad P_3=P_2+5z^2,\qquad P_4=P_3+14z^3 .
\]
The remainder \((1+zP_n)^2-P_n\) has positive coefficients beginning in degree \(n\), and is at most \(529z^n\) for \(0<z\le1\). Indeed \(P_n(1)\le22\), so the coefficient sum of the positive remainder is at most \(23^2\). Also \(P_n\le5\) for \(z\le1/7\). Subtracting the exact equation for \(Z\) and using these bounds gives
\[
 0<Z-P_n
 =\frac{(1+zP_n)^2-P_n+\epsilon}{1-z(2+z(Z+P_n))}
 \le 1058 z^n+2\epsilon,
\]
since \(z(2+z(Z+P_n))\le24/49<1/2\).

Let \(c_0,c_1,c_2,c_3=1,2,5,14\). Multiplying by \(q^a/K^2\) gives a positive difference between the integer \(L\) and the rational
\[
 \sum_{i=0}^{n-1}\frac{c_iq^{a-ib}}{K^{2i+2}}.
\]
After clearing its denominator, positivity and integrality imply
\[
 q^{-\max(0,(n-1)b-a)}
 \le 1058q^{a-nb}/K^2+2K^{2n+1}q^{-a-2b}. \tag{3}
\]
This is an exact necessary inequality for each of the three orders.

For completeness, use (2), \(K\ge1\), and \(q^{b-a}\le50\). At \(n=2\), either the first term of (3) is at least \(1/100\), or the second is and is at most \(2\cdot50^{5/4}q^{(a-13b)/4}\). These alternatives bound \(q^{2b-a}\) by \(105800\) or \((200\cdot50^{5/4})^4\), respectively, both below \(10^{18}\). The same argument for \(n=3\), with left side at least \(10^{-18}\) and second term at most \(2\cdot50^{7/4}q^{(3a-15b)/4}\), gives \(q^{3b-a}\le10^{30}\).

## A second divisibility at the fourth comparison

Put \(F=q^{\max(0,3b-a)}\le10^{30}\). At order 4 the remainder
\[
 R_4=K^8 L-K^6q^a-2K^4q^{a-b}-5K^2q^{a-2b}-14q^{a-3b}
\]
is positive, and \(F R_4\) is a positive integer. Moreover \(F(R_4+14q^{a-3b})\) is a positive integer divisible by \(K^2\), by the displayed formula. The two lower bounds give
\[
 \begin{split}
 \frac1F&\le 1058q^{a-4b}/K^2+2K^9q^{-a-2b},\\
 \frac1F&\le 1058q^{a-4b}/K^4+2K^7q^{-a-2b}
                   +14q^{a-3b}/K^2.
 \end{split}
\]
If \(q^{4b-a}\le2116\cdot10^{30}\), then \(4b-a\le34\log_q10\). Otherwise the first inequality gives \(K^9\ge q^{a+2b}/(4F)\). In the second inequality the first term is at most \(1/(2F)\). For the second term use (2) and \(a<4b\), giving
\[
 2K^7q^{-a-2b}\le2\cdot 50^{7/4}q^{-3b/4}.
\]
The lower bound on \(K^9\) makes its last term at most
\[
 14(4F)^{2/9}q^{(7a-31b)/9}
 \le14(4\cdot10^{30})^{2/9}q^{-b/3}.
\]
If \(q^b\ge10^{120}\), the sum of these two bounds is less than \(1/(2\cdot10^{30})\), contradicting the second inequality. Thus \(b<120\log_q10\). The previous inequality \(q^{3b-a}\le10^{30}\) then gives \(4b-a\le150\log_q10\), covering this last case. The branch \(K^3\ge X/2\) was already stronger. Since \(23j-6e=4b-a\), this proves the bound.

## Using the inequality as a finite search cut

A DFS that already knows \(q,e\) can reject a proposed root charge \(j\) whenever \(q^{\max(0,23j-6e)}>10^{150}\). This applies to an ordinary root supplied by the core seed \(q^e+1\), not to a non-root supplier or a binary seed root.

For tighter pruning, the exact tests do not need the additive constant. In the range \(e/4<j<e/3\), compute \(T,X,a,b\) and reject \(a<0\). Put
\[
 K_0=\left\lfloor\frac{TX+4}{2T-1}\right\rfloor,\qquad
 K_{\max}=\min\!\left(K_0,\left\lfloor\sqrt{\frac{4X^2}{T-K_0}}\right\rfloor\right).
\]
In the first branch require \(K\ge\lceil(X/2)^{1/3}\rceil\). Bound \(L,M\) above from (1) and test \(q^b\le2L+M\). In the second branch use \(K^4\le50q^{a-b}\) to bound \(K\) above and test all three inequalities (3), taking \(K\ge1\) in the first term and the upper bound in the second. Reject \(j\) if both branches fail. If \(K_{\max}\) is small, checking odd \(K\) directly via the discriminant of \(x^2-KTx+(TX+K)\) can give a complete finite exclusion without factoring the seed.

The [exact replay](check_core_root_charge_screen.py) adds the fifth spacing comparison and the \(K^3\)-branch divisibility used in the sharper [root precision bound](core-root-global-charge-precision.md). It also uses the following core-specific congruence when \(q\equiv1\bmod4\) and \(e\) is even. A charged root \(p\) is \(1\bmod2^{s+2}\), and its complement in \(q^e+1\) is \(2\bmod2^{s+2}\). Thus \(AT\equiv2\), \(BT\equiv3\), and
\[
 K T^2\equiv5\pmod{2^{s+2}}.
\]
At \(q=17\), the largest charges left by this screen are 133 for \(e=512\) and 266 for \(e=1024\). In R1 they are respectively 132 and 266, because ordinary 3 is supplied outside the core and every ordinary child of the root is \(1\bmod3\). A root shift has valuation 1 and \(q\equiv2\bmod3\), so its charge must be even. These maxima refer to screening survivors. The replay does not assert a prime root for any surviving charge.
