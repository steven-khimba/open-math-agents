# Direct transfers a bounded distance above a power of two

Fix \(K\ge1\). Suppose the total binary transfer of a unitary perfect
number is \(D=2^b+k\), where \(1\le k\le K\) is odd, and all of the
transfer is supplied directly by \(2^a+1\), with \(a=v_2(n)\). For
\(2^b\ge16K\), a nonempty binary simple forest must contain a smallest
Mersenne terminal with precisely one possible exponent. It is the odd
integer in the pair
\[
 b-\lfloor\log_2 k\rfloor,\qquad b-\lfloor\log_2 k\rfloor+1.
\]
This exponent and the corresponding Mersenne number must both be
prime. Consequently, for each fixed \(K\), the set of indices \(b\) admitting
such a direct transfer and a nonempty binary simple forest has natural
density zero. There is no bound on binary seed roots or on branching.

The exact simple forest abundance and its reciprocal deficit are
\[
 A=\frac{1+k2^{-b}}{1+2^{-a}},\qquad
 \delta=1-\frac1A=2^{-b}\frac{k-2^{b-a}}{1+k2^{-b}}.
\]
If the forest is nonempty, the seed contains \(D\) and at least one
simple prime factor, so \(2^a+1\ge3D\) and \(a\ge b+2\). Hence
\[
 2^{-b}\frac{k-1/4}{1+k2^{-b}}\le\delta<k2^{-b}.
\]
Also \(A<1+K2^{-b}\le4/3\), so 3 cannot be in the forest. As all
repeated transfer is direct, every binary terminal has successor a
power of two. Its value is \(2^\ell-1\) for a prime \(\ell\ge3\).
Terminal exponents are odd and distinct.

Let \(\ell_0\) be the smallest terminal exponent. The single
corresponding row gives \(\delta\ge 2^{-\ell_0}\). The
[ancestry-chain bound](erdos1052-direct-fermat-pure-forest.md#exact-abundance-and-leaf-bounds)
gives \(\delta\le\sum_\ell 2^{1-\ell}\), even with branching. Thus
\[
 2^{-\ell_0}\le\delta\le\tfrac83\,2^{-\ell_0}.
\]
Combining the bounds on \(\delta\) gives
\[
 b-\log_2 k<\ell_0\le b-\log_2 k+
 \log_2\!\left(\frac{8k(1+k2^{-b})}{3(k-1/4)}\right).
\]
The logarithm on the right is strictly less than two: its argument is
at most \((8/3)(4/3)(17/16)=34/9<4\). Thus the displayed pair contains
every possibility. The count of indices \(b\le X\) meeting this prime
condition for some \(k\le K\) is at most
\((\lfloor\log_2 K\rfloor+2)\pi(X+1)\), up to a fixed finite initial
range, and \(\pi(X+1)=o(X)\).

For \(k=1\) the strict lower endpoint additionally excludes \(\ell_0=b\).
Thus a nonempty entirely direct forest at \(D=2^b+1\) requires **even
\(b\)** for \(b\ge4\), without assuming \(b\) is a power of two.
The empty forest case has \(D=2^a+1\) and still requires a residual check.

## Prime transfers with a fixed positive offset are excluded eventually

Let \(D=q=2^b+k>3\) be prime and keep the same bounds on \(b,k\).
Regardless of where the binary transfer is supplied, the simple
forest abundance is below \(4/3\). No row in the binary group can
supply a factor 3: because \(q\ne3\), that factor would go to a
simple 3 in the same forest. Thus \(a\) is even, and each simple
prime root of the binary seed is \(1\bmod3\). Indeed, a prime root
\(2\bmod3\) would supply 3 in its successor. The direct repeated part
of \(2^a+1\) is therefore \(2\bmod3\), hence nontrivial. It divides
the prime \(q\), so it equals \(q\) and \(q\equiv2\pmod3\).

Let \(c=2^{v_2(a)}\), so \(c\ge2\) and \(2^c+1\mid2^a+1\). If
\(q\nmid2^c+1\), all prime factors of \(2^c+1\) are simple seed roots.
They cannot all be \(1\bmod3\) since \(2^c+1\equiv2\pmod3\). Thus
\(q\mid2^c+1\). Since \(c\) is a power of two, the order of 2 modulo
\(q\) is \(2c\). For \(k>1\) the size of \(q\) forces \(c\ge b+1\),
so \(q\equiv1\pmod8\). The supplementary law for the Legendre
symbol of 2 now implies \(2c\mid(q-1)/2\), or \(4c\mid q-1\).

In particular \(4c\le k-1\). Indeed \(q-1=2^b+k-1\), and
\(0<k-1<2^b\) implies \(v_2(q-1)=v_2(k-1)\). We obtain the
explicit necessary condition \(k\ge4(b+1)+1\). Thus for bounded
positive offsets \(1<k\le K\), **every sufficiently large index
\(b\)** is excluded for prime transfers. This conclusion needs no
information on whether the numbers \(2^b+k\) are prime. The terminal
window above still applies to composite transfers with all output
direct.

## The first three composite offsets cannot be entirely direct

For all-direct transfer \(D=2^b+k\), every prime \(p\mid D\) divides
the seed, so \(v_2(\operatorname{ord}_p(2))=v_2(a)+1\). With
\(c=2^{v_2(a)}\), each \(p\) is therefore \(1\bmod 2c\). If
\(c\ge4\), the quadratic-residue calculation above gives the stronger
\(p\equiv1\pmod{4c}\), even when its order has an odd part. Multiplying
these congruences gives \(2c\mid D-1\), and \(4c\mid D-1\) for
\(c\ge4\). Thus \(c\) is bounded by the fixed offset when \(k>1\),
using \(v_2(D-1)=v_2(k-1)\). For sufficiently large \(b\) the small
initial factor \(2^c+1\) must itself divide \(D\): any prime divisor
of it left as a simple seed root would contribute more than the
available abundance as \(A\to1\).

If \(c=1\), the primes of \(D\) can only be \(1\) or \(3\bmod8\).
The class \(7\bmod8\) has odd order for 2, and the class \(5\bmod8\)
has order of two-part four, by quadratic reciprocity. Therefore
\(D\equiv1\) or \(3\pmod8\) when \(c=1\).

These conditions already exclude all-direct transfer at offsets
\(k=3,5,7\) for \(b\ge7\), for composite as well as prime values.

- For \(k=3\), the congruence \(2c\mid D-1\) forces \(c=1\).
  The seed then contains 3, which cannot be simple since \(A<4/3\).
  But \(3\nmid 2^b+3\).
- For \(k=5\), one has \(c\in\{1,2\}\). The class \(D\equiv5\pmod8\)
  excludes \(c=1\). For \(c=2\) the seed contains 5, which cannot be
  simple since \(A<6/5\), but \(5\nmid2^b+5\).
- For \(k=7\), one again needs \(c=1\) from \(2c\mid D-1\), in
  conflict with \(D\equiv7\pmod8\).

A composite solution at any of these offsets would therefore require
some repeated output to be supplied by a simple row of the binary
forest.

## Prime powers, including internal transfers

At every fixed odd offset \(k>1\), there are only finitely many indices
\(b\) at which \(D=2^b+k\) can be a prime-power transfer, allowing
internal transfer and arbitrary branching. Suppose \(D=p^j\) with
\(p\ne3\). For \(2^b\ge16k\), the binary group cannot supply 3,
by the same abundance bound as for prime transfer. Thus \(a\) is
even and every simple seed root is \(1\bmod3\). Putting
\(c=2^{v_2(a)}\), the factor \(2^c+1\) of the seed is \(2\bmod3\).
If \(p\) did not divide it, its prime factors would all be simple
seed roots, a contradiction. It follows that the order of 2 modulo
\(p\) is \(2c\), and in particular \(p\equiv1\pmod{2c}\).

Although only part of the transfer may be direct, raising \(p\) to
the power \(j\) still gives \(2c\mid D-1\). Consequently
\(2c\le 2^{v_2(k-1)}\), bounding \(c\) in terms of \(k\). The
possible primes \(p\mid 2^c+1\) then range over a finite set. Add
\(p=3\) to that set to cover the exception. For each fixed \(p\)
the equation \(p^j=2^b+k\) is the rational S-unit equation
\(p^j/k-2^b/k=1\), with the fixed support of \(2pk\). Its finiteness
follows from the [S-unit theorem](https://www.numdam.org/item/?id=CM_1984__53_2_225_0).

At offsets 3, 5 and 7 the exclusion for \(b\ge7\) is elementary.
For \(p=3\), offset 3 never gives a multiple of 3, and offsets 5
and 7 have the wrong residue modulo 8 to be powers of 3. For
\(p\ne3\), the even exponent \(a\) gives \(c\ge2\), hence
\(p^j\equiv1\pmod4\), excluding offsets 3 and 7. At offset 5,
\(p^j\equiv5\pmod8\) forces \(c=2\). The initial Fermat factor is
then 5, so \(p=5\), whereas \(5\nmid2^b+5\). These three offsets
therefore exclude prime-power transfers without any restriction
on where the binary group supplies them.
