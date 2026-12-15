# The Fermat abundance charge survives through the whole forward closure

The multi-vertex abundance charge does not require the forced Fermat origin
to lie in a terminal strongly connected component.  Starting from that
origin, include **every** repeated origin reachable by compressed supply
edges.  This entire forward closure has no repeated output, although its
condensation graph may contain arbitrarily many components.  The same
adjugate argument applies to its block-triangular valuation matrix.

More generally, any disjoint physical block of abundance greater than one
charges the reduced adjugate denominator of a Fermat origin's forward
closure.  For the ten-row reciprocal block, a binary-funded `257` or
`65537` origin therefore has the following unconditional alternative:

* its downstream complete groups meet the reciprocal block; or
* the reduced denominator of the whole downstream system, and hence its
  determinant, is at least two.

This removes terminality, but it does not yet bound the number or
determinants of the downstream components.

## A source-independent forward-closure theorem

Let `N` be unitary perfect.  Let `K` be any nonempty collection of physical
odd rows with abundance

\[
 A_K=\prod_{x\in K}\left(1+\frac1x\right)>1.
\]

Take a repeated origin `s`, and let `S_s` contain `s` and every repeated
origin reachable from it through the complete compressed groups.  Assume
that every physical row in those groups is disjoint from `K`.  Put

\[
 B_K=\frac2{A_K}.
\tag{1}
\]

The full odd abundance is strictly below two, so the abundance of the
forward closure satisfies

\[
 1<A_{S_s}:=\prod_{q\in S_s}A_q<B_K<2.
\tag{2}
\]

For `p,q in S_s`, let `V_{pq}` be the valuation sent from the complete
group at `p` to the repeated column `q`, and set

\[
 M=\operatorname{diag}(e_p)-V,
 \qquad \Delta=\det M>0,
 \qquad H=\operatorname{adj}(M).
\tag{3}
\]

Write `c` for the vector of group dyadic costs and

\[
 b_s=(Hc)_s,
 \qquad g_s=\gcd(\Delta,b_s),
 \qquad h_s=\frac{\Delta}{g_s}.
\tag{4}
\]

Finally, let

\[
 u_q=e_q-\sum_{p\in S_s}V_{pq}\ge0
\tag{5}
\]

be the exterior input valuation at column `q`, and assume `u_s>0`.

If `s=2^r+1` is prime, then

\[
 \boxed{
 h_s>
 \frac{\log2}
 {\log(s/(s-1))+u_s^{-1}\log B_K}.}
\tag{6}
\]

Thus the theorem depends only on the abundance already occupied outside the
closure and on the actual exterior funding at its source.  It imposes no
width, depth, terminal-SCC, or exponent bound.

## Why the nonterminal matrix has the same adjugate control

The set `S_s` is forward closed by construction.  Its condensation graph is
acyclic, and the valuation matrix is block triangular with the SCC diagonal
blocks on its diagonal.  Equivalently, after removing self-return, write

\[
 M=(I-Q)\operatorname{diag}(d_q),
\]

where `Q` is the backwards transition matrix.  Every backwards state can
reach a column with positive exterior absorption; otherwise a nonempty
closed subset would have all of its demand filled internally, contradicting
the strict group inequalities `D_q<q^{e_q}`.  Hence `M` is invertible,
`Delta>0`, and `M^{-1}` is entrywise nonnegative.

Because every `q in S_s` is forward-reachable from `s`, a backwards chain
started at `q` can visit `s`.  Conditional on its first visit, its expected
number of subsequent visits to `s` is the same as for a chain started at
`s`.  Consequently

\[
 0\le H_{sq}\le H_{ss}.
\tag{7}
\]

The exact eliminated abundance identity is

\[
 b_s\log2-\Delta\log s
 =\sum_{q\in S_s}H_{sq}\log A_q>0.
\tag{8}
\]

Using (2) and (7), then dividing by `g_s`, gives

\[
 \frac{2^{b_s/g_s}}{s^{h_s}}
 <B_K^{H_{ss}/g_s}.
\tag{9}
\]

The column sums of `M` are the exterior valuations, so

\[
 \mathbf1^{\mathsf T}M=u^{\mathsf T},
 \qquad
 u^{\mathsf T}H=\Delta\mathbf1^{\mathsf T}.
\]

Nonnegativity yields

\[
 u_sH_{ss}\le\Delta,
 \qquad
 \frac{H_{ss}}{g_s}\le\frac{h_s}{u_s}.
\tag{10}
\]

Finally, positivity in (8) and `s=2^r+1` imply that the integer `b_s/g_s`
is at least `r h_s+1`.  Therefore

\[
 2\left(\frac{s-1}{s}\right)^{h_s}
 \le\frac{2^{b_s/g_s}}{s^{h_s}}
 <B_K^{h_s/u_s},
\tag{11}
\]

which is equivalent to (6).

## The reciprocal-block consequence

For the ten-row reciprocal block `mathcal H`,

\[
 A_{\mathcal H}=\frac{2^{18}}{225503},
 \qquad
 B_{\mathcal H}=\frac{225503}{2^{17}}.
\tag{12}
\]

Suppose a phase-forced Fermat origin `s` receives at least one binary copy.
Its complete forward closure either intersects `mathcal H`, or it is
disjoint and has `u_s>=1`.  In the latter case (6) gives

\[
 h_s\ge2,
 \qquad
 \Delta\ge2
 \qquad(s=257\ \hbox{or}\ 65537).
\tag{13}
\]

The stronger funding bounds from the terminal-SCC note remain unchanged:
for example, `u_257>=8` gives `h_257>=10`, while `u_257>=38` gives
`h_257>=39`.  The point here is that these are now statements about the
entire downstream system, not conditional on the source component being
terminal.

Since the full forward matrix is block triangular, `Delta` is the product
of the determinants of all SCCs reachable from `s`.  Thus (13) forces at
least one nonunit SCC determinant somewhere downstream.  More precisely,
every prime divisor of `h_s` must occur in a determinant on a reachable
condensation path, by the existing path-denominator divisibility theorem.

## Limitation

The new dichotomy does not exclude the intersection branch.  It also gives
only a constant charge when the Fermat column has one exterior copy: a long
downstream condensation can distribute the determinant among many
components.  Closing the global exponent problem still requires either a
uniform obstruction to reaching the reciprocal block, a lower bound on
`u_s`, or control of the reachable SCC determinants from actual successor
arithmetic.

The exact rational replay in
[`erdos1052-fermat-multivertex-abundance-charge-replay.py`](erdos1052-fermat-multivertex-abundance-charge-replay.py)
checks all numerical bounds used in (13) and the stronger examples above.
