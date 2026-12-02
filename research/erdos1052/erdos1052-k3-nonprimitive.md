# Three-row nonprimitive repeated suppliers

Let the residual bases be exactly the distinct odd primes \(p,q,r\).
Assume the simple high-cost row \(q\), with \(v_2(q+1)\ge2\), has
unique immediate supplier \(p^e\), where \(e\ge3\) is odd, and assume
the nonprimitive relation \(q\mid p+1\).  Use the standard residual
closure under odd successor factors and exact incoming capacities.

Then the configuration is forced into the terminal Mersenne shape
\[
 p+1=2^d q,\qquad q=2^c-1,\qquad
 r=\frac{p^e+1}{p+1}=2^z-1,
 \tag{1}
\]
where \(e,c,z\) are prime, the rows at \(q,r\) are simple terminal
rows, and the binary transfer is exactly \(T=p^e\).  Moreover
\[
 e\equiv-1\pmod {2^d}.                              \tag{2}
\]
In fact the case \(q=3\) is impossible.  In every surviving case
\[
 d\ge33,\qquad d\equiv1\pmod {32},\qquad
 c\equiv z\equiv1\text{ or }-1\pmod {32}.          \tag{R}
\]

This is a narrow exceptional family, not an exclusion.

## The cyclotomic cofactor is a pure third-base power

Simplicity of \(q\) gives \(v_q(p^e+1)=1\).  Since \(q\mid p+1\),
LTE gives
\[
 v_q(p+1)=1,\qquad q\nmid e.
\]
Put
\[
 H_e=\frac{p^e+1}{p+1}.
\]
The only possible odd successor bases are \(p,q,r\).  The base \(p\)
divides neither \(p+1\) nor \(H_e\), and \(q\nmid H_e\).  Therefore
for some \(a\ge0,b\ge1\),
\[
 p+1=2^d q r^a,\qquad H_e=r^b.                     \tag{3}
\]

For every divisor \(t>1\) of \(e\), Bang--Zsigmondy gives a primitive
prime divisor of \(p^{2t}-1\).  It divides \(p^t+1\), hence \(H_e\),
and its order for \(p\) is exactly \(2t\).  Since all such primes must
be \(r\), distinct divisors \(t\) cannot occur.  Thus \(e\) is prime,
\[
 \operatorname{ord}_r(p)=2e,
\]
and in particular \(r\nmid p+1\).  Hence \(a=0\) in (3):
\[
                         p+1=2^d q.                 \tag{4}
\]

There is no relevant Zsigmondy exception: \(p\) is odd and
\(2t\ge6\).

## Excluding every exponent \(b>1\)

Reduction of \(H_e=r^b\) modulo \(p\) gives \(r^b\equiv1\pmod p\).
Let \(o=\operatorname{ord}_p(r)\), so \(o\mid b\).

If \(b>1\) is odd, then \(o\) is odd.  Consequently no power of
\(r\) can be \(-1\pmod p\), so the successor of the third row
\(r^f\) cannot supply \(p\).  It cannot supply \(q\), whose simple
capacity is already filled by \(p^e+1\), and it cannot supply itself.
It would therefore have to be a power of two.  But the row receives
at least the \(b\) copies supplied by \(p^e+1\), so \(f\ge b>1\),
whereas an odd prime power \(r^f+1\) is a power of two only when
\(f=1\).  Contradiction.

If \(b>1\) is even, then \(H_e\) is a square.  Put \(X=-p\).  Since
\(e\) is odd,
\[
 \frac{X^e-1}{X-1}=\frac{p^e+1}{p+1}=H_e
\]
is a square.  Ljunggren's square theorem says that, for integers
\(|X|>1\) and \(n>2\), the only solutions of
\((X^n-1)/(X-1)=Y^2\) have \((X,n)=(7,4)\) or \((3,5)\).
Both bases are positive, so no negative \(X=-p\) is possible.
Thus \(b\) cannot be even.

We conclude
\[
                             b=1.                   \tag{5}
\]
The cited theorem is Wilhelm Ljunggren, *Noen setninger om ubestemte
likninger av formen (x^n-1)/(x-1)=y^q*, Norsk Mat. Tidsskr. 25
(1943), Theorem 1.  Bennett--Levin's modern account also states the
integer, including negative-base, scope in Proposition 1 of
[*The Nagell--Ljunggren equation via Runge's method*](https://arxiv.org/abs/1312.4037).

## Terminal closure

By (5), \(r=H_e\equiv1\pmod p\), and \(r>p>q\).  The row at \(r\)
receives exactly one copy from \(p^e+1\): the smaller successor
\(q+1\) cannot contain \(r\).  Its successor cannot contain \(p\),
because \(r\equiv1\pmod p\), and cannot contain the saturated base
\(q\).  Thus \(r^f+1\) is a power of two.  This forces \(f=1\) and
\(r+1=2^z\), so \(r=2^z-1\) is Mersenne prime.

Likewise \(q+1<p+1\le r\), so neither \(p\) nor \(r\) divides
\(q+1\).  Therefore \(q+1=2^c\), and \(q=2^c-1\) is Mersenne prime.
The exponent \(e\) is already prime.  Neither terminal row supplies
\(p\), so its entire exponent is supplied from the binary group:
\(T=p^e\).

Finally, \(r=H_e>p>2^d-1\) gives \(z>d\).  Substitution
\(p\equiv-1\pmod {2^d}\) in the alternating quotient yields
\(H_e\equiv e\pmod {2^d}\), while the Mersenne identity gives
\(r\equiv-1\pmod {2^d}\).  This proves (2).

If \(c>2\), its Mersenne exponent is odd, so \(q\equiv1\pmod3\).
Primality of \(p=2^d q-1\) then forces \(d\) odd; even \(d\) would
make \(p\) a multiple of 3.  The case \(d=1\) has
\(p\equiv1\pmod4\), hence \(H_e\equiv1\pmod4\), inconsistent with
the Mersenne prime \(r>3\), which is \(3\pmod4\).  Thus \(d\ge3\).

## Fermat-prime residue sieve

The lower bound on \(d\) is much stronger.  Let \(F\) be one of the
Fermat primes \(5,17,257,65537\), with multiplicative-group orders
\(4,16,256,65536\), respectively.  Whenever that group order divides
\(2^d\), congruence (2) permits the valid exponent reduction
\(p^e\equiv p^{-1}\pmod F\).  Hence
\[
 H_e\equiv p^{-1}\pmod F,
 \qquad (2^z-1)\bigl(2^d(2^c-1)-1\bigr)\equiv1\pmod F.       \tag{6}
\]

An exact enumeration of the powers of 2 modulo these four primes gives
the following successive restrictions for odd prime \(c,z\):
\[
\begin{array}{c|c}
F&\text{surviving residues}\\ \hline
5&d\equiv1\pmod4,\quad c\equiv z\pmod4,\\
17&d\equiv1\pmod8,\quad c\equiv z\equiv\pm1\pmod8,\\
257&d\equiv1\pmod{16},\quad c\equiv z\equiv\pm1\pmod{16},\\
65537&d\equiv1\pmod{32},\quad c\equiv z\equiv\pm1\pmod{32}.
\end{array}
\]
At each stage the earlier residue restrictions discard the other
enumerated possibilities.  Since \(d>1\), this proves (R).
The inversion is legitimate: \(p\equiv0\pmod F\) would force the
prime \(p\) to equal the small Fermat prime, incompatible with
\(p+1=2^d q\) in the relevant range, while
\(p\equiv-1\pmod F\) would force the prime \(q\) to equal \(F\),
which is not Mersenne.

The exceptional Mersenne base \(q=3\), corresponding to \(c=2\), is
also absent.  The cases \(d\ge8\) have no residue pair at all modulo
257.  For \(4\le d<8\), the modulo-5 and modulo-17 residue tables are
incompatible.  At \(d=1\), the same modulo-4 argument used above
excludes \(p=5\).  At \(d=2\), \(p=11\), and the identities
\[
 11^e+13=12\,2^z,\qquad e\equiv7\pmod {12},
 \qquad z\equiv1\pmod {20}
\]
follow respectively from the defining equation and reduction modulo
3, 11 and 5.  Modulo 13 the left side is 2, whereas the three possible
residues \(z=1,21,41\pmod {60}\) make the right side 11, 8 or 7.
Finally \(d=3\) gives \(p=23\).  Here (2) and reduction modulo 3 give
\(e\equiv7\pmod{24}\).  Direct enumeration modulo 257 of exponents
\(e\equiv7\pmod8\) finds no odd Mersenne exponent \(z\) satisfying
\(H_e(23)=2^z-1\).  Thus \(q=3\) is impossible.

The finite residue tables are independently replayable and use the
full multiplicative-group orders; they do not make the invalid step of
reducing an exponent of \(p\) merely modulo the order of 2.

## Global exclusion

The family (1) is exactly the terminal Mersenne family in the primitive
three-row analysis after relabelling the simple rows: take the new
high-cost recipient to be \(q_{\rm new}=r=H_e\), and the terminal third
base to be \(r_{\rm new}=q\).  The new recipient has dyadic cost
\(z\ge2\), is supplied exactly once by \(p^e\), and does not divide
\(p+1\).  Thus the two apparently different branches meet in one
exceptional family rather than leaving two independent gaps.

The local argument above leaves the arithmetic equation
\[
 \frac{(2^d(2^c-1)-1)^e+1}{2^d(2^c-1)}=2^z-1
\]
under the prime and congruence restrictions above.  The independent
[terminal-family sieve and sole-repeated-base argument](erdos1052-terminal-mersenne-sieve.md)
now excludes all global completions of this family. Thus no actual
unitary perfect number occurs in this three-row nonprimitive branch.
