# Fermat root mass and disjoint Mersenne leaves

Fix an odd prime power core \(3^e\). Suppose a unitary-perfect witness has binary exponent \(a=2^t\) and \(t\ge2\). Put \(E=2^t\). The binary seed \(F_t=2^E+1\) is prime to 3, and its ordinary prime roots are distinct in a witness. Their product is \(F_t\), so their logarithmic mass is
\[
 \sum_{r\mid F_t}\log_2 r=\log_2 F_t=E+o(1).
\]
Distinct roots have disjoint ordinary descendant trees by uniqueness of suppliers.

Fix an integer \(Y\ge5\). A high fork has at least two ordinary children greater than \(Y\). For any real \(R>Y\), write \(K=\log_2(R+1)\). Let \(N_R\) count the Fermat roots at most \(R\), and let \(H_R\) count the roots at most \(R\) whose components contain a high fork. Write \(\pi(K)\) for the number of primes at most \(K\), and \(\pi(K;4,1)\) for those congruent to 1 modulo 4. Then
\[
 \begin{split}
 N_R+H_R &\le \pi(K)+e,\\
 N_R-H_R &\le \pi(K;4,1)+\pi(Y)+e.
 \end{split}
\]

## Why the two leaf bounds hold

A binary-side leaf \(p\) has \(p+1=2^b3^j\). There are at most \(e\) leaves with \(j>0\). Otherwise \(p=2^b-1\) is a Mersenne prime and \(b\) is prime, since a proper divisor of \(b>1\) gives a proper divisor of \(2^b-1\). If its root is at most \(R\), then \(p\le R\) and \(b\le K\). Distinct ordinary primes give distinct Mersenne exponents. Every rooted component has a leaf, and every component with a fork has at least two. This proves the first inequality.

For the second inequality, discard components containing any ordinary vertex at most \(Y\), or any vertex with a positive 3-charge. There are at most \(\pi(Y)+e\) such components. Each remaining component without a high fork is a pure uncharged chain, since every vertex and ordinary child in it exceeds \(Y\). Write the upward recurrence as \(p'=2^g p-1\). All its primes are \(1\pmod3\), so \(g\) is odd.

Its Mersenne leaf exponent \(b\) cannot be \(3\pmod4\). Such a leaf starts at \(p\equiv2\pmod5\). An upward step from residue 2 either gives a multiple of 5 or reaches residue 3 at a gap \(1\pmod4\). The former is impossible since all vertices exceed 5. From residue 3 only gaps \(3\pmod4\) are possible and they stay at residue 3. From the second step onward the primes are therefore \(7\pmod8\). The leaf is also \(7\pmod8\), and the first parent is \(7\pmod8\) if its gap is at least 3. If its gap is 1, the first parent is \(2^{b+1}-3\equiv5\pmod8\). No vertex on this chain can be the Fermat root, whose order condition gives \(r\equiv1\pmod{2^{t+2}}\). Thus each nondiscarded fork-free component uses a distinct Mersenne exponent \(b\equiv1\pmod4\). This proves the second inequality.

The same counting inequalities hold if \(\pi\) is replaced by the corresponding count of exponents that actually give Mersenne primes.

## A large root or many disjoint high fork components

The logarithmic mass from roots at most \(R\) is at most
\[
 K\min\{\pi(K)+e-H_R,\ \pi(K;4,1)+\pi(Y)+e+H_R\}.
\]
In particular it is at most
\[
 \frac K2\bigl(\pi(K)+\pi(K;4,1)+\pi(Y)+2e\bigr).
\]
The prime number theorem in arithmetic progressions gives \(\pi(K)\sim K/\log K\) and \(\pi(K;4,1)\sim K/(2\log K)\), with natural logarithms. For \(K=\alpha\sqrt{E\log E}\) and fixed \(\alpha>0\), this bounds the truncated mass by \((3\alpha^2/2+o(1))E\). In particular all roots below \(2^{o(\sqrt{E\log E})}\) contribute \(o(E)\) logarithmic mass, and
\[
 \max_{r\mid F_t}\log_2(r+1)
 \ \ge\ \bigl(\sqrt{2/3}-o(1)\bigr)\sqrt{E\log E}.
\]

A stronger dichotomy follows from keeping \(H_R\). Suppose all roots are at most \(R\) with \(K=\alpha\sqrt{E\log E}\) for fixed \(\alpha<1\). The second inequality and \(N_R\ge E/K\) give
\[
 H_R\ \ge\ \bigl(\alpha^{-1}-\alpha-o(1)\bigr)\sqrt{E/\log E}.
\]
Each counted root gives a high fork in a different ordinary component. Thus in any family with \(o(\sqrt{E/\log E})\) high-fork components, in particular with only a bounded number, the stronger lower bound on the largest root is
\[
 \max_{r\mid F_t}\log_2(r+1)
 \ \ge\ (1-o(1))\sqrt{E\log E}.
\]
These assertions do not bound root sizes above or force a root of size \(2^{cE}\) for a fixed \(c>0\).

## The complementary roots cannot have negligible product at every leaf cutoff

Take a nonempty collection \(G\) of pure uncharged rooted chains, all with Mersenne leaf exponent at least an integer \(L\ge4\), and assume \(L\le E\). Put \(P_G=\prod_{r\in G}r\) and \(P_{\mathrm{rest}}=F_t/P_G\). The complement contains the positively charged components. There is at least one such component because \(F_t\equiv2\pmod3\), so some seed root is charged. Thus \(P_{\mathrm{rest}}>1\).

Pure telescoping gives \(P_G=2^S/\rho_G\) with \(S\) an integer and \(\rho_G\) the gain of the selected chains. Since a chain from \(2^k-1\) has reciprocal sum at most \(2/(2^k-2)\), distinct leaves give
\[
 0<\log\rho_G\le\sum_{k\ge L}\frac{2}{2^k-2}<5\cdot2^{-L}.
\]
Putting \(D=E-S\), it follows that
\[
 P_{\mathrm{rest}}=2^D\rho_G(1+2^{-E}),\qquad
 0<P_{\mathrm{rest}}-2^D<12\cdot2^{D-L}.
\]
Here the last bound uses \(e^x-1\le2x\) on \(0\le x\le5/16\). Also \(\rho_G(1+2^{-E})<2\).

Since each remaining Fermat root is \(1\bmod2^{t+2}\) and at least \(2^{t+2}+1\), we have \(D\ge t+2\) and \(P_{\mathrm{rest}}-2^D\equiv1\pmod{2^{t+2}}\). This difference cannot be 1. Indeed \(2^D+1\mid2^E+1\) would force \(D\mid E\) and \(E/D\) odd, as seen by writing \(E=qD+r\), \(0\le r<D\), and reducing \(2^E+1\) modulo \(2^D+1\). As \(E\) is a power of 2, this would give \(D=E\), in conflict with \(P_G>1\). Consequently
\[
 P_{\mathrm{rest}}-2^D\ge2^{t+2}+1,\qquad
 \log_2 P_{\mathrm{rest}}>L+t+2-\log_2 12.
\]
This bound applies to the complement of any such cut, regardless of the number of roots in either part.

There is also a second lower bound on that gap. Write \(C=P_{\mathrm{rest}}-2^D>1\), \(m=\lceil E/D\rceil\), and \(v=mD-E\), so \(0\le v<D\). Modulo \(P_{\mathrm{rest}}\) we have
\[
 (-C)^m=2^{mD}=-2^v.
\]
Thus \(P_{\mathrm{rest}}\mid(-C)^m+2^v\). This integer is nonzero, since \(C\) is odd and greater than 1. If \(C^m\le2^{D-1}\), its absolute value would be at most \(2^D<P_{\mathrm{rest}}\). Hence
\[
 \log_2 C>\frac{D-1}{\lceil E/D\rceil},\qquad
 L<D+\log_2 12-
       \max\!\left(t+2,\frac{D-1}{\lceil E/D\rceil}\right).
\]

## Three coefficient comparisons bound very large pure leaves

In the same split, write \(P_G=2^S-A\) and \(P_{\mathrm{rest}}=2^D+C\), with \(A,C>0\), \(S+D=E\), and \(C>1\) as proved above. The gain estimates give \(A<5\cdot2^{S-L}\) and \(C<12\cdot2^{D-L}\). The product identity is
\[
 2^S C-2^D A-AC=1.
\]
Put \(X=\max(S,D)\), \(Z=\min(S,D)\), and \(J=(AC+1)/2^Z\). This is a positive integer and \(J<120\cdot2^{X-2L}\). Hence \(X\ge2L-O(1)\). If \(S=D\), this already gives \(E\ge4L-O(1)\).

For unequal \(S,D\), put \(\delta=X-Z>0\). The identity gives \(A+J=2^\delta C\) if \(S>D\) and \(C-J=2^\delta A\) if \(D>S\). Substitute these into \(AC+1=2^Z J\). If \(\delta\ge Z\), the resulting equation shows \(2^Z\) divides \(JC-1\) in the first case and \(JA+1\) in the second. Both expressions are nonzero and of size \(O(1+2^{E-3L})\). Thus \(X\ge3L-O(1)\). Also \(S\ge L\) since it includes a Mersenne leaf exponent, and \(D\ge L-O(1)\) by the preceding complement bound. Hence \(E\ge4L-O(1)\) in this case.

Now take \(\eta=Z-\delta=2Z-X>0\). If \(S>D\), the substitution instead gives
\[
 K=\frac{JC-1}{2^\delta}>0,\qquad
 C^2-K=2^\eta J .
\]
This defines a positive integer \(K<1440\cdot2^{2D-3L}\), so \(D\ge3L/2-O(1)\). If \(D>S\), the corresponding equations are
\[
 K=\frac{JA+1}{2^\delta}>0,\qquad
 A^2+K=2^\eta J .
\]
In this case \(K<1200\cdot2^{2S-3L}\), so \(S\ge3L/2-O(1)\). Thus in either case \(Z\ge3L/2-O(1)\).

It remains to consider \(E<4L\). In the case \(S>D\), eliminate \(C\) by multiplying its squared identity by \(J^2\) and using \(JC=2^\delta K+1\). In the other case, use \(JA=2^\delta K-1\) in the squared identity for \(A\). This gives, respectively,
\[
 \begin{split}
 2^{\min(2\delta,\eta)}&\mid 1+(2^{\delta+1}-J^2)K,\\
 2^{\min(2\delta,\eta)}&\mid 1+(J^2-2^{\delta+1})K.
 \end{split}
\]
The right sides are nonzero. A zero in the first case would force \(K=1\) and \((J-1)(J+1)=2^{\delta+1}\). The only consecutive even powers of 2 differing by 2 are 2 and 4, so \(J=3,\delta=2\), incompatible with the integer \(C=(2^\delta K+1)/J\). A zero in the second case would force \(K=1\) and \(J^2+1=2^{\delta+1}\). An even \(J\) violates parity, and an odd \(J\) violates the congruence modulo 8 when \(\delta+1\ge3\), with the case \(\delta=1\) immediate.

The bounds on \(K,J\) make the two right sides \(O(1+2^{E-3L}+2^{2E-7L})=O(2^{E-3L})\) in this range. Therefore \(\min(2\delta,\eta)\le E-3L+O(1)\). If the minimum is \(2\delta\), then \(3Z\ge X+3L-O(1)\), and \(X\ge2L-O(1)\) gives \(E\ge11L/3-O(1)\). If the minimum is \(\eta\), then \(2X\ge Z+3L-O(1)\), and \(Z\ge3L/2-O(1)\) gives \(E\ge15L/4-O(1)\). In all cases,
\[
 L\le 3E/11+O(1).
\]
In particular, applying this to a single pure uncharged rooted chain bounds its Mersenne leaf exponent by \(3E/11+O(1)\).
