# Uniform outer-layer constraint

## Theorem

In the minimal \(D=23\) cover, assume the homogeneous binary radical
hypothesis supplies

\[
W=F^2D^3,\qquad 2\deg F+3\deg D=4n,\qquad \deg D\ge4,
\]

with the two coefficient gaps. Give roots of \(F,D\) weights \(2,3\).
In the outermost negative-valuation layer, group roots by their distinct
nonzero residues \(\beta_i\), and let \(c_i\) be each aggregate weight.
Then

\[
23\mid c_i,\qquad
M:=\sum_i c_i=23k,\qquad n\le M\le2n.                 \tag{1}
\]

This holds for arbitrary \(n\), including \(23\mid n\).

## Proof

No Hensel choice of a \(2n\)-th root is needed. Work with the original monic
factors, whose extreme coefficients are units. Algebraic unit scaling is
valuation-neutral; field automorphisms are isometries; and conjugation
followed by the original inverse-coordinate map pairs positive and negative
root valuations.

Newton's identities and the lower gap give

\[
\sum_r w_r r^j=0\qquad(1\le j<n).
\]

Scale the outermost layer to units in a finite extension and reduce. Smaller
roots disappear, leaving

\[
\sum_{i=1}^g c_i\beta_i^j=0
\quad\text{in }\overline{\mathbf F}_{23},\qquad1\le j<n.       \tag{2}
\]

Inversion pairing bounds the outer weight by \(2n\). Since each group has
weight at least two, \(g\le n\). If \(g<n\), the equations for
\(j=1,\ldots,g\) form a Vandermonde system times the nonzero diagonal
\(\operatorname{diag}(\beta_i)\). Hence every \(c_i\) is zero in
characteristic 23.

If \(g=n\), then \(2n\le\sum c_i\le2n\), so every \(c_i=2\). The outer layer
has weight \(2n\) and consists only of \(F\)-roots. Its inverse partner has
weight \(2n\) too. They exhaust total weight \(4n\), leaving no \(D\)-roots,
contrary to \(\deg D\ge4\). Thus \(g<n\), proving \(23\mid c_i\).

For the remaining bounds, read the Newton polygon from its monic endpoint
\((4n,0)\). If a negative slope exists, the upper gap puts the other endpoint
at horizontal index at most \(3n\). Its length \(M\), the outermost weighted
root count, is at least \(n\). Inversion gives \(M\le2n\), completing (1).

## Consequences

For \(12\le n\le22\), a nonunit layer must have \(M=23\). For
\(24\le n\le34\), it must have \(M=46\), hence either one residue group of
weight 46 or two of weight 23. In general

\[
\left\lceil n/23\right\rceil\le k\le\left\lfloor2n/23\right\rfloor.
\]

Further valuation-denominator and inertia consequences for \(24\le n\le34\)
are in [dec16-outer-polygon.md](dec16-outer-polygon.md).

Repeated reduced moments do not imply \(23^2\mid c_i\). Ten \(F\)-roots and
one \(D\)-root at one residue centre have weight \(23\), and every reduced
moment is \(23\beta^j=0\), although \(23^2\nmid23\). Higher divisibility is
coupled to centred jets and intervening valuation layers.

## Remaining gap

The missing uniform step is to turn a weight-\(23k\) residue block into an
exact characteristic-zero composition or descent, or to show that a block
containing \(D\)-roots makes the cube core too large. The new LTS reduction
2619917 does not remove this gap: this work is in its \(v=23\) subfamily,
and 23 already is squarefree, is \(7\pmod8\), and is not divisible by three.
The global noIntervening condition remains separate.
