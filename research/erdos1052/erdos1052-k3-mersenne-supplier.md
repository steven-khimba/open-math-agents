# Three-row primitive suppliers with Mersenne base

Let the residual bases be the distinct odd primes \(p,q,r\). Assume
that the simple high-cost row \(q\) has unique immediate supplier
\(p^e\), where \(e\ge3\) is odd, \(q\nmid p+1\), and
\(v_q(p^e+1)=1\). Suppose
\[
                  p=2^d-1
\]
is a Mersenne prime. Put
\[
 H=\frac{p^e+1}{p+1}=q r^B,
\]
where \(B\ge0\). Residual closure gives
\[
 q+1=2^c p^u r^t,\qquad
 r^f+1=2^z p^v.                                    \tag{1}
\]
The second equation has no factor \(q\), because the simple row \(q\)
already receives its unique copy from \(p^e+1\).
The form \(H=qr^B\) is exhaustive because that copy of \(q\) has
valuation exactly one, \(p\nmid H\), and \(r\) is the only remaining
odd residual base.

## When the third base occurs in the cofactor

Assume \(B>0\). Then
\[
 p^e\equiv-1\pmod r.
\]
Since \(e\) is odd,
\[
 \left(\frac p r\right)=\left(\frac{-1}r\right).
\]
As \(p\equiv3\pmod4\), quadratic reciprocity gives
\[
 \left(\frac r p\right)
 =\left(\frac p r\right)(-1)^{(r-1)/2}=1.           \tag{2}
\]
Consequently \(p\nmid r^f+1\). For even \(f\), this follows already
because \(r^f\) is a square while \(-1\) is a nonsquare modulo \(p\);
for odd \(f\), equation (2) makes \(r^f\) a square as well. Hence
\(v=0\) in (1), so \(r^f+1\) is a power of two. This forces
\[
                         f=1,qquad r+1=2^z.         \tag{3}
\]

The row \(r\) receives \(B+t\) copies from the first two rows. Since
its exponent is one, (3) forces
\[
                         B=1,qquad t=0.             \tag{4}
\]
Thus \(H=qr\) and \(q+1=2^c p^u\). Reducing \(H=qr\) modulo \(p\)
gives \(qr\equiv1\pmod p\). If \(u>0\), then
\(q\equiv-1\pmod p\), hence \(r\equiv-1\pmod p\). But (3) would
then make the odd prime \(p\) divide the power of two \(r+1\), a
contradiction. Therefore
\[
 q+1=2^c,qquad r+1=2^z,qquad
 p^e+1=(p+1)qr.                                     \tag{5}
\]
Both other rows are terminal simple Mersenne primes. Neither supplies
\(p\), so the binary transfer is exactly
\[
                              T=p^e.                 \tag{6}
\]

For every divisor \(s>1\) of \(e\), Bang--Zsigmondy gives a distinct
primitive prime divisor of \(p^s+1\). Equations (5) leave only \(q,r\)
for these divisors. There is no exceptional case because \(p\) is odd
and \(2s\ge6\). Hence
\[
                         \tau(e)-1\le2,
\]
and the odd integer \(e\) is either a prime or the square of a prime.

This family also satisfies
\[
                         e\equiv1\pmod8.             \tag{6a}
\]
For \(d\ge3\), the Mersenne prime \(p\) is 7 modulo 8, so
\(H\equiv e\pmod8\). Neither \(q\) nor \(r\) can equal 3: here
\(p\equiv1\pmod3\) and hence \(H\equiv1\pmod3\). The two distinct
Mersenne primes \(q,r>3\) are both 7 modulo 8, giving
\(H=qr\equiv1\pmod8\). When \(d=2\), the same two terminal primes
are 7 modulo 8, while direct evaluation of
\((3^e+1)/4\) for odd \(e\) modulo 8 again forces (6a).

Reduction modulo 5 then gives \(H\equiv1\pmod5\). A Mersenne prime
with odd prime index is 1 or 2 modulo 5 according as its index is 1
or 3 modulo 4. Since the product of the two residues is 1, the
Mersenne indices satisfy
\[
                         c\equiv z\equiv1\pmod4.      \tag{6b}
\]
A finite reduction modulo 17 strengthens this to
\[
                         c\equiv z\equiv1\pmod8.      \tag{6c}
\]
Indeed (6b) leaves indices 1 or 5 modulo 8, for which a Mersenne
prime is respectively 1 or 14 modulo 17. Since \(e\equiv1\pmod8\),
enumerating \(d\) odd modulo 16 and \(e\) in \(\{1,9\}\) modulo 16
shows that \(H\) is either 1, 12, or 15 modulo 17. Of these only 1 is
a product of two elements of \(\{1,14\}\), and that product requires
both factors to be 1. In the remaining case \(d=2,p=3\), direct
evaluation of \((3^e+1)/4\) gives residues 1 and 8 for
\(e\equiv1,9\pmod {16}\), respectively. Again only residue 1 is a
product of two elements of \(\{1,14\}\), and it requires both factors
to be 1.

If \(e\) is prime, both \(q\) and \(r\) have exact order \(2e\) for
the base \(p\). Indeed their orders divide \(2e\), do not divide \(e\),
and cannot equal two because
\(\gcd(H,p+1)=\gcd(e,p+1)=1\). Therefore
\[
 e\mid 2^{c-1}-1,qquad e\mid2^{z-1}-1.             \tag{7}
\]

If \(e=\ell^2\) for an odd prime \(\ell\), the two nontrivial
cyclotomic layers are exactly the two Mersenne primes:
\[
 r=\frac{p^\ell+1}{p+1},\qquad
 q=\frac{p^{\ell^2}+1}{p^\ell+1},                  \tag{8}
\]
after swapping the now-symmetric terminal labels so that \(q>r\).
The second quotient is elementarily larger than the first. Their
orders for \(p\) are \(2\ell^2\) and
\(2\ell\), respectively. In particular
\[
 \ell^2\mid2^{c-1}-1,qquad \ell\mid2^{z-1}-1.      \tag{9}
\]
The first equation in (8) is itself the exceptional two-row Mersenne
equation. The known two-row restrictions therefore apply to
\((p,\ell,r)\). For \(p=3\) they force \(\ell=3,r=7\), but then the
second quotient is \(703=19\cdot37\), not prime. Thus the square-
exponent branch has \(p>3\); the corrected two-row sieve forces the
Mersenne exponent \(d\ge353\), \(d\equiv1\pmod {32}\), together with
the existing lower bound on \(\ell\).

This proves that every \(B>0\) configuration belongs to a highly
constrained all-Mersenne terminal family. In fact the global binary
constraints exclude it, as follows.

Let \(A=v_2(n)\) be the binary exponent and let
\(b=d+c+z\) be the residual dyadic cost. From (5)--(6), the residual
abundance is \(2^b/T\). It lies strictly between one and two, so \(b\)
is exactly the bit length of \(T=p^e\). The total dyadic cost of all
odd rows is \(A+1\), hence
\[
                              b\le A+1.              \tag{9a}
\]
By (6a), \(e\ge9\), and therefore
\(T\ge3^9>2^{14}\). Thus \(b\ge15\) and (9a) gives \(A\ge14\).

The existing sole-repeated-base theorem now applies: when \(A\ge14\),
the only possible repeated odd bases are
\[
             3,5,11,17,19,23,41,53,257.
\]
The only Mersenne prime in this list is \(p=3\). Equation (5) becomes
\[
                    3^e+1=4qr,qquad
 q=2^c-1,quad r=2^z-1.                            \tag{9b}
\]
Here \(c,z\) are prime and are 1 modulo 8 by (6c), so in particular
they exceed 3. Modulo 9, equation (9b) gives \(qr\equiv7\pmod9\).
For a prime index greater than 3, a Mersenne prime is 1 or 4 modulo 9
according as its index is 1 or 5 modulo 6. The product can be 7 only
when both factors are 4, so
\[
                         c\equiv z\equiv5\pmod6.     \tag{9c}
\]
Consequently \(q\equiv r\equiv3\pmod7\). The right side of (9b) is
then 1 modulo 7, while its left side is \(3^e+1\); this would require
\(3^e\equiv0\pmod7\), an impossibility.

Therefore the entire \(B>0\) Mersenne-supplier branch is excluded.

## When the cofactor is prime

Assume \(B=0\), so
\[
                         H=q.                       \tag{10}
\]
Factorisation of the plus quotient makes \(e\) prime. Also
\(q\equiv1\pmod p\), so \(p\nmid q+1\), and (1) becomes
\[
 q+1=2^c r^t,qquad r^f+1=2^z p^v.                 \tag{11}
\]

If \(v=0\), then \(f=1\) and \(r\) is Mersenne. If \(v>0\), the
exponent \(f\) is odd, since \(-1\) is a nonsquare modulo
\(p\equiv3\pmod4\). If \(f>1\), Bang--Zsigmondy applied to every
divisor of \(f\) shows that \(f\) is prime: every primitive divisor
would have to be the sole odd output prime \(p\). Moreover the
primitive divisor for \(f\) cannot divide \(r+1\), so (11) forces
\[
 r+1=2^z,qquad
 \frac{r^f+1}{r+1}=p^v,qquad
 \operatorname{ord}_p(r)=2f,qquad
 f\mid 2^{d-1}-1.                                  \tag{12}
\]
The exponent \(v\) is odd. If it were even, set \(X=-r\) and
\(Y=p^{v/2}\). Equation (12) would give
\[
                  \frac{X^f-1}{X-1}=Y^2
\]
with \(X<-1\) and \(f>2\), contradicting Ljunggren's classification
of the square Nagell--Ljunggren equation, whose two solutions have
positive base.

Thus the prime-cofactor branch reduces to either a simple third row,
or a prime-exponent Nagell--Ljunggren-type equation between two
Mersenne primes. This branch remains open.

## Conclusion

For a Mersenne repeated supplier in a three-row primitive
configuration, either:

1. the third base occurs in \(H\), in which case the forced
   all-Mersenne terminal family is globally impossible; or
2. \(H=q\) is prime, \(e\) is prime, and the third row has one of the
   restricted shapes in (11)--(12).

Only the prime-cofactor alternative remains.
