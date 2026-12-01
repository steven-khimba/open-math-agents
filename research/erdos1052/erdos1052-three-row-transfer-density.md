# A three-row transfer bound with exponent three quarters

Suppose an odd binary transfer \(T\) has bit length \(b\ge6\), and its
residual group has at most three rows.  Then the number of distinct such
transfers in the bit-length-\(b\) block is
\[
 O\left(2^{3b/4}
       +b^3 2^{2b/3}
       +b^2 2^{b/2}\right)
 =O(2^{3b/4}).                                      \tag{1}
\]
The implied constant is absolute.  This improves the exponent \(5b/6\)
in the paired-row cover, and the intermediate \(4b/5\) bound.

Let \(L=\lceil b/3\rceil\), and choose a residual row of maximum
dyadic cost \(c\).  Then \(c\ge L\ge2\).  The following cases are
exhaustive.

## A repeated maximum-cost row

Write the row as \(q^e\), with \(e\ge2\).  Since its cost is at least
two, \(e\) cannot be even: an odd even power is 1 modulo 8.  Hence
\(e\ge3\), and
\[
 q^e\ge(2^c-1)^3\ge(2^L-1)^3\gg2^b.
\]
Its logarithmic abundance is \(O(2^{-b})\).  Remove this row and cover
the other at most two rows by \(E_2\) at scale \(O(2^{-b})\).  The
standard \(E_2\) cover has \(O(2^{3b/4})\) intervals, and each bounded
enlargement contains \(O(1)\) transfer-grid points.  This gives the
first term in (1).

## A simple maximum-cost row with a simple supplier

Let the row be \(q\) and its simple residual supplier be \(w\).  Then
\(w+1\) is an even multiple of \(q\), so \(w\ge2q-1\).  The unique
supplier \(v\) of \(w\) is a third residual row, satisfies
\(v\ge2w-1\), and is not \(q\), because \(w>q+1\).  These are all the
rows.  Their total logarithmic abundance is
\[
 O(1/q)=O(2^{-b/3}).
\]
The transfer grid has only \(O(2^{2b/3})\) points in this interval.

## A simple maximum-cost row with a repeated supplier

Let the supplier be \(w=p^e\).  The cost condition makes
\(q\equiv3\pmod4\), so \(e\) is odd and at least three.  Split at
\[
 w=q^3.                                               \tag{2}
\]

### The tall branch

If \(w>q^3\), then, using \(q\ge2^L-1\),
\[
 \log(1+1/w)=O(q^{-3})=O(2^{-b}).
\]
Remove only \(w\), leaving the other at most two rows in \(E_2\).
Unlike the usual argument with \(\gamma<K\), the boundary value
\(\gamma=K=3\) is still valid: at scale \(\delta=O(2^{-b})\), both
\(2^b\delta\) and the number of grid points in each enlarged interval
are \(O(1)\).  The \(E_2\) cover again contributes
\(O(2^{3b/4})\).

### Counting the shorter pairs

Suppose \(w=p^e\le q^3\).  Then \(p\le q^{3/e}\le q\), and \(p\ne q\),
so \(p<q\).  Put \(\delta=2^{-b}\).  First count pairs with
\(q<2/\delta=2^{b+1}\).

The cost condition implies
\[
 q\equiv-1\pmod {2^L}.
\]
There are therefore only
\[
 O(2^{b+1-L})=O(2^{2b/3})                            \tag{3}
\]
candidate integers \(q\) below the cutoff, even before imposing
primality.  For a fixed prime \(q\) and exponent \(e\), the condition
\(q\mid p^e+1\) says that \(p\) is a root of
\(X^e+1\) over \(\mathbb F_q\).  This polynomial has at most \(e\)
roots.  Since \(p<q\), each root gives at most one possible integer
\(p\).

Also \(p\ge3\) and \(p^e\le q^3<2^{3b+3}\), so \(e=O(b)\).  Summing
the root bound over the odd exponents \(3\le e=O(b)\) gives
\(O(b^2)\) possible \((p,e)\) for each \(q\).  Combining this with
(3), the number of shorter pairs below the grid cutoff is
\[
 O(b^2 2^{2b/3}).                                    \tag{4}
\]

### The forced third base

Outside the exact Mersenne alternative, the local repeated-supplier
dichotomy gives an odd residual base
\(r\notin\{p,q\}\) dividing \((p^e+1)(q+1)\).  Choose the least such
\(r\) deterministically from the pair.  With at most three residual
rows, the last row is \(r^f\).  Its exponent has a fixed positive floor
from the supplied valuation.

At scale \(\delta=2^{-b}\), enumerate the exponents with
\(r^{-f}>\delta\); there are at most
\(\log(1/\delta)/\log3=O(b)\).  All larger exponents contribute less
than \(\delta\) and form one tail interval.  Multiplying this \(O(b)\)
factor by (4) gives
\[
 O(b^3 2^{2b/3})                                     \tag{5}
\]
transfer intervals of bounded grid length.  There is no continuous
remainder, since \(E_0=\{0\}\).

If \(q\ge2/\delta\), then \(w+1\ge2q\) and
\[
 \log(1+1/q)+\log(1+1/w)<\delta.
\]
Leave the last row in \(E_1\).  Its grid-scale cover has
\(O(2^{b/2})\) intervals, so the unenumerated tail is smaller than
(5).

### The Mersenne alternative

The remaining local alternative is
\[
 p=2^h-1,\qquad q=2^c-1,qquad
 q=\frac{p^e+1}{p+1},                                \tag{6}
\]
with \(h,c,e\) prime.  Below \(q<2/\delta\), the inequality \(p<q\)
leaves only \(O(b)\) possible indices \(h\).  Moreover
\[
 q>p^{e-2},
\]
so each \(p\) permits only \(O(b)\) exponents \(e\).  Thus (6) has
only \(O(b^2)\) possible pair contributions below the cutoff.  Shift an
\(E_1\) grid-scale cover by each contribution.  The count is
\[
 O(b^2 2^{b/2}).                                     \tag{7}
\]
For \(q\ge2/\delta\), the pair contribution is below \(\delta\), and
one unshifted \(E_1\) cover handles the whole tail.  A residual group
with only the two rows in (6) is covered more strongly by \(E_0\).

## Completion and scope

Equations (5) and (7), the tall branch, and the first two maximum-row
cases prove (1).  The polynomial factors in (5) and (7) are absorbed by
the gap between exponents \(2/3,1/2\) and \(3/4\).  Ties between
maximum-cost rows do not matter: choose any maximum row.  Groups with
fewer than three rows are covered by allowing empty terms in \(E_m\).

The proof uses the residual abundance identity, the existing supplier
lemma for a high-cost simple row, and the local repeated-supplier
dichotomy.  It is a density theorem for transfer values, not a
pointwise exclusion of every three-row residual ledger.
