# Sole-core consequences for the three-row terminal reductions

Let \(D=D_{2^a}\) be the odd transfer from the binary group.  The
compressed supplier decomposition gives
\[
                         D\le 2^a+1.
\]
It also says that every repeated odd component is residual.  Thus, in
any three-residual-row family in which the other two rows are simple,
the remaining row is the sole repeated odd row.

The exact certificates were replayed on 1 December 2026:

```text
$ python3 erdos1052-sole-large-repeat.py
...
Excluded base 167772161 in 343 states, horizon 521532772288.
Excluded base 65537 in 7070 states, horizon 302245290172819882115068.

$ python3 erdos1052-sole-repeat-list.py
Possible sole repeated bases: [3, 5, 11, 17, 19, 23, 41, 53, 257]
```

Hence, when \(a\ge14\), a sole repeated base is at most 2000, and in
fact belongs to the displayed nine-element list.

## The shared terminal family is impossible

In this family
\[
 r=2^z-1,\qquad p+1=2^d r,\qquad
 q=\frac{p^e+1}{p+1}=2^c-1,
\]
the rows \(q,r\) are simple, \(D=p^e\), and the Fermat-prime sieve
gives \(d\ge33\).  Therefore \(p\) is the sole repeated odd base and
\[
                      p\ge3\cdot2^{33}-1.
\]
If \(a\le13\), then \(p^e=D\le2^a+1\le8193\), a contradiction.  If
\(a\ge14\), the sole-base certificate gives \(p\le2000\), again a
contradiction.  Thus the shared family is globally excluded.

## The `B>0` Mersenne-supplier family is impossible

Here \(p=2^d-1\) is Mersenne, the other two residual rows are simple
terminal Mersenne primes, and
\[
 D=p^e,\qquad
 \frac{p^e+1}{p+1}=(2^c-1)(2^z-1).
\]
The previous reduction gives \(e\equiv1\pmod8\), and \(e\) is either
prime or the square of a prime.

For \(a\le13\), one has \(e\ge9\), so
\(D\ge3^9>8193\), impossible.  For \(a\ge14\), intersecting the nine
possible sole repeated bases with the Mersenne primes leaves only
\(p=3\).

It remains to exclude \(p=3\).  Put
\[
 H=\frac{3^e+1}{4}=(2^c-1)(2^z-1).
\]
The preceding modulo-17 reduction gives
\(c\equiv z\equiv1\pmod8\), so in particular \(c,z>3\) are primes.
Modulo 9,
\(H\equiv7\).  For a prime index \(s>3\),
\(2^s-1\equiv1\pmod9\) when \(s\equiv1\pmod6\), and is
\(4\pmod9\) when \(s\equiv5\pmod6\).  The product can be 7 only if
\[
                         c\equiv z\equiv5\pmod6.
\]
Consequently each terminal prime is 3 modulo 7, so their product is 2
modulo 7.  But if \(e\) is prime, then \(e\equiv1\) or \(5\pmod6\),
which gives \(H\equiv1\) or \(5\pmod7\).  If \(e=\ell^2\), then
\(e\equiv1\pmod6\) for \(\ell>3\), again giving \(H\equiv1\pmod7\);
the isolated \(e=9\) gives \(H\equiv0\pmod7\).  None is 2.  This
excludes the entire `B>0` family.

## The `B=0` branch with a simple third row has finitely many residual
## tuples and transfers

When the third row \(r\) is simple, exact capacity gives
\[
 q=\frac{p^e+1}{p+1},\qquad q+1=2^c r,\qquad
 r+1=2^z p^v.
\]
The base \(p\) is again the sole repeated odd base.  Hence \(p\le2000\)
for \(a\ge14\).  The binary transfer satisfies \(D>1\) by the strict compressed
supplier loss; in this branch \(D=p^{e-v}\), so \(e-v\ge1\).
If \(a\le13\), consequently \(p\le D\le8193\).  Thus \(p\) ranges over
a finite set.

Since this is the Mersenne-supplier branch, write \(p+1=2^d\).  On
substituting \(r=2^z p^v-1\), the equations become
\[
 p^e+2^{c+d}+2^d+1=2^{d+c+z}p^v.
\]
After division by the right side this is the positive nondegenerate
unit equation
\[
 p^{e-v}2^{-(d+c+z)}+p^{-v}2^{-z}
 +p^{-v}2^{-(c+z)}+p^{-v}2^{-(d+c+z)}=1
\]
over the fixed group of \(\{2,p\}\)-units.  The
[Evertse--Schlickewei--Schmidt theorem](https://annals.math.princeton.edu/2002/155-3/p04)
gives finitely many nondegenerate solutions for each fixed \(p\).
Nondegeneracy is automatic here because all four terms are positive.
The four units recover the exponents: the ratio of the middle two
gives \(2^c\), the last unit gives \(v\) and \(c+z\), and the ratio of
the first and last gives \(p^e\).  Thus there are finitely many
residual tuples \((p,e,q,r,c,z,v)\), and consequently finitely many
binary transfers \(D=p^{e-v}\), in this branch. This application does
not itself provide an effective enumeration of those tuples.

This does **not** by itself prove that the branch contains only
finitely many unitary perfect numbers.  A fixed residual tuple and
fixed transfer can still admit, a priori, infinitely many binary
simple forests.  A separate fixed-transfer/fixed-core theorem covering
arbitrary binary branching would be needed for that conclusion; the
current repository does not claim such a theorem in this generality.

If \(r\) is repeated, the sole-base bound does not apply. This branch is nevertheless [excluded](erdos1052-repeated-mersenne-exclusion.md) using the Nagell--Ljunggren restriction and the Bugeaud--Laurent two-logarithm bound.
