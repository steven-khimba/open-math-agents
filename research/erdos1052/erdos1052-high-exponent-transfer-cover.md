# A high-exponent transfer cover for repeated suppliers

Let an odd binary transfer \(T\) have bit length \(b\), and suppose its
residual group has at most \(K\ge3\) rows. Let \(q\) be a simple
residual row of maximum dyadic cost
\[
c=v_2(q+1)\ge b/K,
\]
and suppose its unique immediate residual supplier is the repeated row
\(w=p^e\), where \(e\ge3\) is odd. Fix \(2<\gamma<K\) and an integer
\(J\ge3\).

The transfers in this subcase split as follows.

1. If \(w>q^\gamma\), their number in the bit-length-\(b\) block is
   \[
   O_{K,\gamma}\left(2^{b-\gamma b/(K2^{K-1})}\right). \tag{1}
   \]
2. If \(w\le q^\gamma\) and \(e\ge J\), their number is
   \[
   O_{K,\gamma,J}\left(
     b\,2^{b(1-2^{-(K-2)}+\gamma/J)}
   \right). \tag{2}
   \]

In particular, take \(J>\gamma2^{K-2}\). Both branches then have an
exponential saving. Taking \(J\ge2\gamma2^{K-2}\) makes the saving in
(2) at least \(b/2^{K-1}\). Thus, for each fixed residual width \(K\),
the repeated-supplier transfer problem reduces, at a stronger density
than the paired-row cover, to the finite exponent range
\[
3\le e<J,\qquad e\text{ odd}.
\]

This is a transfer-counting result, not a pointwise exclusion. Its
value is that the low-dyadic-cost supplier regime cannot remain hard at
arbitrarily large repeated exponent.

There is a stronger form outside the exceptional Mersenne pair. The
local supplier dichotomy says that either an odd third residual base
\(r\notin\{p,q\}\) divides \((p^e+1)(q+1)\), or
\[
p=2^h-1,\quad q=2^c-1,\quad (p^e+1)/(p+1)=q
\tag{M}
\]
with \(h,c,e\) prime. In the first branch, (2) improves to
\[
O_{K,\gamma,J}\left(
b^2 2^{b(1-2^{-(K-3)}+\gamma/J)}
+2^{b(1-2^{-(K-2)})}
\right). \tag{2a}
\]
Consequently \(J\ge2\gamma2^{K-3}\) already gives a saving of at
least \(b/2^{K-2}\). Only the exact Mersenne alternative (M) needs the
larger threshold \(J\ge2\gamma2^{K-2}\).

## The tall-supplier branch

Remove only \(w\), leaving \(q\) among the other \(K-1\) rows. Since
\(q\ge2^c-1\),
\[
\log(1+1/w)<q^{-\gamma}\ll_\gamma2^{-\gamma b/K}=:\delta.
\]
The remaining logarithmic abundance belongs to \(E_{K-1}\). The
standard cover of \(E_{K-1}\) uses
\(O_K(\delta^{-1+2^{-(K-1)}})\) intervals of length \(\delta\).
Enlargement to absorb \(w\), followed by the transfer-grid spacing,
gives (1). Here \(2^b\delta\gg1\) because \(\gamma<K\). The saving
coefficient \(\gamma/2^{K-1}\) is strictly larger than the paired-row
coefficient \(2/2^{K-1}\).

## Sparse pairs at bounded relative height

First count possible supplier pairs in a dyadic recipient block
\(Z\le q<2Z\). If \(p^e\le q^\gamma\) and \(e\ge J\), then
\(p^e\le(2Z)^\gamma\). The number of prime powers of odd exponent at
least \(J\) below \(X\) is
\[
O_J(X^{1/J}\log X),
\]
by summing \(X^{1/e}\) over \(J\le e\le\log_3X\). For each such power
\(w\), the number of distinct prime divisors \(q\ge Z\) of \(w+1\) is
at most \(\log(w+1)/\log Z=O_\gamma(1)\). Hence there are
\[
O_{\gamma,J}(Z^{\gamma/J}\log Z) \tag{3}
\]
possible pairs \((q,w)\) in this block. Simplicity and the dyadic-cost
condition can only reduce the count.

Put \(s=2^{-(K-2)}\) and use transfer-grid scale
\(\delta=2^{-b}\). For pairs with \(q<2/\delta\), summing (3) over
dyadic blocks gives
\[
O_{\gamma,J}(\delta^{-\gamma/J}\log(1/\delta)) \tag{4}
\]
possible values of
\[
u(q,w)=\log(1+1/q)+\log(1+1/w).
\]
For \(q\ge2/\delta\), the relation \(w+1\ge2q\) gives
\(0<u(q,w)<\delta\), so the entire tail is absorbed by one interval.

After removing \(q,w\), the remaining abundance belongs to
\(E_{K-2}\), which has a cover by
\(O_K(\delta^{-1+s})\) intervals of length \(\delta\). Shift this cover
by each contribution in (4), and enlarge it once for the tail.
Consecutive \(\log(2^b/T)\) values in the bit-length-\(b\) transfer
grid are separated by at least \(2^{-b}=\delta\). Every resulting
bounded enlargement therefore contains \(O(1)\) transfers. This gives
\[
O_{K,\gamma,J}\left(
 \log(1/\delta)\,\delta^{-1+s-\gamma/J}
\right),
\]
which is (2).

## Enumerating the forced third base

Assume the first branch of the local supplier dichotomy. For each pair
\((q,w)\), choose deterministically the least odd prime
\(r\notin\{p,q\}\) dividing \((w+1)(q+1)\), and let \(a\ge1\) be the
valuation supplied to \(r\) by these two rows. The residual group has a
unique row on base \(r\), say \(r^f\), and necessarily \(f\ge a\).

For fixed \((q,w,r,a)\), the contributions
\(\log(1+r^{-f})\) are covered at scale \(\delta=2^{-b}\) by
\(O(b)\) points and one tail interval. Indeed, enumerate the exponents
with \(r^{-f}>\delta\), of which there are at most
\(\log(1/\delta)/\log3=O(b)\), and absorb all larger exponents into
\([0,\delta]\).

For the pairs in (4), remove \(q,w,r^f\). The rest lies in
\(E_{K-3}\), so the pointwise part of the resulting cover has
\[
O_{K,\gamma,J}\left(
b^2\delta^{-1+2^{-(K-3)}-\gamma/J}
\right)
\]
intervals. If \(q\ge2/\delta\), the pair contribution is below
\(\delta\), but its forced base is no longer fixed without enumerating
the pair. Leave that row with the rest and use the ordinary cover of
\(E_{K-2}\); this tail contributes
\(O_K(\delta^{-1+2^{-(K-2)}})\) intervals. Transfer-grid spacing at
\(\delta=2^{-b}\) turns these interval counts directly into (2a).

This exponent enumeration is stronger than using only the lower size
of the third-row product. The cofactor inequalities do force
exponential third-row mass when \(e\) is bounded, but distributing that
mass among up to \(K-2\) rows does not improve the paired-cover exponent
in general. Fixing a base and enumerating its exponent removes an
entire row from the continuous cover.

## Scope and limitation

The proof uses only the residual abundance identity, uniqueness of the
supplier of a simple row, and that its repeated supplier has odd
exponent at least three. It does not use the supplier's dyadic cost, so
it applies to the low-cost primitive branch left by the cofactor
dichotomy.

For fixed \(K\), the remaining exponent range is finite but grows like
\(2^K\). When \(K\) grows with \(b\), this does not by itself give a
uniform pointwise exclusion. The next targets are the bounded-exponent
range, beginning with \(e=3\), and the isolated Mersenne alternative.
