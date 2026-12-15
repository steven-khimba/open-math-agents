# An abundance charge for a Fermat row in a terminal SCC

The singleton argument in
[`erdos1052-fermat-origin-determinant-cancellation-new.md`](erdos1052-fermat-origin-determinant-cancellation-new.md)
uses the abundance left outside the reciprocal block to force a large
determinant.  Cross-transfers prevent the same conclusion from depending
only on the physical exponent at the Fermat row.  They do not destroy the
charge completely.  The adjugate row, the total component abundance, and
the actual exterior input at the Fermat column give a quantitative lower
bound for its **reduced adjugate denominator**.

In particular, for either Fermat base `257` or `65537`, one exterior copy
from the binary group rules out reduced denominator one in every terminal
strongly connected component disjoint from the reciprocal block.  Thus the
determinant is at least two.  More exterior input restores progressively
more of the singleton lower bound.

## Set-up

Let `S` be a terminal strongly connected component of repeated origins in
the compressed-supplier decomposition.  For `p,q in S`, put

\[
 V_{pq}=v_q(D_p),\qquad
 M=\operatorname{diag}(e_p)-V,\qquad
 \Delta=\det M>0.
\]

Let `c_p` and `A_p` be the dyadic cost and physical-row abundance of the
complete group rooted at `p`.  Write

\[
 H=\operatorname{adj}(M),\qquad
 b_s=(Hc)_s,\qquad
 g_s=\gcd(\Delta,b_s),\qquad
 h_s=\frac{\Delta}{g_s}.
\tag{1}
\]

The exterior input valuation at column `q` is

\[
 u_q=e_q-\sum_{p\in S}V_{pq}\ge0.
\tag{2}
\]

Assume that `s=2^r+1` is a Fermat prime in `S`, that `u_s>0`, and that the
whole component is disjoint from the ten-row reciprocal block.  The latter
block has abundance `2^18/225503`, so

\[
 A_S:=\prod_{q\in S}A_q
 <B:=\frac{225503}{2^{17}}<2.
\tag{3}
\]

The strict inequality is enough; no bound on the number of vertices,
cross-edges, simple descendants, or physical exponents is assumed.

## The weighted adjugate inequality

The terminal-component adjugate identity gives

\[
 b_s\log2-\Delta\log s
 =\sum_{q\in S}H_{sq}\log A_q>0.
\tag{4}
\]

Every entry in the `s`-row of `H` is nonnegative and
`H_{sq}<=H_{ss}`.  After division by `g_s`, (4) and (3) therefore give

\[
 \frac{2^{b_s/g_s}}{s^{h_s}}
 <B^{H_{ss}/g_s}.
\tag{5}
\]

Since `s=2^r+1` and the left side of (4) is positive, the integer
`b_s/g_s` is at least `r h_s+1`.  Hence

\[
 2\left(\frac{s-1}{s}\right)^{h_s}
 \le \frac{2^{b_s/g_s}}{s^{h_s}}.
\tag{6}
\]

There is an exact bound on the adjugate weight in (5).  The column sums of
`M` are the exterior valuations, so

\[
 \mathbf1^{\mathsf T}M=u^{\mathsf T}.
\]

Multiplying by `H` gives `u^T H=Delta 1^T`.  All entries are
nonnegative, and the `s`-term in column `s` yields

\[
 u_sH_{ss}\le\Delta,
 \qquad
 \frac{H_{ss}}{g_s}\le\frac{h_s}{u_s}.
\tag{7}
\]

Combining (5)--(7) proves

\[
 \boxed{
 2\left(\frac{s-1}{s}\right)^{h_s}
 <B^{h_s/u_s}.}
\tag{8}
\]

Equivalently,

\[
 \boxed{
 h_s>
 \frac{\log2}
 {\log(s/(s-1))+u_s^{-1}\log B}.}
\tag{9}
\]

This is a genuine multi-vertex statement.  It charges the reduced
denominator `h_s`, hence also `Delta`, after all self-returns and
cross-transfers have been cancelled.

## Consequences for the two Fermat rows

For `s=257` or `65537`, the right side of (9) is greater than one whenever
`u_s>=1`.  Thus

\[
 \boxed{h_s\ge2\quad\hbox{and hence}\quad\Delta\ge2.}
\tag{10}
\]

The following integer lower bounds illustrate how exterior funding restores
the singleton charge.

\[
\begin{array}{c|c|c}
s&\text{assumption on }u_s&\text{forced }h_s\\ \hline
257&u_s\ge1&h_s\ge2\\
257&u_s\ge8&h_s\ge10\\
257&u_s\ge38&h_s\ge39\\
65537&u_s\ge1&h_s\ge2\\
65537&u_s\ge8&h_s\ge11\\
65537&u_s\ge9867&h_s\ge9868
\end{array}
\tag{11}
\]

There is also a clean relative form.  If `u_s>=h_s`, then (7) gives
`H_{ss}/g_s<=1`, and (5)--(6) recover the same scalar inequality as in
the singleton argument, now for the reduced denominator:

\[
 2\left(\frac{s-1}{s}\right)^{h_s}<B.
\tag{12}
\]

Consequently `h_s>=39` at `257` and `h_s>=9868` at `65537` under this
additional comparison.  In a singleton component `u_s=Delta` and
`h_s=Delta/g_s<=u_s`, so the comparison holds; equality with `h_s` need
not hold when `g_s>1`.

At the reciprocal phase `a=6120`, the binary seed supplies one copy of
`257`.  If the resulting `257` origin lies in a terminal SCC disjoint from
the reciprocal block, then its total exterior valuation satisfies
`u_257>=1`; (10) applies even when the SCC has arbitrarily many other
vertices.  This is weaker than the singleton bound `39`, but it excludes
the complete reduced-denominator cancellation left open by the exponent
phase alone.

## Why the exterior valuation is essential

The component abundance only bounds the weighted product in (4).  The
diagonal adjugate weight can grow when the backwards supply chain revisits
`s`.  Identity (7) is the mechanism limiting those revisits, and it weakens
precisely when `u_s` is small.  With just one exterior copy, (9) generally
forces only a constant lower bound even if the physical exponent of `s` is
divisible by a huge power of two.

Thus global abundance does extend beyond singleton components, but it does
not by itself recover a lower bound proportional to the Fermat exponent.
Further progress needs either a lower bound on `u_s`, a comparison such as
`u_s>=h_s`, or actual successor arithmetic controlling the diagonal Green
weight `H_{ss}/Delta`.

## Scope

The proof uses the actual complete compressed groups of a hypothetical
unitary perfect number and the standard terminal-SCC matrix identities.  It
does not assert that every phase-forced Fermat origin is terminal or disjoint
from the reciprocal block.  The numerical conclusions are conditional on
those hypotheses and on positive exterior input at the Fermat column.

[`erdos1052-fermat-multivertex-abundance-charge-replay.py`](erdos1052-fermat-multivertex-abundance-charge-replay.py)
checks the rational reciprocal-block constant and every numerical threshold
in (11)--(12).
