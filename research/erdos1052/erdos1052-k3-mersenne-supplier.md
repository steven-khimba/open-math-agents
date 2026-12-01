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

The two Mersenne indices in (12) satisfy
\[
                              z<d.                  \tag{13}
\]
Indeed, if \(z>d\), then \(r\equiv-1\pmod {2^d}\), and hence
\[
       \frac{r^f+1}{r+1}\equiv f\pmod {2^d}.
\]
But \(p^v\equiv-1\pmod {2^d}\), since \(v\) is odd. This would give
\(f\equiv-1\pmod {2^d}\), impossible because
\(f\mid2^{d-1}-1\) and therefore \(f<2^d-1\). Equality \(z=d\)
would give \(r=p\). Reducing (12) modulo \(2^z\) now also gives
\[
                 f\equiv-1\pmod {2^z},\qquad f\ge r. \tag{14}
\]

There is a further restriction on the supply exponent \(t\). Since
\(q=(p^e+1)/(p+1)\equiv1\pmod p\), equation (11) gives
\[
                         2^{c-1}r^t\equiv1\pmod p.  \tag{15}
\]
Thus \(r^t\) belongs to the subgroup generated by 2 modulo \(p\),
whose order is the prime \(d\). On the other hand
\(\operatorname{ord}_p(r)=2f\), and exponent capacity gives
\(0\le t\le f\). If \(0<t<f\), the order of \(r^t\) is \(2f\) for
odd \(t\), and \(f\) for even \(t\); if \(t=f\), its order is 2.
Consequently either
\[
 t=0,\qquad d\mid c-1,                              \tag{16}
\]
or \(t\) is even and \(f=d\).

The latter possibility is impossible. First suppose \(z\ge3\). If
\(f=d\), the alternating quotient in (12) satisfies
\[
 p^{z-2}<r^{d-2}(r-1)
   <\frac{r^d+1}{r+1}<r^{d-1}<p^z.                 \tag{17}
\]
For the first inequality, use
\(r,r-1>2^{z-1}\), \(p<2^d\), and
\((z-1)(d-1)>d(z-2)\), which follows from \(d>z\).
The last inequality follows from \(r<2^z\) and \(p>2^{d-1}\).
Equation (12) therefore forces \(z-2<v<z\), hence \(v=z-1\).
This is even because the Mersenne exponent \(z\ge3\) is odd,
contradicting the oddness of \(v\).

If \(z=2\), then
\(1<H_d(3)<3^{d-1}<4^{d-1}<p^2\), so \(v=1\), and (12) becomes
\[
             \frac{3^d+1}{4}=2^d-1,qquad
                         3^d+5=2^{d+2}.             \tag{18}
\]
It has \(d=3\); for every odd \(d\ge5\), its left side is larger
than its right side because \((3/2)^d>4\). Thus \(p=7,r=3,f=3\).
But the alternative under consideration has positive even \(t\),
whereas \(q=(7^e+1)/8\equiv1\pmod3\), so \(3\nmid q+1\). This is
again impossible.

Hence every repeated-third-row configuration in the prime-cofactor
branch has \(t=0\). In particular
\[
 q+1=2^c,qquad q=2^c-1,qquad d\mid c-1.           \tag{19}
\]
The local equation \(q=(p^e+1)/(p+1)\) is exactly the exceptional
two-row Mersenne equation. Its corrected sieve applies without
change: since (13) rules out \(p=3\), it forces
\[
 d\ge353,qquad d\equiv1\pmod {32},qquad
 e\ge\frac{(p+5)(p+1)}2-1.                         \tag{20}
\]
The reverse equation in (12) propagates the same Fermat-modulus
sieve to the smaller Mersenne index \(z\). Let \(F\) be one of
\(5,17,257,65537\), and put \(m=\operatorname{ord}_F(2)\), so
\(m=4,8,16,32\), respectively. At the successive thresholds
\(z\ge2,4,8,16\), the full group exponent \(F-1\) divides \(2^z\).
Consequently
\[
 p\equiv1\pmod F,\qquad f\equiv-1\pmod {F-1}.
\]
The elements \(r\) and \(r+1=2^z\) are invertible modulo \(F\), and
therefore
\[
 p^v=\frac{r^f+1}{r+1}\equiv
       \frac{r^{-1}+1}{r+1}=r^{-1}\pmod F.          \tag{21}
\]
It follows that \(r\equiv1\pmod F\), or equivalently
\(z\equiv1\pmod m\). Starting with \(F=5\) also excludes \(z=2\)
and the class \(z\equiv3\pmod4\), hence the prime \(z\ge5\). The
modulus 17 then gives \(z\equiv1\pmod8\), hence \(z\ge17\), so the
thresholds for 257 and 65537 are automatic. Iterating gives
\[
                         z\equiv1\pmod {32}.         \tag{22}
\]
The only prime indices below 353 in this progression are
\(97,193,257\). Their Mersenne numbers have the proper factors
\(11447,13821503,535006138814359\), respectively. The endpoint
\(z=353\) is also excluded directly by
\[
                   2^{353}\equiv1\pmod {931921}.
\]
Since the intervening indices 385 and 417 are composite, (22) yields
\[
                          z\ge449.                  \tag{23}
\]
Now \(z<d\), while \(d\equiv1\pmod {32}\). The next three possible
indices 481, 513 and 545 are composite, so
\[
                          d\ge577.                  \tag{24}
\]

There is a further conservative refinement modulo 641. Here
\(2^{32}\equiv-1\), so an index congruent to 1 modulo 32 is either
1 or 33 modulo 64, and the corresponding Mersenne residue is 1 or
\(-3\). Also \(f\equiv-1\pmod {128}\). Direct enumeration of the five
possible residues of \(f\) modulo 640 in (12), using
\(\operatorname{ord}_{641}(-3)=640\), gives
\[
                         d\equiv z\pmod {64}.        \tag{25}
\]
If the common residue is 33, the only surviving residue pair is
\[
                         (f,v)\equiv(-1,-1)\pmod {640}. \tag{26}
\]
This last finite sieve is not needed for the lower bounds
(23)--(24).

Finally, the divisibility \(f\mid2^{d-1}-1\) amplifies the separation
between the two Mersenne indices. First,
\[
                         v_2(f+1)=z.                \tag{27}
\]
To see this, put \(r=-1+2^z\) and expand
\[
 \frac{r^f+1}{r+1}+1
 =f+1-\binom f2 2^z+\binom f3 2^{2z}-\cdots.
\]
The left side is \(p^v+1\), whose two-adic valuation is \(d>z\).
If \(2^{z+1}\mid f+1\), the second displayed term would have exact
valuation \(z\), because \(\binom f2\) is odd, while all later terms
have larger valuation. This is impossible, and (14) proves (27).

In particular \(f\equiv7\pmod8\), so \((2/f)=1\). Euler's criterion
shows that \(\operatorname{ord}_f(2)\) divides the odd integer
\((f-1)/2\). Write
\[
                  d-1=2^s m,\qquad m\text{ odd}.
\]
The same order divides \(d-1\), because \(f\mid2^{d-1}-1\), and
hence it divides \(m\). Therefore \(f\mid2^m-1\). Combining this
with \(f\ge2^z-1\) gives \(m\ge z\). Since \(s\ge5\) by (20),
\[
                d\ge32z+1\ge14369.                 \tag{28}
\]
In the residue-1 branch of (25), one even has \(s\ge6\) and
\(d\ge64z+1\); the residue-33 branch instead carries the restrictions
in (26).

The terminal-\(q\) family was subsequently excluded using a two-adic logarithm bound; see the [complete exclusion](erdos1052-repeated-mersenne-exclusion.md).

## Conclusion

For a Mersenne repeated supplier in a three-row primitive
configuration, either:

1. the third base occurs in \(H\), in which case the forced
   all-Mersenne terminal family is globally impossible; or
2. \(H=q\) is prime and \(e\) is prime. If the third row is repeated,
   it must satisfy (12)--(14), while \(q\) is terminal Mersenne and
   the large restrictions (19)--(20) hold.

The repeated-third-row part of the prime-cofactor alternative is also [globally excluded](erdos1052-repeated-mersenne-exclusion.md). In the remaining simple-third-row case, the sole repeated base is 3 for a >=14; its [local classification](erdos1052-p3-classification.md) leaves only 3^5, 61, 31 and binary transfer 243. The resulting transfer-243 core is now [excluded without a terminal cap](erdos1052-uncapped-243-gap.md). For a<14, the [exact small-exponent reduction](erdos1052-k3-simple-mersenne-small.md) leaves only this same core. Hence the simple-third-row alternative is excluded for all a, and with the preceding cases the stated Mersenne-supplier branch is closed.
