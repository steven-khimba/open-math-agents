# A density condition for rational gain in a neutral forest

Consider infinitely many finite ordinary root components, with
no \(q\)-charge in any of them and with distinct ordinary
primes. Their upward suppliers are unique. Write the ordinary
shift at \(v\) as
\[
 p_v+1=2^{b_v}\prod_{w\text{ child of }v}p_w,\qquad b_v\ge1,
\]
and let \(B_v\) be the sum of the \(b\)'s over the subtree at
\(v\). In particular, if \(v\) is a leaf, then
\(p_v=2^{B_v}-1\), so distinct leaves have distinct exponents.
Assume the infinite product of the ordinary gains is rational.

Cut off any finite list of whole components. Let \(S\) be the
sum of the dyadic spans \(B_v\) of their roots, and let \(h\)
be the smallest leaf exponent among the remaining components.
For large \(h\), the following hold.

- \(S\ge h-O(\log h)\).
- The set of sums, with nonnegative integer multiplicities, of
  the remaining vertex spans \(B_v\) has at least
  \(c h/\log h\) distinct members in \([S,2S]\).
- If \(S\le C h\) for a fixed \(C\), then the remaining forest
  has at least
  \[
    c_C(h/\log h)^{1/\lceil2C\rceil}
  \]
  vertices of subtree span at most \(2S\).

The constants can depend on the fixed rational gain. These
conditions allow arbitrary component size and depth.

## Positive generating functions indexed by subtrees

Define a polynomial for each finite subtree recursively by
\[
 P_v(z)=\prod_w P_w(z)-z^{B_v}.
\]
It has constant term 1. Substitution at \(z=1/2\) gives
\(P_v(1/2)=p_v/2^{B_v}\) by the shift identity.
Its reciprocal has a formal expansion
\[
 \frac1{P_v(z)}
 =\prod_w\frac1{P_w(z)}
   \sum_{\ell\ge0}\left(z^{B_v}\prod_w\frac1{P_w(z)}\right)^\ell .
\]
Thus all coefficients of the reciprocal are nonnegative
integers supported on nonnegative sums of the subtree spans.
This avoids binary borrowing in an expression for the root's
absolute deficit. For example, a two-leaf root has
\(P_v(z)=1-z^{b_1}-z^{b_2}+z^{b_1+b_2}-z^{B_v}\);
its reciprocal still uses only the three span generators
\(b_1,b_2,B_v\).

For real \(0<z<1\), cover the remaining forest by paths upward
from its leaves, allowing overlaps. Along every such path the
subtree span increases by at least 1 each step. Since all leaf
exponents are distinct and at least \(h\), this gives
\[
 T(z):=\sum_{\text{remaining vertices }v} z^{B_v}
 \le \frac{z^h}{(1-z)^2}.
\]
In particular only finitely many remaining vertices can have
span at most any fixed integer.

Set \(\varepsilon=4\log_2 h/h\) and \(z_0=2^{-\varepsilon}\).
Then \(T(z_0)<1/2\) for large \(h\).
In a finite subtree at \(v\), put \(T_v=\sum_{u}z_0^{B_u}\)
over its vertices. By induction
\(1-T_v\le P_v(z_0)\le1\). The lower bound follows from
\(\prod_w(1-T_w)\ge1-\sum_w T_w\), then subtracting
\(z_0^{B_v}\). This one-root inequality is
[checked in Lean](NeutralForestSeries.lean). The upper bound
follows since all child factors are positive and at most 1.
The geometric series for each reciprocal consequently
converges at \(z_0\). The product \(F(z)\) of the reciprocals
over the remaining component roots has nonnegative integer
coefficients and \(F(z_0)\le(1-T(z_0))^{-1}\le2\).
This follows first for finite products and then by monotone
convergence. Its nonzero coefficients have degrees in the
additive set asserted above, and \(F\) has infinitely many
nonzero coefficients since even one of its last geometric
series produces arbitrarily large degrees.

## Dyadic separation forces support in every long interval

Write the rational full gain as \(A/D\) in lowest terms,
with \(A,D\) positive integers. If \(P\) is the product
of the removed component roots, their gain is \(2^S/P\).
Thus \(D 2^S F(1/2)=AP\) is an integer.

Take an integer \(u\ge S\), and suppose the next supported
degree of \(F\) above \(u\) is \(u+G\). The truncation
through \(u\), multiplied by \(D2^S\), has denominator dividing
\(2^{u-S}\). Its strictly positive difference from the integer
\(AP\) is at least \(2^{S-u}\). Nonnegativity of the series
coefficients gives an upper bound by rescaling at \(z_0\):
\[
 2^{S-u}\le D2^S\cdot 2^{-(1-\varepsilon)(u+G)}F(z_0)
 \le 2D\,2^{S-(1-\varepsilon)(u+G)} .
\]
In particular \((1-\varepsilon)G\le\varepsilon u+\log_2(2D)\).
If \(S<h\), taking \(u=S\) and using the first possible
nonconstant degree \(h\) gives \(S\ge h-O(\log h)\).
Over \(S\le u\le2S\) the upper bound on a support gap is
\(O(1+S\log h/h)\). This yields at least
\(\Omega(h/\log h)\) supported degrees in \([S,2S]\).

If \(S\le Ch\), each supported degree at most \(2S\)
uses at most \(\lceil2C\rceil\) factors from the
vertex-span set, with repetition. With \(N\) vertices at
that scale the number of possible multisets is at most
\(\binom{N+\lceil2C\rceil}{\lceil2C\rceil}\).
Comparing to the number of required degrees proves the
polynomial lower bound on \(N\).

## A consequence for sparse leaves

Order the components by their least leaf exponent. Suppose
their root spans are bounded by a fixed multiple of this
least exponent, and the complete list of leaf exponents
eventually grows by a fixed multiplicative factor greater
than 1 at each step. Then \(S=O(h)\), and only a bounded
number of the remaining leaves have exponents below \(2S\).
Every vertex of span at most \(2S\) is above such a leaf.
The polynomial lower bound on their number forces at least
one remaining component to have a leaf-to-root path of
length \(\gg (h/\log h)^\eta\) for a fixed \(\eta>0\).
In particular, eventually polylogarithmic depth in the
least leaf exponent cannot coexist with these hypotheses
and rational gain.

For a prime-forest limit, the result applies if all
components are finite. There are only finitely many
charged components, and removing them divides the gain
by a finite rational number. An infinite limit with only
finite components must therefore have infinitely many
neutral components subject to the condition above.
It can still have denser leaf exponents or sufficiently
long paths. This argument also allows the original limit
to have infinite components, which lie outside the
finite-component hypothesis.
