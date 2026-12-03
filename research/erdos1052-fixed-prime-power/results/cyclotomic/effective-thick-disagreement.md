# A finite deadline for a thin disagreement frontier

Compare two ordinary supplier forests with the same finite palette
of repeated odd recipients. Each has gain at most 2, unique ordinary
suppliers, distinct prime labels, and at most \(e\) vertices with a
positive odd delivery. They can be finite or infinite. Write
\(\delta\) for the absolute difference of their full log gains.

At a numerical cut, write \(R_1,R_2\) for the products of the
divergent roots on each side, as in the
[exact disagreement ratio](finite-limit-disagreement-frontier.md).
Fix a rational \(1<L<\varphi\). Given a differing label \(x_0\)
beyond an effective constant depending only on \(e,L\), there is
an effective cutoff \(Z=Z(x_0,e,L)\) with the following property.
If \(\delta\le Z^{-2}\), some differing label \(x\) in
\([x_0,Z]\) satisfies
\[
             R_1(x)R_2(x)>x^L.
\]
There is no bound on the number of common or divergent ordinary
leaves. The proof does not depend on nesting either of the
forests into the other.

## A thin interval is one-sided and unary in the divergent graph

Write \(U(X)\) for the uniform log tail bound
\[
    U(X)=\frac{2\log_2(X+1)+4e+10}{X-1}
\]
proved in the [finite spine argument](effective-thick-frontier-cut.md).
At each differing cut, the rational prefix gain ratio has height
at most \(2R_1R_2\), and differs from 1. Its absolute log is therefore
at least \(1/(2R_1R_2)\). Between consecutive differing labels
\(x<y\), any common labels cancel in this ratio. Its difference
from the full log ratio is bounded by the log tails of the two
forests, hence by \(2U(y)\).

Choose a rational \(L_1\) with \(L<L_1<1/(L-1)\). If the two
divergent root products obey \(R_1(x)R_2(x)\le x^L\), the next
differing label \(y\le Z\) cannot be at least \(x^{L_1}\) once
\(x_0\) is large enough. Otherwise one would have
\[
    \frac1{2x^L}\le\delta+2U(y)
           \le x^{-2L_1}+2U(x^{L_1}),
\]
contrary to \(L_1>L\). The choice of \(x_0\) is effective as in
the finite spine argument. If \(y\) does not consume \(x\) on the
same side, then \(x,y\) are both divergent roots at the cut
through \(y\). A common parent cannot consume a divergent
vertex. Thinness at \(y\) would give \(xy\le y^L\), contradicting
\(y<x^{L_1}\).

Consequently, a thin interval through \(Z\) has all of its new
differing labels on the side of \(x_0\) and on one upward path.
Each update directly consumes the preceding differing label.
Other ordinary children at an update can be common labels;
their presence is allowed.

## The exact one-path ledger despite common children

Use the prefix gain ratio \(V(x)\) with the growing side in its
numerator. At the cut \(x_0\), its reduced denominator is divisible
by \(x_0\) itself, because \(x_0\) is divergent and is the largest
differing label. In the exact discrepancy formula it cannot
cancel with a shared child, an opposite-side divergent root, or
a palette factor. Write the denominator as \(C x_0\).
Thinness gives \(C\le2x_0^{L-1}\).

Keep the constant \(C\) in subsequent denominators without
performing any new reduction. If \(x\) is updated to \(y=Mx-1\),
the ratio multiplies by \((y+1)/y=Mx/y\). Thus
\[
   V(x)=N/(Cx),\qquad V(y)=MN/(Cy),\qquad
   d(x)=Cx-N,\qquad d(y)=M d(x)-C.
\]
The full multiplier \(M\) includes all side children of \(y\)
along with its binary and repeated factors.

Set \(E(Z)=2(Z^{-2}+U(Z))\), and take \(Z\) large enough for
\(Z^{-2}+U(Z)\le1/2\). The ratio between the full gain ratio
and its cut at \(x\) consists of the visible growing-side
path and a signed unseen ratio beyond \(Z\). In the direction
decreasing \(V\), the unseen log ratio has magnitude at most
\(U(Z)\). Since the visible gain factors are at least one,
\[
   V(x)\le\exp(\delta+U(Z))\le1+E(Z).
\]
Thus if \(C x E(Z)<1\), integrality of \(N-Cx\) forces
\(V(x)<1\); equality would imply equal prefixes. On the other
hand the visible path above \(x\) has gain at most \(x/(x-1)\),
and the unseen signed ratio together with the total-gain
correction has factor at most \(1+E(Z)\). Therefore
\[
    1/V(x)\le\frac{x}{x-1}(1+E(Z)),\qquad
    1\le d(x)\le C+C x E(Z)<C+1 .
\]
In particular \(1\le d(x)\le C\).

Whenever both endpoint cuts have this bound, \(M\le2C\).
All side children at such a step have label at most \(C\)
because \(M\) is even. By increasing the effective lower
threshold for \(x_0\), assume \(2x_0^{L-1}<x_0\).
Then any such side child already lies in the original numerical
cut through \(x_0\). It must have been one of its roots, since
it has not yet been consumed in that forest. There are at most
\(\lceil\log_2(x_0+1)\rceil+e\) such roots, by taking a distinct
leaf for each. Thus the number of steps with any side child
or positive odd delivery is at most
\[
                   A_0=\lceil\log_2(x_0+1)\rceil+2e .
\]

## An explicit termination bound

Use \(C_0=\lceil2x_0^{L-1}\rceil\). Between exceptional steps the
multiplier is a power of 2. The ledger \(d'=M d-C\), with both
states in \([1,C]\), uniquely determines \(M\) and the next state.
The [finite spine run argument](effective-thick-frontier-cut.md#a-computable-deadline)
then bounds any neutral run starting at label at most \(H\) by
\[
              K(H)=C_0+C_0(2C_0)^{C_0}H+1 .
\]
Indeed a repeated state yields an affine period of length at most
\(C_0\); iteration modulo its first ordinary prime returns to
zero and forces compositeness. All steps satisfying the state
bound grow by a factor at most \(2C_0\).

Starting at \(H_0=x_0\), set
\[
   H_{j+1}=(2C_0)^{\,K(H_j)+1}H_j\qquad(0\le j\le A_0),
   \qquad H=H_{A_0+1}.
\]
Choose \(Y>H\) so \(2C_0H(2U(Y)+Y^{-2})<1\). Choose \(Z\ge Y\)
large enough that \(C_0 Y E(Z)<1\) and the exponential estimate
above applies. These choices can be made using dyadic cutoffs
and rational upper bounds on \(U\).

Under a thin interval assumption, at any encountered differing
cut with \(x\le H\), the ratio \(N/(Cx)\) has height at most
\(2C_0H\). There must be a next differing label at most \(Y\):
otherwise the total log ratio could differ from the current one
by at most \(2U(Y)\), contradicting the rational gap and
\(\delta\le Z^{-2}\). All encountered labels through \(Y\) have
\(1\le d\le C\). The recursion now forces successive exceptional
steps, bounded in number by \(A_0\), or a neutral run beyond its
affine-period deadline. Both options cannot continue through
all \(A_0+1\) allotted runs. This proves the claimed thick
disagreement cutoff.

For identical total gains and differing supports, there must
be infinitely many differing labels. Otherwise the ratio at
the last disagreement would equal the full ratio, which is 1,
contrary to its exact nontriviality. The theorem then yields
thick disagreement frontiers at arbitrarily late labels.
For a finite Fermat packet versus its limit
it is a conditional exclusion at a prescribed starting
discrepancy: the normalization must be below the computed
\(Z^{-2}\). The [first-turnover result](fermat-first-disagreement-turnover.md)
gives an unconditional near-quadratic frontier at the first
opposite-side disagreement in that particular comparison.
