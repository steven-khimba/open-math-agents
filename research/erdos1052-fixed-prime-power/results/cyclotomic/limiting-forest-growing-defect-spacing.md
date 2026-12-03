# Spacing of cuts with power-bounded defects

Let an infinite ordinary simple-prime forest have rational gain
\(R=\alpha/\beta>0\). Ordinary suppliers are unique. All binary and
repeated factors belong to a fixed finite prime palette. For a finite
downward-closed cut, let \(W\) be its product of binary and repeated
receipts and \(Q\) its squarefree product of ordinary roots. The gain
of the cut is \(W/Q\), with exact defect \(d=\alpha Q-\beta W>0\).

Suppose there is a strictly nested infinite sequence of such cuts
with \(d_i\ll W_i^\eta\), where \(0\le\eta<1/4\). Then
\[
  \limsup_{i\to\infty}\frac{\log W_{i+1}}{\log W_i}\ge2-4\eta .
\]
For \(0\le\eta\le1/11\) the stronger conclusion holds:
\[
  \limsup_{i\to\infty}\frac{\log W_{i+1}}{\log W_i}\ge2-2\eta .
\]
In particular defects \(W_i^{o(1)}\) still force a limsup at least two.
The forest may have arbitrarily many leaves and branches. The
hypotheses do not require a fixed number of frontier roots before
passing to late cuts.

## Geometry between two cuts

Fix \(1<r<2-2\eta\). Call an interval between the chosen cuts short
if \(W'\le W^r\). A new prime \(q\) contributes \(1+1/q\) to the
gain beyond the earlier cut, so
\(q\ge\beta W/d\gg W^{1-\eta}\).
Distinct bottommost new vertices have disjoint sets of ordinary
children in the old cut. Their shifts \(q+1\), multiplied together,
thus have product at most \((W'/W)Q\ll W'\).
Since \(r<2-2\eta\), eventually there is only one bottommost new
vertex in a short interval. All new vertices lie on its ancestor
path. The bottommost vertex must consume at least one old root.
Otherwise its full shift would divide \(W'/W\) and be at
least of order \(W^{1-\eta}\), also impossible when \(r<2-2\eta\).
Each short interval therefore has nonincreasing root count.
If the count stays unchanged, the whole interval is unary.

## A switch between two short unary intervals

Consider two consecutive short intervals of unchanged root count
that update different roots. At the middle cut write the roots as
\(u,v\) and spectators of product \(T\). The first interval has
just updated \(u\); the second will update \(v\). Put \(C=\alpha T\)
and \(W=W_1\) for the middle numerator. Write the two composed unary
updates as \(x\mapsto M_1x-A\) and \(x\mapsto M_2x-B\), where
\(A,B>0\) are integers and \(M_1=W_1/W_0\), \(M_2=W_2/W_1\)
are palette-supported. The identities from the
[bounded-defect argument](limiting-forest-small-cut-spacing.md) are
\[
  M_1d_0=CvA+d_1,\qquad
  M_2d_1=CuB+d_2,\qquad
  Cuv=\beta W+d_1 .
\]
In particular
\[
  A/u\ll W^{-(1-\eta)/r},
  \qquad B/v\ll W^{r-2+\eta},
  \qquad d_0d_1\ll W^{2\eta},\qquad d_2\ll W^{r\eta}.
\]
For the first bound use
\(A/u\le M_1d_0/(Cuv)\ll W_0^{\eta-1}\) and \(W_0\ge W^{1/r}\).
For the second use \(M_2\le W^{r-1}\).

Set
\[
  X=M_1M_2d_0d_1,\qquad Y=CAB\beta W.
\]
Then \(X\ge C^2ABuv\) and
\[
  X-Y=CABd_1+CvA d_2+CuB d_1+d_1d_2>0.
\]
Apply the two-dimensional \(p\)-adic Subspace Theorem with
real forms \(X-Y,Y\) and coordinate forms at the finite palette
places, on the primitive pair obtained by dividing by the common
gcd. Normalizing by this gcd can only decrease the product of
the forms over the chosen places. The palette parts of \(X,Y\)
are at least \(X/(d_0d_1)\) and \(Y/(CAB\beta)\). Hence the form
product is at most
\[
  \beta d_0d_1
  \left(\frac{ABd_1}{uv}+\frac{A d_2}{u}
             +\frac{B d_1}{v}+\frac{d_1d_2}{Cuv}\right).
\]
When \(r<2-4\eta\), each term is at most a fixed negative power
of \(W\). The exponents for the second, third and fourth terms
are respectively bounded by
\[
  (r+2)\eta-\frac{1-\eta}{r},\qquad
  r-2+4\eta,\qquad (r+3)\eta-1 .
\]
The first term has the third exponent plus the negative exponent
of \(A/u\). Each displayed exponent is negative for the stated
range. For example at \(r=2-4\eta\), the first displayed exponent
is \((1-\eta)(4\eta-1/(2-4\eta))\le0\), using
\(4\eta(2-4\eta)\le1\), and the last is
\((1-\eta)(4\eta-1)<0\).
The positive primitive height is \(O(W^{r+2\eta})\), since
\(X\ll W^{r+2\eta}\) and \(Y<X\). The ratio \(X/Y\) tends to one
strictly from above by the same upper bound for the positive
difference. The Subspace Theorem would put an infinite sequence
of these primitive pairs in finitely many rational lines.
A line has at most one positive primitive integer point.
This proves finiteness of the short switches in this regime.

## Recovering the geometric threshold at small \(\eta\)

Now let \(0\le\eta\le1/11\) and \(r<2-2\eta\). Set
\(Z=M_2d_1^2\). The preceding identities give the more selective
positive difference
\[
  X-Y-Z=CABd_1+CvA d_2>0 .
\]
Use the three-dimensional \(p\)-adic Subspace Theorem on the
primitive triple, with real forms \(X-Y-Z,Y,Z\) and coordinate
forms at the palette primes. The palette part of \(Z\) is at
least \(Z/d_1^2\), so the form product is at most
\[
   \beta d_0d_1^3
   \left(\frac{ABd_1}{uv}+\frac{A d_2}{u}\right).
\]
For both terms use
\(M_1d_0^2/W\ll W^{-(1-2\eta)/r}\).
The first term also has a factor \(M_2d_1^5/W\); the second has
\(d_1^3d_2\). The two exponents of \(W\) are thus at most
\[
  r-2+5\eta-\frac{1-2\eta}{r}
      \quad\text{and}\quad
  (r+3)\eta-\frac{1-2\eta}{r}.
\]
At \(r=2-2\eta\) these are
\(3\eta-(1-2\eta)/(2-2\eta)\) and
\((5-2\eta)\eta-(1-2\eta)/(2-2\eta)\).
Both increase on \([0,1/11]\). At \(1/11\) they are
\(3/11-9/20\) and \(53/121-9/20\), both negative.
Thus the form product decays by a fixed power of \(W\). The
following projection argument rules out each fixed proper
subspace furnished by the theorem.

## Projecting a positive three-term difference

Let \(X,Y,Z\) be positive integers, with \(E=X-Y-Z>0\).
Let \(K_X,K_Y,K_Z\ge1\) bound the parts of the three integers
outside the palette. Suppose \(X\ll W^a\) for a fixed \(a\) and
\[
     K_XK_YK_Z E/X\ll W^{-c},\qquad c>0,\quad W\longrightarrow\infty.
\]
Then there is no infinite sequence of such triples. Indeed the
three-dimensional form product is bounded by the displayed
quantity and \(E/X\to0\). The Subspace Theorem puts a subsequence
in a fixed rational plane, which gives a rational relation
among \(E,Y,Z\). Including the primitive normalization does not
change the relation.

Pass to a further subsequence on which \(Y/X\) and \(Z/X\)
converge. If both limits are positive, all three coordinates
are comparable to \(X\). Choose a coordinate pair whose
projection is an isomorphism from the plane. On this pair
\(E\) is a fixed nonzero linear form. Choose one coordinate
independent of \(E\) as the second real form. At the palette
primes use the coordinate forms. The two-dimensional form
product is bounded by a constant times \(K_UK_V E/X\), where
\(U,V\) are the chosen coordinates. This is at most the original
bound up to constants. The two-dimensional theorem would put
the pairs on finitely many ratios, whereas their positive
ratio \(E/\max(U,V)\) tends to zero.

Otherwise exactly one of \(Y,Z\) is \(o(X)\), since their sum
is \(X-E\). If it is \(Z\), then the fixed relation among
\(E,Y,Z\) has zero coefficient on \(Y\), by division by \(X\)
and passage to the limit. Consequently \(E\) is a positive
fixed multiple of \(Z\). Use the pair \(X,Y\), with real forms
\(X-Y,Y\), noting that \(X-Y=Z+E\) is a fixed positive multiple
of \(E\). Their form product decays by the same bound, and
\((X-Y)/X\) is positive and tends to zero, again contradicting
finitely many resulting ratios. The case \(Y=o(X)\) interchanges
\(Y,Z\). This finishes the projection argument without a
height comparison between the two smaller coordinates.

The input in both dimensions is the
[p-adic Subspace Theorem](https://doi.org/10.1515/crll.1976.288.86).
The [Lean algebra check](FrontierSpineLedger.lean) verifies the
three-coordinate switch identity.

## From short switches to the spacing assertions

If a claimed limsup bound failed, every sufficiently late chosen
interval would be short for some \(r\) strictly below that bound.
The root counts would stabilize, turning those intervals into
unary updates. There are finitely many switches by the corresponding
form argument, so eventually the chosen intervals grow a single
path. The cuts are cofinal: \(d_i/W_i\to0\) forces their gains to
tend to \(R\), whereas omitting even one fixed ordinary vertex
forever gives a fixed positive deficit. The whole forest is thus
eventually one unary path, contradicting the
[reverse-state obstruction](limiting-forest-defect-spikes.md#one-growing-path-cannot-have-rational-gain-even-with-infinitely-many-charges).

The result applies to any stabilized rational \(3^{11}\) or
\(3^{19}\) limiting forest when such a nested sequence is available.
A sequence of finite Fermat endpoint cuts does not provide that
hypothesis by itself, because their supports are
[nonnested](fermat-finite-limit-disagreement.md).
