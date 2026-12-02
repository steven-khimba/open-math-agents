# Transfer bounds at fixed residual width

Let \(D\) be the binary transfer of a unitary perfect number and
\(x_1<\cdots<x_w\) its odd residual prime powers in the
[compressed-supplier decomposition](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite).
Take \(w\ge2\) and set \(Q=\prod_{i<w}x_i\). Then

\[
D<2Q^{3/2}.
\tag{1}
\]

If the largest row has even exponent, the stronger estimate
\(D<2Q\) holds. In particular at least two residual row values grow
when \(D\) grows at fixed width.

## The largest residual row

The largest row \(x_w=p^e\) is repeated. If it were simple, it
would have to receive its sole copy of \(p=x_w\) from another
residual row. The largest possible successor of another row is
at most \(x_w-1\), since distinct odd row values differ by at
least two.

Write \(x_w+1=2^c M\), with \(M\) odd. Its outgoing odd factors
receive no more than their exponents in the other residual rows,
so \(M\mid Q\). Put \(b=\lfloor\log_2D\rfloor\), and let \(J\)
be the odd part of \(\prod_i(x_i+1)\). The residual identity gives
\(D=Qx_w/J\), and \(M\mid J\). Consequently

\[
D\le\frac{Qx_w}{M}<2^cQ.
\]

Even \(e\) gives \(c=1\). Otherwise \(e\ge3\) and
\(2^c\le p+1\le 4p/3\). From
\(p^e+1\le(p+1)Q\) we obtain \(p^2<4Q/3\), hence
\(2^c<(8/(3\sqrt3))\sqrt Q<2\sqrt Q\). This proves (1).

## The low-mantissa range is bounded at each width

By (1), the penultimate row satisfies
\(x_{w-1}>(D/2)^{2/(3(w-1))}\). Let
\(M_{w-2}\) be the product of \(1+1/p\) over the smallest \(w-2\)
odd primes, with \(M_0=1\). The first \(w-2\) rows have distinct
prime bases and contribute at most \(M_{w-2}\). Thus

\[
\frac{D}{2^b}
>\frac{2}{M_{w-2}\bigl(1+(2/D)^{2/(3(w-1))}\bigr)^2}.
\tag{2}
\]

For every fixed \(T<2/M_{w-2}\), the range \(D/2^b\le T\) is
therefore finite, with the explicit bound

\[
D<2\left(\sqrt{\frac{2}{TM_{w-2}}}-1\right)^{-3(w-1)/2}.
\]

For four rows the threshold is \(5/4\). This gives a finite range
below any fixed mantissa less than \(5/4\), without controlling the
binary exponent or the number of binary branches. More generally,
any accumulation point of the mantissas in an unbounded family
with fixed width is of the form

\[
\frac{2}{\prod_{i=1}^t(1+1/x_i)},\qquad t\le w-2,
\]

by passing to a subsequence on which each residual row value is
constant or tends to infinity.

## An unbounded transfer needs three growing rows

In fact, for any fixed residual width, an unbounded sequence of
transfers must have at least three residual row values tending
to infinity after taking a subsequence. Hence the mantissa
limits along such a sequence have the preceding product form
with \(t\le w-3\). In particular, with four rows the limits
are \(2\) or \(2x/(x+1)\) for a fixed odd prime power \(x\).
For every fixed \(T<3/2\), only finitely many transfers at width
four have mantissa at most \(T\).

To prove the stronger growth statement, pass to a subsequence
along which \(D\to\infty\) and each base and row value is fixed
or tends to infinity. The bound (1) requires at least two
growing row values. Suppose exactly two grow. The successors
of all fixed rows are bounded. The odd factors that a growing
row can send to fixed rows form an odd multiplier from a fixed
finite set, since the incoming valuation at a fixed row is at
most its exponent. Denote such multipliers by \(K,L\).
A growing simple row must obtain its base from the other
growing row. In particular both growing rows cannot be simple.

We use the [reciprocity argument for mutual supply](erdos1052-k3-all-repeated-exclusion.md).
If distinct odd prime powers \(p^E,q^F\) each supply the other's
base, both dyadic costs are one. Indeed, if the first cost
were greater than one, \(p\equiv3\pmod4\) and \(E\) would be odd.
Since \(p\mid q^F+1\), \(F\) would also be odd, and the two
Legendre symbols would equal \((-1/q)\) and \((-1/p)\),
contradicting quadratic reciprocity for either residue class
of \(q\) modulo four. This also applies with \(E=1\) or \(F=1\).

### Two repeated rows

Each growing repeated row must supply the other. Without that
recipient, \(p^E+1=2^cK\le K(p+1)\), which bounds \(p\) and
\(E\) since \(E\ge2\). Mutual supply and reciprocity give

\[
p^E+1=2Kq^h,\qquad q^F+1=2Lp^j,\qquad h\le F,\quad j\le E.
\]

If \(h=F\), substitution gives
\(p^j(p^{E-j}-4KL)=-(2K+1)\). This bounds both \(p^j\) and
\(p^{E-j}\), hence \(p^E\) and then \(q^F\). The case \(j=E\)
is symmetric. If both deficits are positive, combining the
equations gives

\[
p^{EF-hj}<(2K)^F(2L)^h.
\]

Since \(EF-hj\ge F\ge h\), this implies \(p<4KL\). Symmetrically
\(q<4KL\). The possible recipient primes of each row are now
bounded. The [Bang–Zsigmondy theorem](https://zenodo.org/records/2131326)
supplies odd recipient primes of orders \(2E\) and \(2F\), so
the exponents are bounded as well.

### One repeated row and one simple row

Write the repeated row as \(q^E\) and the simple row as \(r\).
The incoming copy of \(r\) uses its entire valuation, so

\[
q^E+1=2^cKr,\qquad r+1=2^dLq^h,\qquad 0\le h\le E.
\]

If \(h>0\), reciprocity gives \(c=d=1\). Substitution shows
\(q^h\mid 2K+1\), which bounds \(r\). If \(h=0\) and \(E\) is even,
the first successor is \(2\bmod8\), and its odd prime factors
are all \(1\bmod4\). Thus \(r\equiv1\pmod4\), \(d=1\) and
\(r=2L-1\), again bounded.

It remains to consider \(h=0\) and odd \(E\ge3\). With
\(c=v_2(q+1)\), substitution now gives

\[
q^E=2^{c+d}KL-(2^cK+1).
\tag{3}
\]

Apply [Matveev's logarithm bound](https://www.mathnet.ru/eng/im314)
to \((c+d)\log2+\log(KL)-E\log q\), omitting \(\log(KL)\) if
\(KL=1\). By (3) the form is positive and at most
\((2^cK+1)/q^E\ll q^{1-E}\). The fixed factors have bounded
logarithmic heights, the height of \(q\) is \(\log q\), and
\(c+d=O(E\log q)\). Comparing the upper and lower bounds and
dividing by \(\log q\) gives \(E\ll1+\log E+\log\log q\),
so \(E=O(1+\log\log q)\). The constant depends only on the
finite choices of \(K,L\), so \(E\) is bounded if \(q\) is fixed.

If \(q\) grows, the first successor equation yields \(r\gg q^2\),
since \(2^c\le q+1\). Thus \(q+1\mid q^E+1\) implies
\(q+1=2^cK_0\) with \(K_0\mid K\). Also \(d\ge c\) for large
\(q\), since \(2^d=(r+1)/L\gg q^2\). Reduce
\(q^E+1=2^cK(2^dL-1)\) modulo \(2^{2c}\), using
\(q=-1+2^cK_0\) and odd \(E\). This gives
\(EK_0\equiv-K\pmod{2^c}\). The positive integer \(EK_0+K\)
is at least \(2^c=(q+1)/K_0\), forcing \(E\gg q\). This
contradicts the logarithm bound and finishes the two-row
exclusion.

## The odd parts of the residual exponents

There is a separate restriction at each residual row. Write its
exponent as \(e=2^s m\) with \(m\) odd, and let \(c_0\) count the
distinct odd prime divisors of \(p^{2^s}+1\). For each \(d>1\)
dividing \(m\), the [Bang–Zsigmondy theorem](https://doi.org/10.1007/BF01692444)
supplies an odd prime of order \(2^{s+1}d\) for base \(p\).
These primes are distinct from each other and from the baseline
factors counted by \(c_0\). All divide the row successor and must
appear among the other residual bases. Hence

\[
c_0+\tau(m)-1\le w-1.
\]

At width four an even exponent has \(c_0\ge1\), so its odd part
is 1, an odd prime or an odd prime square. The same restriction
holds for an odd exponent on a non-Mersenne base. A Mersenne base
with odd exponent can also have a prime cube or a product of two
distinct primes. For an even exponent every recipient is
\(1\bmod4\), so the count can be reduced further to only those
eligible bases.
