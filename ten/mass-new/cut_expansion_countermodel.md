# Universal cut repayment gives connectivity, not branching

## Conclusion

The proposed universal cut estimate has a clean flow interpretation, but it
does not force vertex expansion.  At a fixed scale `X`, suppose every proper
set `H` containing the distinguished supplier `s` has incoming logarithmic
mass

\[
       w(\delta^-(H))\ge L_X,
       \qquad L_X=\log _2X-O(\log M),                 \tag{1}
\]

where `X` is capped at `p`.  Reverse the successor edges.  For every vertex
`v`, every cut separating `s` from `v` then has capacity at least `L_X`.
Max-flow/min-cut consequently gives an `s`-to-`v` flow of value `L_X` in the
reversed graph, or equivalently a `v`-to-`s` flow in the original graph.

These flows are only pairwise.  The same capacity may be reused for every
choice of `v`.  Thus (1) gives rooted logarithmic edge-connectivity, not
simultaneous multicommodity flow and not a lower bound on the number of new
rows at the next scale.

## A unary countermodel

Let the vertices be

\[
                 v_0=s,v_1,\ldots ,v_r
\]

and put one edge

\[
                 v_i\longrightarrow v_{i-1}          \tag{2}
\]

of weight at least `L=log_2 p` for each `i>=1`.  Give every vertex a row
value at least `p`, so that the capped scale of every relevant cut is `p`.
For any proper `H` containing `v_0`, let `i` be the least index absent from
`H`.  Then `v_{i-1}` is in `H`, and the single edge
`v_i -> v_{i-1}` enters `H` with weight at least `L`.  Hence every cut in
(1) is satisfied although every vertex has degree at most two and there is
no branching at all.

This remains a countermodel if the required lower bound is
`log_2 p-O(log M)`, since its edge weights are larger.  More generally,
nested thresholds can be met by assigning the edge
`v_i -> v_{i-1}` the logarithmic size of its target.  Each threshold sees a
serial bottleneck with the required capacity, rather than many new rows.

The script
[`cut_expansion_countermodel.py`](cut_expansion_countermodel.py) exhausts all
proper subsets for paths of up to fifteen vertices and checks the cut
inequality exactly.

## Why this is the arithmetic obstruction already present

The model is not merely an artefact of arbitrary weighted graphs.  The local
supplier-chain construction in
[`../peak-new/dominant-supplier-chain.md`](../peak-new/dominant-supplier-chain.md)
produces arbitrarily long chains of distinct simple primes with

\[
 p_{i+1}+1=c_i p_i,\qquad c_i\ge2,
 \qquad v_{p_i}(p_{i+1}+1)=1,                         \tag{3}
\]

while every new row can have dyadic cost one.  The edge into `p_i` has
logarithmic mass `log_2 p_i`, at least `log_2 p_0`, so the chain realises the
serial repayment pattern in (2).  It can terminate at a cost-one repeated
cube.  The construction is local and does not close its side factors or
satisfy the unitary-perfect abundance identity, but it proves that the cut
axiom plus exact-once supply and dyadic costs cannot itself force branching.

## What multiscale iteration does prove

If the cut is exposed successively through `d` disjoint serial layers while
the capped minimum remains `X`, the physical rows in those layers contribute
at least

\[
                 d(\log _2X-O(\log M))                \tag{4}
\]

to `log_2 n`, up to endpoint bookkeeping.  In the actual increasing simple
ancestry, the sharper elementary estimate is

\[
 \log _2 n
 \ge a+(d+2)\log _2(p-1)+\frac{d(d+1)}2-O(d).         \tag{5}
\]

For a dominant `p=2^{a-o(a)}`, this is roughly `(d+3)a`.  This is genuine
growth of global row size, but the available abc size upper bound

\[
                 \log _2 n\ll2^{(1-2^{-15})K}         \tag{6}
\]

has exponential dependence on the total support `K`.  Combining (5) and
(6) gives only

\[
 K\ge
 \frac{\log _2a+\log _2(d+3)-O(1)}{1-2^{-15}}.       \tag{7}
\]

If the dominant row leaves dyadic cost `c=a+1-t`, then `K<=c+2` because
every other odd row costs at least one.  Equation (7) therefore recovers
only a logarithmic lower bound on `c`, compatible with `c=o(a)` and with the
independent abundance lower bound in
[`dominant_simple_circulation.md`](dominant_simple_circulation.md).

## Surviving route

Universal cut repayment yields an expansion-or-serial-chain alternative:
many boundary rows, or a small number of large-capacity ancestors that can
be reused through many cuts.  The second branch is not excluded by current
global size estimates.  A contradiction would require an additional
non-reuse statement, for example disjoint side-factor demand across scales,
simultaneous terminal demands, or a substantially stronger upper bound on
`log n` in terms of the complementary cost rather than total support.

