# A rational ordinary forest needs a thick numerical frontier

Consider an infinite ordinary simple-prime forest with rational total
gain \(R=\alpha/\beta\), unique suppliers, and a fixed finite palette
\(\mathcal S\) of binary and repeated factors. The palette may receive
infinitely many factors. At a numerical cut through an ordinary
label \(x\), let \(W(x)\) be the product of binary and repeated
receipts and \(Q(x)\) the product of the cut's ordinary roots. The
largest root is \(x\), and the cut gain is \(W(x)/Q(x)\).

Then
\[
  \limsup_{x\to\infty}\frac{\log W(x)}{\log x}
      \ge \varphi=\frac{1+\sqrt5}{2}.
\]
Thus infinitely late frontiers have other-root logarithmic mass at
least \((\varphi-1-o(1))\log x\) besides their largest root \(x\).
In particular, if the number of roots is bounded by \(K\), the
second-largest root is at least
\(x^{(\varphi-1)/(K-1)-o(1)}\) at arbitrarily late cuts. These
conclusions hold for stabilized rational limits in the fixed-core
\(3^{11}\) and \(3^{19}\) branches.

## Uniform tail and integer spacing

Write \(s=|\mathcal S|\). The number of leaves up to \(X\) is
\(O_{\mathcal S}((1+\log X)^s)\), since the leaf shift \(p+1\)
is an \(\mathcal S\)-smooth integer and its exponents are
bounded by \(O(\log X)\). Every vertex above a numerical cut
lies on an upward path from a leaf. For a leaf below the cut,
the path segment above the cut starts at label at least \(X\).
Its log gain is at most \(2/(X-1)\) by the doubling-minus-one
path bound. For leaves above the cut, group their starting
labels into dyadic shells \([2^jX,2^{j+1}X)\) and use the same
bound at each starting label. Since
\[
  \sum_{j\ge0}2^{-j}(1+\log X+j)^s
      =O_s((1+\log X)^s),
\]
the full log-gain tail at labels at least \(X\) is
\(O_{\mathcal S}((1+\log X)^s/X)\). Overlap in the path cover
only enlarges this upper bound.

If \(y\) is the smallest label after the cut at \(x\), the
integer defect \(d=\alpha Q(x)-\beta W(x)>0\) therefore obeys
\[
    1\le d\ll_{\mathcal S,R}
             \frac{W(x)(1+\log y)^s}{y}.
\]
In particular \(\log y\le(1+o(1))\log W(x)\).

## The lower bound \(\varphi\)

Suppose some \(L<\varphi\) bounds the late ratios from above.
A new leaf at \(y\) satisfies \(W(y)=W(x)(y+1)\), giving
\(\log W(y)/\log y\ge2-o(1)\). That is impossible here, so
there are only finitely many leaves. Every ordinary fork
decreases the root count, so after finitely many more steps
all updates are unary on finitely many paths.

The [one-ray theorem](limiting-forest-defect-spikes.md#one-growing-path-cannot-have-rational-gain-even-with-infinitely-many-charges)
rules out a single eventual growing path. There must therefore
be infinitely many switches between paths. Immediately before
a switch, the largest root \(x\) remains a root when the next
label \(y\) updates a different path. Thus \(W(y)\ge Q(y)\ge xy\).
The bound \(W(y)\le y^L\) gives \(\log x\le(L-1)\log y\).
Together with \(\log y\le(L+o(1))\log x\), this implies
\(1\le L(L-1)+o(1)\), a contradiction. Finally \(\log Q\) and
\(\log W\) differ by \(O(1)\) because the cut gain lies in \([1,R]\).
This gives the other-root assertions.

## Bounded-scale witnesses in finite Fermat packets

Fix either of the \(3^{11}\) and \(3^{19}\) Fermat cores, a cutoff
\(B\), and a real \(0<\rho<\varphi-1\). There is a finite
\(Z=Z(B,\rho,\text{core})\) such that every sufficiently large
finite witness in that core has a numerical cut at some \(x\)
in \([B,Z]\) with
\[
     Q(x)\ge x^{1+\rho}.
\]
If this failed, choose witnesses at unbounded \(t\) with no such
cut through cutoffs tending to infinity. Pass to a stabilized
ordinary limit. The [uniform gain limit](limit-abundance.txt)
gives its rational target, and it is infinite. Indeed a finite
binary support of that gain would have a nontrivial ordinary
root denominator, whereas the fixed-core target has no such
ordinary prime factor. Every finite numerical cut of the limit
is eventually the same cut in the approximating witnesses.
It would therefore obey \(Q(x)<x^{1+\rho}\) for all its labels
\(x\ge B\), contrary to the frontier bound. Iterating this
statement with disjoint windows gives any fixed number of
bounded-scale witnesses for all sufficiently large \(t\).
This argument is qualitative in the choice of the cutoffs.

## Stronger bound for exactly two eventually growing paths

If the eventual forest consists of exactly two growing unary paths
and finitely many fixed components, then
\[
   \limsup_{x\to\infty}\frac{\log W(x)}{\log x}\ge\frac{67}{40}.
\]
To prove this, assume a late ratio bound
\(\varphi\le L<67/40\), and set
\(m=L-1<27/40\), \(k=(2-L)/(L-1)>13/27\).
Use the cuts immediately before a switch. Let \(h_i\) be the
logarithm of the largest root at the \(i\)-th of these cuts,
and let \(W_i,d_i\) be its exact numerator and defect.
The other growing root is the largest root from the preceding
switch cut, since the paths alternate. Consequently
\[
   \log W_i=h_i+h_{i-1}+O(1).
\]
The first new label after the switch cut has log at least
\(h_i/(L-1)\) by the retained-root product argument. The
integer-spacing bound now gives
\[
  \log d_i\le h_{i-1}-k h_i+o(h_i),
  \qquad
  k-o(1)\le h_{i-1}/h_i\le m.
\]
All neighboring logarithmic heights are comparable.

Use the notation \(A,B,M_1,M_2,X,Y,Z\) from the
[three-dimensional switch argument](limiting-forest-growing-defect-spacing.md#recovering-the-geometric-threshold-at-small-eta),
with the middle cut indexed by \(i\). In particular
\(Z=M_2d_i^2\) and
\(X-Y-Z=CABd_i+CvA d_{i+1}>0\).
The ledgers and the preceding defect inequalities give, up
to \(o(h_i)\) in logarithms,
\[
\begin{aligned}
 \log M_1&=h_i-h_{i-2}+O(1),&
 \log M_2&=h_{i+1}-h_{i-1}+O(1),\\
 \log(A/u)&\le-(1+k)h_{i-1}+o(h_i),&
 \log(B/v)&\le h_{i+1}-(1+k)h_i-h_{i-1}+o(h_i).
\end{aligned}
\]
The two terms in the three-dimensional form product have
logarithms bounded, up to \(o(h_i)\), by
\[
\begin{aligned}
 h_{i+1}+h_{i-2}+(2-2k)h_{i-1}-(1+5k)h_i,\\
 h_{i-2}+(2-2k)h_{i-1}+(1-3k)h_i-kh_{i+1}.
\end{aligned}
\]
Let \(M=27/40\) and \(K=13/27\). Using \(m\le M\), \(k\ge K\)
and the height ratios above bounds the coefficients of \(h_i\)
in these expressions, before the \(o(h_i)\) term, by
\[
\begin{aligned}
  1/K+M(M+2-2K)-1-5K&=-98201/561600,\\
  M(M+2-2K)+1-3K-K/M&=-2479/1166400.
\end{aligned}
\]
The height is \(\exp(O(h_i))\). The
[positive-difference projection argument](limiting-forest-growing-defect-spacing.md#projecting-a-positive-three-term-difference)
therefore rules out these infinitely many switches and proves
the bound \(67/40\).
