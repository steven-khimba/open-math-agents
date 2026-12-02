# Three residual rows: two repeated bases are impossible

Assume the [compressed residual closure](erdos1052-compressed-suppliers.md) for a unitary perfect number. Let the three distinct odd residual bases be \(p,r,q\), with repeated rows \(p^e,r^f\) and simple row \(q\). Relabel so that \(p^e\) supplies \(q\). The [repeated-supplier exclusion](erdos1052-k3-repeated-supplier-exclusion.md) forces \(q\) to have dyadic cost one. Its sole incoming copy is saturated. The exact equations are therefore

\[
 p^e+1=2^\alpha q r^u,\qquad
 q+1=2p^a r^b,\qquad
 r^f+1=2^\beta p^v,\qquad v>0.                    \tag{1}
\]

The strict inequality \(v>0\) holds because a repeated odd prime power cannot have a successor which is a power of two. Incoming capacities give \(a+v\le e\) and \(u+b\le f\). With binary transfer \(D\), the exact residual abundance is

\[
 D=p^{e-a-v}r^{f-b-u},\qquad
 1<\frac{2^{\alpha+\beta+1}}{D}<2.                \tag{2}
\]

## Mutual supply

If \(u>0\), the two repeated rows supply each other's bases. By the [reciprocity argument](erdos1052-k3-all-repeated-exclusion.md), a reciprocal pair cannot contain a row of dyadic cost at least two. Therefore all three costs are one and \(D\) is 5 or 7. Transfer 7 is [excluded at every residual width](erdos1052-prime-transfer-exact.md). Transfer 5 would require residual abundance \(8/5\), whereas \(q\ge5\) and the repeated rows are at least 9 and 25 in increasing order, giving at most \((6/5)(10/9)(26/25)<8/5\).

## Non-mutual supply

Assume \(u=0\). Bang–Zsigmondy at exponent \(2f\) gives \(\operatorname{ord}_p(r)=2f\) as \(p\) is the only possible odd divisor of \(r^f+1\). If \(f\) is odd, the [singleton odd-support argument](erdos1052-k3-all-repeated-exclusion.md) gives \(r=2^\beta-1\). If \(f\) is even then \(\beta=1\).

If \(e\) were odd, factorising \(p^e+1\) in (1) would give \(p+1=2^\alpha\) and \(q=(p^e+1)/(p+1)\equiv1\pmod p\). Then \(a=0\) and \(r^b\equiv1\pmod p\). Since \(q>1\) we have \(0<b\le f\), contradicting the order \(2f\). Thus \(e\) is even, \(\alpha=1\), and \(e\) is a power of two. Indeed an odd factor of \(e\) greater than one would give a plus factorisation with two nontrivial odd factors in \(p^e+1=2q\).

For \(p\ne3\), equation (1) gives \(a=0\) and \(p^e+3=4r^b\), with \(b\ge1\). Reducing this last equation modulo 3 gives \(r\ne3\). Put \(A=e-v\) and \(B=f-b\).

- If \(A=0\), substitution in \(r^f+1=2^\beta p^e\) gives \(r^b\mid3\cdot2^\beta+1\). For odd \(f\) this would give \(r\mid3(r+1)+1\), impossible. For even \(f\) it gives \(r^b\mid7\), so \(r=7,b=1,p^e=25\). Then \(r^f+1=50\) gives \(f=2\) and \(D=7\).
- If \(B=0\), substitution gives \(p^e+7=2^{\beta+2}p^v\). Since \(v>0\), \(p=7,v=1\). The equation \(7^{e-1}+1=2^{\beta+2}\) then forces \(e=2\) by plus factorisation, which would give the composite \(q=25\).
- If \(A,B>0\), then \(D\ge pr\). For even \(f\), \(D<8\) by (2), impossible. For odd \(f\), \(r=2^\beta-1\ge7\), so \(D\ge5r>4(r+1)=2^{\beta+2}\), also contrary to (2).

For \(p=3\), equation (1) gives \(a=1\) and \(3^{e-1}+1=4r^b\). Odd \(f\) would give a Mersenne prime \(r>3\), hence \(r\equiv1\pmod3\) and \(3\nmid r^f+1\). So \(f\) is even, \(\beta=1\), and \(D\) is 5 or 7. If \(e=2\), capacity forces \(v=1\) and \(r^f=5\), impossible. If \(e\ge4\), then \(b>0\). Equality \(b=f\) would give \(3^{e-1}+5=2^{\beta+2}3^v\), impossible modulo 3. Thus \(r\mid D\). For \(D=5\) we would have \(r=5\), but then the equation \(3^{e-1}+1=4r^b\) forces \(e-1\equiv2\pmod4\), contradicting \(e\) a power of two at least four. Transfer 7 is already excluded.

This completes the proof at two repeated bases. At least one of the three residual rows must be repeated, since otherwise all odd rows belong to the binary group by following the decreasing simple supplier paths back to their origin. The [one repeated base](erdos1052-k3-sole-repeated-exclusion.md) and [three repeated bases](erdos1052-k3-all-repeated-exclusion.md) are excluded as well. Hence exactly three odd residual rows cannot occur under the compressed-supplier decomposition. The proof uses the stated reductions and exact certificates, and leaves wider residual groups open.
