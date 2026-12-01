# The order quotient in the primitive-supplier branch

Let \(q\) be a simple residual prime with \(v_2(q+1)\ge2\), and
suppose its unique immediate supplier is the repeated row \(p^e\).
Assume \(q\nmid p+1\). Put
\[
 d=v_2(p+1),\qquad R=\frac{p^e+1}{2^d q}.
\]
As in the local repeated-supplier dichotomy, \(e\ge3\) is odd,
\(v_q(p^e+1)=1\), and every prime-power factor of \(R\) must be
absorbed by a third residual row.

Write
\[
 \operatorname{ord}_q(p)=2m,\qquad e=mk.
\]
Then \(m>1\), \(m\mid e\), and \(k\) is odd. If \(k>1\), then
\[
 R> (q-1)^{k-2}(q-2)\ge(q-1)(q-2).                 \tag{1}
\]
Consequently, in a residual group with at most \(K\ge3\) rows, one
third row has value greater than
\(((q-1)(q-2))^{1/(K-2)}\). Thus the quadratic third-row-mass
bound, previously available when \(q\mid p+1\), also holds unless
\(q\) has the full order
\[
             \operatorname{ord}_q(p)=2e.             \tag{2}
\]

## Proof of the quadratic cofactor

Because \(p^e\equiv-1\pmod q\), the order of \(p\) modulo \(q\)
divides \(2e\) but not \(e\). Since \(e\) is odd, that order is
\(2m\) for a divisor \(m\mid e\). The assumption \(q\nmid p+1\)
gives \(m>1\). Put \(x=p^m\). Then \(q\mid x+1\). LTE and the
exact incoming valuation at \(q\) give
\[
 1=v_q(p^e+1)=v_q(x+1)+v_q(k),
\]
so \(v_q(x+1)=1\) and \(q\nmid k\). Since \(m\) is odd,
\(v_2(x+1)=v_2(p+1)=d\). Therefore
\[
 R=\frac{x+1}{2^d q}\,
   \frac{x^k+1}{x+1}.
\]
The first factor is a positive integer. If \(k\ge3\), the second is
\[
 x^{k-1}-x^{k-2}+\cdots-x+1
 >x^{k-2}(x-1).
\]
Finally \(x+1\ge q\), so \(x\ge q-1\) and \(x-1\ge q-2\), proving
(1).

## Extra rows when the order is full

Assume (2). For every proper divisor \(r\) of \(e\) with \(r>1\),
the quotient
\[
 H_r=\frac{p^r+1}{p+1}
\]
divides \(H_e=(p^e+1)/(p+1)\). It is coprime to \(q\), because
\(q\mid H_r\) would make the order of \(p\) modulo \(q\) divide
\(2r<2e\). Hence \(H_r\) divides the third-base cofactor \(R\).

More sharply, Bang--Zsigmondy supplies a prime \(z_r\mid p^r+1\)
whose order for \(p\) is exactly \(2r\). There is no exceptional
case here: \(p\) is odd and \(2r\ge6\). The primes \(z_r\) are
distinct for distinct \(r\), are different from \(p,q\), and each is
a third residual base. Thus a full-order configuration with at most
\(K\) residual rows necessarily satisfies
\[
                    \tau(e)\le K.                    \tag{3}
\]
Indeed the \(\tau(e)-2\) divisors \(r\) with \(1<r<e\) give that
many distinct third bases, in addition to the bases \(p,q\).

If \(e\) is composite and \(\ell\) is its least prime divisor, then
\(r=e/\ell>1\) is proper and
\[
 R\ge H_{e/\ell}>p^{e/\ell-2}(p-1).                 \tag{4}
\]
The genuinely resistant subcase is therefore full order with \(e\)
prime (or with very few, very large prime factors). Neither (3) nor
(4) excludes that subcase.

## Scope

This argument uses the actual valuation ledger, not merely the
congruence \(q\mid p^e+1\): simplicity of \(q\) supplies the exact
valuation one, and the residual decomposition turns every odd factor
of \(R\) into a receiving row. It does not resolve the full-order,
prime-exponent family, which includes the remaining Mersenne-pair
exception as a special case.
