# A primitive low-cost supplier model

For every integer \(c\ge2\), there are primes \(q,p\) such that

- \(v_2(q+1)=c\);
- \(p^3\) is a primitive supplier of \(q\):
  \(q\mid p^3+1\), \(q\nmid p+1\), and
  \(v_q(p^3+1)=1\);
- the supplier has minimum dyadic cost
  \(v_2(p^3+1)=v_2(p+1)=1\);
- \(v_3(p^3+1)=2\), while \(3\nmid q+1\).

Thus arbitrarily high-cost simple rows admit a partial local ledger with
a fixed exponent-three primitive repeated supplier of dyadic cost one,
and with the named third row fixed at \(3^2\).  This does not complete
the other outgoing factors of \(p^3+1\), supply \(p^3\), or construct a
unitary perfect number.

## Construction

By the Chinese remainder theorem and Dirichlet's theorem, choose a prime
\[
 q\equiv2^c-1\pmod {2^{c+1}},\qquad q\equiv1\pmod3.
\]
Here \(q>3\).  Since \(q\equiv1\pmod6\), the polynomial
\(\Phi _6(X)=X^2-X+1\) has a root \(a\) modulo \(q\).  Its derivative
\(2a-1\) is nonzero modulo \(q\), since otherwise its discriminant
\(-3\) would vanish modulo \(q\).  Exactly one of the \(q\) lifts
\(a+kq\pmod {q^2}\) is a root modulo \(q^2\).  Choose any other lift
\(A\).

Use the Chinese remainder theorem again to specify
\[
 p\equiv1\pmod4,\qquad p\equiv2\pmod9,
 \qquad p\equiv A\pmod {q^2}.
\]
This residue is coprime to \(36q^2\), so Dirichlet gives infinitely many
prime values of \(p\) in the progression; in particular take \(p>q\).

The chosen lift gives
\[
 v_q(p^2-p+1)=1,qquad q\nmid p+1.
\]
Since \(p^3+1=(p+1)(p^2-p+1)\), this proves the primitive-supplier
claims and \(v_q(p^3+1)=1\).  The congruence \(p\equiv1\pmod4\) gives
\(v_2(p+1)=1\).  Finally \(p\equiv2\pmod9\) gives both
\(v_3(p+1)=1\) and \(v_3(p^2-p+1)=1\), hence
\(v_3(p^3+1)=2\).  Because \(q\equiv1\pmod3\), the row \(q\) supplies
no additional factor of 3.

## Consequence for transfer strategies

The hard primitive branch cannot be closed locally by asserting any of
the following quantities must grow with \(c\): the supplier exponent
\(e\), the supplier dyadic cost \(d=v_2(p+1)\), or the smallest named
third residual base.  This family keeps them equal to \(3,1,3\).

The total unnamed cofactor still grows.  If
\(R=(p^3+1)/(2q)\), then \((p+1)/2\mid R\), so the construction does
not contradict a bound based on total third-row mass.  More generally,
in the primitive branch \(p+1=2^d s\) gives \(s\mid R\), and
\[
 q\le \frac{p^e+1}{p+1}<p^{e-1}\quad\Longrightarrow\quad
 (e-1)\bigl(d+\log_2 R\bigr)>c-1.
\]
This is the remaining usable trade-off when \(d\) is small: either the
exponent is large or the total cofactor is large, but neither conclusion
forces one particular third base to grow.

Examples \((c,q,p)\) produced by the congruence construction are
\[
 (4,79,730253),\ (6,1087,551792981),\ (8,1279,134139737),
 \ (10,5119,7861251737),\ (12,20479,42777736049).
\]
In each case direct integer valuation checks give
\(v_2(p+1)=1\), \(v_q(p^3+1)=1\), and \(v_3(p^3+1)=2\).

## Fixed-exponent generalisation

The exponent 3 is not special.  Fix any odd prime \(r\).  In the first
Dirichlet step impose \(q\equiv1\pmod r\) as well as exact dyadic cost
\(c\).  Then \(q\equiv1\pmod {2r}\), so \(\Phi_{2r}\) has roots modulo
\(q\).  Choose a non-Hensel lift of one such root modulo \(q^2\), and in
the second Dirichlet step impose
\[
 p\equiv1\pmod4,\qquad p\equiv r-1\pmod {r^2}.
\]
The same proof gives a primitive supplier \(p^r\) with dyadic cost one
and \(v_q(p^r+1)=1\).  LTE gives
\(v_r(p^r+1)=v_r(p+1)+v_r(r)=2\), while
\(r\nmid q+1\).  Thus the primitive low-cost obstruction exists with
any prescribed odd-prime repeated exponent; taking \(r=3\) gives the
smallest fixed third row.
