# A 2-adic bound on pure unary trunks at a repeated origin

Fix an odd prime \(p\) and a finite set \(S\) of odd primes.
Suppose the repeated component \(p^e\) has exactly one simple
root \(z\) in its
[compressed supplier group](erdos1052-compressed-suppliers.md).
Write
\[
  p^e+1=Kz,\qquad K=2^{b_0}D_0,\qquad b_0=v_2(p^e+1),
\]
where the direct odd factor \(D_0\) is supported on \(S\).
Assume the path from an odd prime \(x\) up to \(z\) is pure
and unary. This means each node on the path strictly above
\(x\) has just the preceding node as its simple child and
spends no odd transfer. The structure and transfer below
\(x\) are unrestricted.

If every step on this path has dyadic cost one, its length
\(L\) satisfies \(L=O_{p,S}((\log(3e))^2)\). More generally,
if \(r\) steps have cost greater than one, the total dyadic
cost \(s\) on the path satisfies
\[
  s\le \bigl(C_{p,S}\log(3e)\bigr)^{2r+2}.
\]
Consequently a cost of at least \(e^\delta\), for fixed
\(\delta>0\), requires \(r\gg_{p,S,\delta}\log e/\log\log e\)
for sufficiently large \(e\).

## The unit-cost path

The first estimate is the bound \(K\ll_{p,S}e\). At any
\(q\in S\) dividing \(p^e+1\), the least positive \(d\) with
\(p^d\equiv-1\bmod q\) is half the order of \(p\bmod q\).
Then \(d\mid e\), the quotient \(e/d\) is odd, and \(q\nmid d\).
Lifting at \(q\) shows
\[
  v_q(p^e+1)=v_q(p^d+1)+v_q(e).
\]
The product of the \(q\)-parts of \(e\) over \(q\in S\) divides
\(e\), so \(D_0\ll_{p,S}e\). The source cost \(b_0\) is one
when \(e\) is even and is \(v_2(p+1)\) when \(e\) is odd.

When all steps have cost one, the map \(y\mapsto2y-1\)
gives \(z=1+2^L(x-1)\). Hence
\[
  p^e-(K-1)=K\,2^L(x-1)>0 .
\]
This difference has 2-adic valuation at least \(b_0+L\).

Theorem 1 of
[Yu, *p-adic logarithmic forms and group varieties II*](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/89/4/110761/p-adic-logarithmic-forms-and-group-varieties-ii)
applied with the two bases \(p\) and an odd integer \(U\)
gives
\[
  v_2(p^e/U-1)\ll_p (1+\log|U|)\log(3e),
  \qquad U\ne p^e.
\]
Use the field \(\mathbb Q(\zeta_3)\), which contains the
required primitive cube root of unity for the prime 2.
The prime above 2 is unramified, so its ideal valuation on
rationals agrees with \(v_2\). Both bases are units at that
prime. For \(U=\pm1\), lifting the exponent also gives the
displayed estimate directly. The height of the integer \(U\)
is \(\log|U|\), and
the exponent coefficients are \(e\) and \(-1\). These
hypotheses also allow \(U<0\).

Taking \(U=K-1\), which is odd and has height \(O_{p,S}(\log(3e))\),
proves the unit-cost bound.

## A bounded number of nonunit steps

Order the step costs \(b_j\ge1\) from \(x\) up to \(z\).
Let \(t_j=\sum_{k>j}b_k\) and \(s=\sum_j b_j\).
After shifting each prime by 1, composition of the steps gives
\[
  z=1+2^s(x-1)+
     \sum_{j:\,b_j>1}\bigl(2^{t_j+b_j}-2^{t_j+1}\bigr).
\]
Keep the signed terms of exponent less than \(s\), combining
terms with equal exponents and removing zero coefficients.
Write the result as \(\sum_{i=1}^{m} c_i2^{u_i}\), where
\(1\le u_1<\cdots<u_m<s\) and \(m\le2r\). The exponents of
the positive terms are distinct before grouping, and so are
the exponents of the negative terms. Thus \(|c_i|\le1\).
Set \(u_0=0\) and \(u_{m+1}=s\).

For \(0\le i\le m\), put
\[
  U_i=K\left(1+\sum_{j=1}^i c_j2^{u_j}\right)-1.
\]
The integer \(U_i\) is odd and may be negative. A prefix of the
sorted exponents cannot retain the positive term of a pair
without retaining its lower negative term. Each remaining pair
therefore contributes either its positive difference, its
positive term alone, or zero. The top term \(2^s(x-1)\)
also remains. It follows that \(p^e-U_i>0\) and
\[
  v_2(p^e-U_i)\ge b_0+u_{i+1}.
\]
The height of \(U_i\) satisfies
\(1+\log|U_i|\ll_{p,S}\log(3e)+u_i\).
Applying Yu's bound with \(U_i\) gives
\[
  u_{i+1}\ll_{p,S}
       \bigl(\log(3e)+u_i\bigr)\log(3e).
\]
Iterate from \(u_0=0\) through \(u_{m+1}=s\) to obtain the
claimed exponent \(2r+2\). This estimate concerns the pure
unary path above \(x\). Side branches or multiple roots at
the repeated origin introduce additional factors in the exact
successor equation.

## Large valuations from a single simple supplier

Let \(x\) be any simple row in the group of an odd origin
\(p^e\). Suppose a repeated receiving prime \(q\) has
\(q^h\mid x+1\) for \(h\ge1\). Write \(C_{\rm out}\) for
the dyadic cost outside the subtree of \(x\), including
the origin, and \(D_{\rm out}\) for the corresponding
odd transfer. Here the group can have several roots
and no restriction on the other transfers.

Fold the other branches above \(x\) into the path
multipliers. Their product \(U\) gives
\(p^e=Ux-V\) with \(0<V<U\), because each odd step is
an even multiplier followed by subtracting one. For each
folded side subtree of cost \(c\) and transfer \(D'\), its
root \(y\) has \(y\prod_{u}(1+1/u)=2^cD'\) by
successor cancellation over that subtree. In particular
\(y<2^cD'\). Including the path multipliers and all side
subtrees therefore gives
\[
 U\le 2^{C_{\rm out}}D_{\rm out},
 \qquad U<\frac{p^e}{x-1},
 \qquad q^h\mid p^e+U+V.
\]
If \(p=q\), then \(h\le e\) by the full valuation
balance. Hence \(p^h\mid U+V\) and
\(h\log p<\log(2U)\).

If \(p\ne q\) are fixed, apply Yu's theorem at \(q\)
to \(p^e/(-(U+V))-1\). Both bases are \(q\)-adic
units by the displayed divisibility. One can use the
fixed field \(\mathbb Q(i)\), unramified at odd \(q\),
to meet the root of unity condition in the theorem.
Since the second base has log height at most
\(\log(2U)\), the bound is
\[
 h\ll_{p,q}(1+\log U)\log(3e)
 \ll_{p,q}(1+C_{\rm out}+\log D_{\rm out})\log(3e).
\]
In particular \(h\gg e\) requires cost or logarithmic
transfer of order at least \(e/\log e\) outside the
supplier's subtree. The ratio bound for \(U\) gives
the same lower bound on \(\log(p^e/(x-1))\).

### A supplier cannot carry almost the whole origin size

[Yu's Theorem 2](https://matwbn.icm.edu.pl/ksiazki/aa/aa89/aa8944.pdf#page=3)
improves this for distinct fixed primes \(p,q\).
Take the ordered bases \(p,-(U+V)\) with coefficients
\(e,-1\). The second coefficient has minimum \(q\)-adic
valuation, so the distinguished coefficient bound
\(B_2\) can be set to \(1\), and \(B=e\).
With \(Y=1+\log U\), all data except the second height and
\(e\) are fixed. The theorem gives
\[
 h\ll_{p,q}\max\bigl(Y\log(C/\delta),\ \delta e\bigr)
\]
for \(0<\delta\le\delta_0\) with \(C,\delta_0\) depending
only on the two primes. Taking
\(\delta=\min(\delta_0,C/2)\min(1,Y/e)\) gives
\[
 h\ll_{p,q}Y\bigl(1+\log^+(e/Y)\bigr).
\]
If \(h\ge\theta e\) for any fixed \(\theta>0\), this forces
\(\log U\gg_{p,q,\theta}e\) for large \(e\), since
\(t(1+\log(1/t))\to0\) as \(t\to0^+\).
Thus the outside cost or log transfer must be of order
at least \(e\).

Put \(L=e\log p\) and \(H=h\log q\). The even successor
\(x+1\ge 2q^h\) gives \(x-1\ge q^h\), so
\(\log U\le L-H\). If \(H\ge L/2\), the preceding
estimate forces \(L-H\gg_{p,q} L\). In the case
\(p=q\) the elementary bound \(H<\log(2U)\) gives
\(H\le(L+\log 2)/2\). Hence for either case
\[
 H\le(1-\varepsilon_{p,q})L+O_{p,q}(1)
\]
for a fixed \(\varepsilon_{p,q}>0\). Direct transfer from
the origin has \(O_{p,q}(1+\log e)\) log weight by
lifting the exponent. On a cycle with fixed repeated
support and non-cycle intake \(o(L)\), where \(L\) is the
maximum origin log size, the log weights of the cycle
edges are \(L-o(L)\) by the
[cycle balance](erdos1052-compressed-suppliers.md#a-cycle-with-concentrated-transfers).
More quantitatively, let \(F_0\) be the total non-cycle
intake and \(M_i\) the log weight left over on one cycle edge
after choosing one physical supplier. The chosen weight is
at least \(L_i-F_0-M_i\) for its source of log size \(L_i\).
Comparing with the per-supplier bound and using
\(L-L_i\le F_0\) gives \(L\ll_R 1+F_0+M_i\).
This needs only one edge and places no concentration
condition on the other edges.
