# Removing fractional lower layers in degrees 24 through 34

## Result

Assume the fixed-cover and homogeneous radical hypotheses of
[dec16-uniform-newton-layers.md](dec16-uniform-newton-layers.md). Let
\(24\le n\le34\), and suppose the outermost nonunit valuation is integral.
Then every outer-layer configuration containing \(D\)-roots is excluded
except this shape:

- \(\deg D=4\);
- the outer layer has two residue groups, each with ten \(F\)-roots and one
  \(D\)-root;
- for \(n\ge25\), exactly \(n-23\) distinct \(F\)-roots lie strictly below
  the outer layer and use all remaining negative weight.

At \(n=24\), the same two outer groups remain, with zero or one intervening
negative root. A one-group weight-46 layer containing \(D\)-roots is
impossible throughout the range.

## Annihilating near layers

Scale the integral outer valuation to zero. Let the near roots have scaled
valuation strictly between zero and one, without multiplicity, and put

\[
H(Z)=\prod_{\gamma\ {\rm near}}(Z-\gamma),\qquad m=\deg H.
\]

The set is Galois invariant, so \(H\in K[Z]\). Every nonleading coefficient
has positive integral ground-field valuation. Thus

\[
H(Z)\equiv Z^m\pmod\pi,\qquad \pi=\sqrt{23}.             \tag{1}
\]

The outer and inverse layers use weight 92. Remaining negative weight is at
most \(2n-46\), and each distinct root has weight at least two, so

\[
m\le n-23.                                               \tag{2}
\]

Multiplication by \(H\) kills every near root exactly. Roots below them are
divisible by \(\pi\); when \(m>0\), (1) supplies another factor \(\pi\).

## Hermite budget

For an outer group with \(a\) roots from \(F\) and \(b\) from \(D\), put

\[
h=\max(a,b),\qquad H_2=\max(h,2\min(a,b)).
\]

The centred calculation of [outside.md](outside.md) bounds its functional
jets by \(h\) modulo \(\pi^2\), and, after first-stage vanishing, by \(H_2\)
modulo \(\pi^3\).

Use the Chinese remainder theorem to choose \(P\) with the required jet of
\(H^{-1}\) at one outer centre, zero jets at the others, and a factor \(Z^2\).
Then \(HP\) is supported on powers \(2,\ldots,n-1\) if

\[
m+2+\sum_i(h_i+1)\le n.                                 \tag{3}
\]

This gives first-stage vanishing. If \(m>0\), the same \(Z^2\) factor works
modulo \(\pi^3\), with budget

\[
m+2+\sum_i(H_{2,i}+1)\le n.                             \tag{4}
\]

If \(m=0\), use \(Z^3\) and replace 2 by 3. When this holds, the isolated
outer functional equals 23 or 46 modulo \(\pi^3\), a contradiction.

## Exhausting allocations

For one group of weight 46 with \(b>0\):

\[
\begin{array}{c|rrrrrrr}
b&2&4&6&8&10&12&14\\ \hline
a&20&17&14&11&8&5&2\\
H_2&20&17&14&16&16&12&14.
\end{array}
\]

Equations (2)--(4) eliminate every row. The largest budget is \((20,2)\):
if \(m>0\), it is at most \((n-23)+2+21=n\); if \(m=0\), it is
\(3+21=24\le n\).

For a weight-23 group:

\[
\begin{array}{c|rrrr}
(a,b)&(10,1)&(7,3)&(4,5)&(1,7)\\ \hline
H_2&10&7&8&7.
\end{array}
\]

For two groups, every pair except two copies of \((10,1)\) has
\(\sum(H_2+1)\le20\), so (4) follows from (2). For the exceptional pair the
sum is 22. It is eliminated unless \(m=n-23\) for \(n\ge25\). At \(n=24\),
both \(m=0\) and \(m=1\) evade the strict budget.

In every survivor, remaining negative weight is maximal and carried by
simple \(F\)-roots. Inversion supplies the positive partner. The two outer
groups and their inverse partners give exactly four \(D\)-roots; total
weight leaves no unit \(D\)-roots. Hence \(\deg D=4\).

## Remaining case

The sole integral-slope obstruction in degrees 24 through 34 is a
degree-four odd part with two outer \((10,1)\) groups. The next target is to
derive a common-product pairing of its four \(D\)-roots and invoke the
reflection exclusion, or prove that this two-group configuration cannot
lift. Half-integral slopes remain subject to the opposite-group inertia
constraint in [dec16-outer-polygon.md](dec16-outer-polygon.md).
