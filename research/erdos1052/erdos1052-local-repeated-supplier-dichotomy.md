# A local dichotomy for a repeated supplier

Let \(q\) be a simple residual prime with \(v_2(q+1)\ge2\), and
suppose its unique immediate residual supplier is the repeated row
\(p^e\).  Write \(c=v_2(q+1)\).
Then exactly one of the following conclusions is available.

1. A third residual base \(r\notin\{p,q\}\) divides
   \((p^e+1)(q+1)\).
2. There are primes \(h,c\) and an odd prime \(e\), with
   \[
      p=2^h-1,\qquad q=2^c-1,\qquad
      p^e+1=(p+1)q.
   \]
   In particular \(p,q\) are Mersenne primes and \(e\) is prime.

The statement is local: it does not assume that the full residual group
has only two rows.  Thus every non-Mersenne repeated supplier creates a
third base directly in the outgoing support of the pair.

There is also a quantitative form.  Put
\[
 d=v_2(p+1)=v_2(p^e+1),\qquad
 R=\frac{p^e+1}{2^d q}.
 \tag{3}
\]
Then \(R\) is an odd integer coprime to \(pq\).  If \(R>1\), the
product of the row values at third bases receiving factors of \(R\) is
at least \(R\).  Thus a residual group with at most \(K\ge3\) rows has
such a third row of value at least \(R^{1/(K-2)}\).  If
\(q\mid p+1\), then \(R>1\) and
\[
 R\ge H_e>p^{e-2}(p-1)
       \ge(2q-1)(2q-2)>4(q-1)^2.             \tag{4}
\]
So the Dirichlet construction in which the named third base is 3 still
has a quadratically large product of other outgoing valuations; it does
not keep the complete third-row mass small.

For the transfer cover in the subcase q divides p+1, (4) has a concrete
consequence.  If the whole residual group has at most \(K\ge3\) rows, choose a third row \(y\) with
\(y\ge R^{1/(K-2)}\), and put
\[
 \alpha_K=\min\!\left(1,\frac2{K-2}\right).
\]
The three rows \(q,p^e,y\) have combined logarithmic abundance
\[
 \log(1+1/q)+\log(1+1/p^e)+\log(1+1/y)
 \ll_K q^{-\alpha_K}.                              \tag{5}
\]
If \(q\) has maximum dyadic cost \(c\ge b/K\), there is a constant
\(C_K\), independent of \(b,c,p,q,e\), for which (5) is at most
\(C_K2^{-\alpha_K b/K}\).  Removing these three rows puts the remaining
abundance in \(E_{K-3}\).  Applying the existing logarithmic cover at
interval length \(C_K2^{-\alpha_K b/K}\) therefore gives, for fixed
\(K\) and sufficiently large \(b\), a saving exponent
\[
 \frac{\alpha_K b}{K2^{K-3}}
\]
for this subcase, up to a constant depending on \(K\).  Relative to the
paired-row saving \(b/(K2^{K-2})\), this is twice as large for
\(K=3,4\), four-thirds as large for \(K=5\), and equal for \(K=6\).
For larger \(K\), the mass product alone no longer improves the cover.

The primitive branch has a separate exact cost trade-off.  Write
\(p+1=2^d s\) with \(s\) odd and continue to use (3).  If
\(q\nmid p+1\), then \(s\mid R\), and
\[
       R+se\equiv0\pmod {2^{\min(c,d)}}.              \tag{6}
\]
Consequently
\[
       R(e+1)\ge2^{\min(c,d)},\qquad
       \max(R,e+1)\ge2^{\min(c,d)/2}.                \tag{7}
\]
Thus, when both the high-cost simple row and its primitive repeated
supplier spend many dyadic units, either the total third-row mass is
large or the supplier exponent is exponentially large.  The estimate
becomes vacuous when the supplier has small dyadic cost, which remains
the difficult general case.

## Proof

Since \(q\equiv3\pmod4\), the exponent \(e\) is odd.  Indeed, if
\(e=2m\), the congruence \(p^{2m}\equiv-1\pmod q\) would make \(-1\)
a square modulo \(q\).  As the row at \(p\) is repeated, \(e\ge3\).
The incoming valuation at the simple base \(q\) is exactly one, so
\[
   v_q(p^e+1)=1.                                      \tag{1}
\]

For later use, oddness of \(e\) gives
\(v_2(p^e+1)=v_2(p+1)=d\).  Consequently the integer \(R\) in (3)
is odd.  Equation (1) and reduction modulo \(p\) show
\(\gcd(R,pq)=1\).  When \(R>1\), every prime-power factor \(r^a\) of \(R\) must be
received at a residual row whose exponent is at least \(a\).  Multiplying
these row values gives the quantitative assertion.

If \(R=1\), write \(p+1=2^d s\) with \(s\) odd.  The identity
\(qR=sH_e\), where \(H_e=(p^e+1)/(p+1)>1\), becomes
\(q=sH_e\).  Primality of \(q\) forces \(s=1\) and \(H_e=q\).
Thus \(R=1\) is already the exceptional branch analysed below; it
does not assert the existence of a third row.

To prove (6), the quotient
\(H_e=(p^e+1)/(p+1)\) satisfies \(H_e\equiv e\pmod {2^d}\), by
substituting \(p\equiv-1\pmod {2^d}\) in its alternating sum.  Hence
\[
 qR=\frac{p^e+1}{2^d}=sH_e\equiv se\pmod {2^d}.
\]
On the other hand, \(q\equiv-1\pmod {2^c}\), so
\(qR\equiv-R\pmod {2^c}\).  This gives (6).  In the primitive branch
\(q\nmid s\), while \(q\mid H_e\), so \(s\mid R\).  Therefore
\(2^{\min(c,d)}\le R+se\le R(e+1)\), proving (7).

First suppose \(q\mid p+1\).  LTE and (1) give
\(v_q(p+1)=1\) and \(q\nmid e\).  The integer
\[
   H_e=\frac{p^e+1}{p+1}
       =p^{e-1}-p^{e-2}+\cdots-p+1
\]
is odd and greater than one.  It is not divisible by \(q\), since
\(H_e\equiv e\pmod q\), and it is not divisible by \(p\), since
\(H_e\equiv1\pmod p\).  Hence every prime divisor of \(H_e\) is a
third base.  The residual decomposition sends every odd successor
factor to a residual base, because the bases in the binary group are
already supplied to their exact capacities.

In this case, writing \(p+1=2^d q s\), formula (3) gives
\(R=sH_e\ge H_e\).  The bound
\(H_e=(p^e+1)/(p+1)>p^{e-2}(p-1)\), together with
\(p+1\ge2q\), proves (4).

Now suppose \(q\nmid p+1\).  Any odd prime divisor of \(p+1\) is
already a third base.  We may therefore assume that \(p+1\) is a
power of two.  Again put \(H_e=(p^e+1)/(p+1)\).  The prime \(q\)
divides \(H_e\) exactly once by (1).  If \(H_e/q>1\), any prime
divisor of this quotient is different from \(p,q\) and gives the
first conclusion.  The only remaining case is
\[
   H_e=q.                                               \tag{2}
\]

Equation (2) forces \(e\) to be prime.  If \(e=ab\) with odd
\(a,b>1\), then \((p^a+1)/(p+1)\) is a proper integer divisor of
\((p^e+1)/(p+1)=q\), a contradiction.  Since \(p+1\) is a power of
two and \(p\) is prime, \(p=2^h-1\), where \(h\) is prime.

Finally, if \(q+1\) has an odd prime divisor \(r\), then \(r\) is a
third residual base.  It is not \(p\): reducing (2) modulo \(p\)
gives \(q\equiv1\pmod p\), hence \(q+1\equiv2\pmod p\).  If no such
divisor exists, \(q+1\) is a power of two, so \(q=2^c-1\) for a prime
\(c\).  Together with (2), this is the second conclusion.

## Limitation

The forced third base need not grow with \(v_2(q+1)\).  For example,
the separate Dirichlet construction with
\(p\equiv6q-1\pmod{36q^2}\) puts the fixed base 3 in \(H_3\), even
while \(v_2(q+1)\) is arbitrarily large.  The dichotomy therefore
isolates the exceptional Mersenne pair but does not by itself close
the general transfer problem.
