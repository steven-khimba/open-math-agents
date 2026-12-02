# Small return sites below a shifted cut

Let \(p^E\) be an odd repeated origin, and \(z\mid p^E+1\)
a simple root. Follow a simple path from \(z\) to a vertex
and keep any nonempty collection of its immediate simple
child trees. Write \(Z\) for the product of those child
roots. Fold the other output and all side branches along
the path into the exact even multipliers. Composition,
including the step to the product \(Z\), gives
\[
  z=MZ-V,\qquad 0<V<M,\qquad
  Q=(p^E+1)/z,\qquad c=1+QV.
\]
In particular \(Z\mid p^E+c\). Write \(U=v_p(M)\) for
the sum returned directly to \(p\) by the vertices of
the path, including the branching vertex. All factors of
\(Z\) are simple primes distinct from \(p\), so they
contribute no \(p\)-valuation to these multipliers.

Suppose the retained forest returns \(H>0\) to \(p\)
and has total dyadic cost \(C\). Set \(D=E-H\) and
let \(h_{\min}\) be its least positive return.
If \(c\le p^H/2\), then
\[
 h_{\min}\le D-U+\lfloor\log_p(2C)\rfloor.                \tag{1}
\]
The term \(D-U\) consists of the genuine external
deficit of the source plus returns in all the parts
of its forest discarded above or outside the cut.
In particular the bound does not charge the ancestral
return \(U\) to the retained forest.

## Leading-value error and the quotient modulo \(p^D\)

Fold any subtree with no return to \(p\) into its actual
root value. Each remaining vertex \(v\) has equation
\[
 F_v(X)=a_vX^{h_v}\prod_w F_w(X)-1,\qquad F_v(p)=v,
\]
where \(a_v\ge2\) is even and prime to \(p\).
Let \(A_v p^{H_v}\) be its leading term evaluated at
\(p\), and \(A p^H\) the product of these leading terms
at the roots. Write \(Z=A p^H(1-\delta)\).
At a vertex the local relative error is at most the sum
of its children's errors plus \(1/(A_vp^{H_v})\), since
\[
 \frac{F_v(p)}{A_vp^{H_v}}
    =\prod_w\frac{F_w(p)}{A_wp^{H_w}}-\frac1{A_vp^{H_v}}.
\]
All evaluations are positive and smaller than their
leading terms. Each surviving vertex has at least one
positive \(p\)-return below or at it, and every leading term
is at least \(2p^{h_{\min}}\). Thus
\(\delta\le C/(2p^{h_{\min}})\). There is also the bound
\(\delta\le\sum_{h_v>0}p^{-h_v}\). Assign every
surviving vertex to a returning site below or at it.
The leading values along a path at least double as one
moves upward, and the leading value at the site is at
least \(2p^{h_v}\). Sum the resulting geometric series
separately for the assigned vertices of each site.

The quotient
\[
  k=\frac{A c+p^D(Ap^H-Z)}{Z}
\]
is a positive integer because \(Z\mid p^E+c\).
Write \(\theta=c/p^H\). Then
\[
  \delta=\frac{k-\theta}{p^D+k},\qquad
  kZ\equiv Ac\pmod{p^D}.                              \tag{2}
\]
The source group has positive external deficit, since
its odd output to the other groups and its cost give
the exact abundance relation with an even cofactor.
Thus \(H+U<E\), so \(D>U\).
Moreover
\[
 cz=z+QVz\equiv z+V=MZ\pmod{p^D}.
\]
It follows that \(v_p(c)=U\), as both \(z\) and \(Z\)
are units at \(p\) and \(U<D\). Since \(p\nmid A\),
equation (2) forces \(v_p(k)=U\), in particular
\(k\ge p^U\). The function \((k-\theta)/(p^D+k)\)
increases with \(k\). Hence
\[
 \min\left(\sum_{h_v>0}p^{-h_v},\frac{C}{2p^{h_{\min}}}\right)
   \ge \frac{p^U-\theta}{p^D+p^U}.
\]
For \(\theta\le1/2\) the right-hand side is at least
\(p^{U-D}/4\). Combining with the cost bound gives
\(p^{h_{\min}}\le 2C p^{D-U}\), proving (1).

This is a constraint on each retained cut, regardless
of its width. It does not force the small-return sites
found at nested cuts to be distinct. A small descendant
on the continuing branch can satisfy more than one
of the inequalities.

The [arithmetic replay](erdos1052-shifted-forest-return.py) checks the affine shift and the lifted quotient on exact successor paths.
