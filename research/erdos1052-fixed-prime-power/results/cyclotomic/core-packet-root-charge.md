# Core root charge bounds for arbitrary descendants

Suppose \(q\) is the repeated odd prime. Let an ordinary odd prime \(p\) divide \(q^n+1\) and have shift
\[
 p+1=2q^j D,
\]
where \(j>0\) and \(D\) is the product of its ordinary children. No bound on their number or the descendant depth is needed. The exponent \(n\) can be the full core exponent or the smaller exponent of an inherited core packet. Then
\[
 \boxed{\ j+\gcd(n,j)<n\ }
\]
except for \((q,n,j,p)=(3,2,1,5)\). The [Lean proof](CorePacketRootCharge.lean) checks this full inequality and exception.

Write \(g=\gcd(n,j)\), \(E=n/g\), \(J=j/g\), \(H=q^g\), and \(x=2D\). The congruences \(H^E\equiv-1\) and \(xH^J\equiv1\pmod p\) give
\[
 p\mid x^E-(-1)^J.
\]
This is the [signed multiplier congruence checked in Lean](CoreSeedRootCongruence.lean). Since \(x\ge2\) and \(p=xH^J-1\), we obtain \(H^J\le x^{E-1}+1\).

If \(E=1\), this inequality gives \(H^J\le2\), impossible. If \(E\ge3\) and \(J\ge E-1\), it gives \(x^{E-1}\ge H^{E-1}-1>(H-1)^{E-1}\). Thus \(x\ge H+1\), since \(x\) is even and \(H\) odd. Consequently \(p\ge(H+1)H^{E-1}-1>q^n\), contrary to its seed divisibility. For \(E=2\) and \(J\ge1\), the inequality gives \(x\ge H-1\), so \(p\ge H(H-1)-1>(H^2+1)/2\) if \(H>3\). This is impossible for an odd divisor of \(q^n+1=H^2+1\). If \(H=3\), then \(q=3,n=2,p=5\), and the shift implies \(j=1\). This proves the bound.

For instance \(j=n/2,\,3n/4,\,7n/8\) are ruled out whenever integral and outside the exception. More generally, if the root's packet product is \(P\) and \(E>1\), then
\[
 (q^j-1)(q^j)^{E-1}\le(P+1)^{E-1}.
\]
Indeed \(x\le(P+1)/q^j\). A useful real inequality follows by multiplying over the charged roots of a common packet associated to exponent \(n\):
\[
 \sum_i j_i\frac{n}{n-\gcd(n,j_i)}
 \le\log_q(2P)+\frac{2}{(q-1)\log q}.
\]
Here the ordinary gain of all vertices in a witness is less than 2. In fact \(p_i+1\ge q^{j_i}(q^{j_i}-1)^{1/(E_i-1)}\) with \(E_i=n/\gcd(n,j_i)\), and \(\prod_i(p_i+1)\le 2P\). The error from replacing \(q^{j_i}-1\) by \(q^{j_i}\) in the logarithms is at most
\[
 \sum_i\frac{-\log(1-q^{-j_i})}{E_i-1}
 \le\frac{2}{(q-1)n}\sum_i j_i\le\frac{2}{q-1},
\]
using \(E_i\ge2\), \(\gcd(n,j_i)\le j_i\), and \(q^{\sum_i j_i}\le\prod_i p_i\le q^n\).

## Exact packet products at both primes

Write the full even exponent as \(e=2^s m\), with \(s\ge1\) and \(m\) odd. Set \(h=\max(v_2(q-1),v_2(q+1))\) and \(X=q^{2^s}\). For each \(d\mid m\), define the odd packet product
\[
 P_1=(X+1)/2,\qquad P_d=\Phi_{2d}(X)\quad(d>1).
\]
The odd core seed is \(\prod_{d\mid m}P_d\). Supplier uniqueness makes this seed squarefree and the packets pairwise coprime. Every root in packet \(d\) divides \(q^{2^s d}+1\), so its charge bound above uses \(n=2^s d\). For all packets
\[
 v_2(P_d-1)=s+h-1+v_2(\varphi(d)).
\]
For \(d>1\), writing \(d_0=d/\operatorname{rad}(d)\), one also has
\[
 P_d\equiv1+\mu(\operatorname{rad}(d))q^{2^s d_0}\pmod{q^{2^{s+1}d_0}},\qquad
 v_q(P_d-1)=2^s d_0.
\]
The second formula follows directly from \(P_d=\prod_{t\mid d}(1+X^t)^{\mu(d/t)}\): the smallest \(t\) with nonzero exponent is \(d_0\), and every other such \(t\) exceeds \(2d_0\).

For the dyadic formula, put \(L=\log X\) in \(\mathbb Q_2\). Since \(v_2(X-1)=s+h\ge3\), also \(v_2(L)=s+h\). For \(d>1\), log the Möbius product after replacing each factor \(1+X^t\) by \((1+X^t)/2\), which leaves the product unchanged. In the formal series
\[
 \log((1+\exp z)/2)=z/2+\sum_{k\ge2}a_kz^k
\]
one has \(v_2(a_k)\ge-2k+1\). Indeed, expansion of \(\log(1+(\exp z-1)/2)\) writes the coefficient as a sum over \(1\le j\le k\) with terms \((-1)^{j-1}(j-1)!S(k,j)/(2^j k!)\), where \(S(k,j)\) are integer Stirling numbers of the second kind. At every \(z=tL\) the series converges and equals the dyadic logarithm. Möbius summation replaces \(t^k\) by the Jordan totient \(J_k(d)=\prod_{\ell^r\parallel d}\ell^{k(r-1)}(\ell^k-1)\). Each is divisible by \(2^{v_2(\varphi(d))}\), and \(J_1(d)=\varphi(d)\). The leading term \(L\varphi(d)/2\) has the claimed valuation. All higher terms have valuation at least \(k(s+h-2)+1+v_2(\varphi(d))\), strictly greater. Since \(P_d\in1+4\mathbb Z_2\), its logarithm has the same valuation as \(P_d-1\). For \(d=1\) use \(P_1-1=(X-1)/2\).

For a fixed packet write \(p=1+2x_p\) for each root, with \(2^s\mid x_p\). Let \(W=\prod_p(p+1)/2=q^{J_{\rm root}}\prod_p D_p\) be the total normalized immediate shift product. This includes all ordinary child values, regardless of what's below them. Expanding elementary symmetric polynomials gives
\[
 W-(P_d+1)/2=\sum_{r\ge2}(1-2^{r-1})e_r((x_p)_p),
 \qquad W\equiv(P_d+1)/2\pmod{2^{2s}}.
\]
Thus if \(s+h-2+v_2(\varphi(d))<2s\), the left side \(W-1\) has exactly that valuation. If \(v_2(P_d-1)>2s+1\), the bit of \(W-1\) at position \(2s\) is \(\binom r2\bmod2\), with \(r\) the number of roots with \(v_2(p-1)=s+1\). These congruences apply also to the full packet union by taking \(P=(q^e+1)/2\).

If every root of a packet \(d>1\) is charged, their number is even because \(P_d\equiv1\pmod q\). Put \(a=\min_p j_p\). Then
\[
 P_d-1\equiv-2q^a\sum_{j_p=a}D_p\pmod{q^{a+1}}.
\]
It follows that \(a\le 2^s d_0\). If \(a<2^s d_0\), at least two roots at the minimum charge must cancel via their normalized ordinary child products modulo \(q\). In particular a unique minimum charge must equal \(2^s d_0\). The packet \(d=1\) cannot have every root charged when \(q\ne3\), because its normalized product is \(1/2\bmod q\) whereas the product of charged roots would be \(\pm1\).

## Reciprocity and charged leaves for \(q\equiv3\pmod4\)

Every even-core root satisfies \(p\equiv1\bmod4\). Quadratic reciprocity gives \((q/p)=(p/q)\). Since the dyadic valuation of the order of \(q\) modulo \(p\) is \(s+1\), \((q/p)=-1\) is equivalent to \(v_2(p-1)=s+1\). When \(q\equiv3\bmod4\), every charged root is in this case, since \(p\equiv-1\bmod q\). Its exact direct-child product therefore satisfies \(v_2(q^jD-1)=s\). This complements the [extra-bit result for \(q\equiv1\bmod4\)](core-seed-leaf-congruence.md).

For a charged leaf \(D=1\), write \(h=v_2(q+1)\). If \(s=1\), \(j\) is odd. There are no such leaves for \(2\le s\le h\). If \(s>h\), the exact dyadic valuation of \(q^j-1\) gives \(j=2^{s-h}J\) with \(J\) odd, and the same signed multiplier congruence gives
\[
 p=2q^j-1\mid 2^{2^h m}+1.
\]
Thus the large-height charged-leaf obstruction extends to all the remaining odd-prime residue classes. The smallest odd \(m\) consistent with this necessary condition grows at least as a constant times \(2^s\), for fixed \(q\).

At representative heights, one can also remove successive odd multipliers \(J=1,3,5,\dots\) by proper divisors. Each listed divisor is checked directly by \(2q^{2^{s-h}J}\equiv1\) modulo that divisor. The resulting cut uses \(2q^{j_{\min}}-1>2^{2^h m}+1\).

| \(q\) | \(s\) | Proper divisors in increasing \(J\) order | \(j_{\min}\) after these exclusions | Largest odd \(m\) excluded |
|---:|---:|---|---:|---:|
| 11 | 6 | 7, 89, 7583, 7, 23 | 176 | 151 |
| 11 | 13 | 991, 71, 7 | 14336 | 12397 |
| 19 | 10 | 89, 107897, 7, 631, 23, 7 | 3328 | 3533 |
| 19 | 11 | 7, 47, 233, 7, 263, 383, 7, 4871 | 8704 | 9243 |
| 23 | 6 | 7, 47, 53831, 7, 4871, 31, 7 | 120 | 67 |
| 23 | 11 | 89, 31, 7, 73 | 2304 | 1301 |
