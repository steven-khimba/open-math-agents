# Aggregate packing for multiple funded high closures

The threshold-closure argument in
[`erdos1052-high-physical-recipient-mass-new.md`](erdos1052-high-physical-recipient-mass-new.md)
gives a cost-or-width alternative for one binary-funded repeated receiver.
This note records the exact aggregate form for several receivers. Their
high closures may overlap arbitrarily, and the low output columns may be
shared with arbitrary multiplicity. Taking one union counts every high row
once, while full physical exponent capacities give the boundary packing
bound.

The resulting inequality is rigorous but does not bound the binary
exponent. The total selected binary-funded log mass is itself at most
`a+o(1)`, and even negligible high-closure cost forces only
`O(a/log a)` low boundary rows at the almost-quadratic threshold. That is
compatible with the global row and dyadic-cost budgets. Conservation and
negligible high-row abundance therefore do not by themselves couple the
transported mass to the small rows which carry most of the abundance.

## Aggregate closure theorem

Let

\[
 N=2^a\prod_{p\ {\rm odd}}p^{e_p}
\]

be unitary perfect. Fix a real threshold `X>1` and distinct repeated odd
bases

\[
 q_1,\ldots,q_m
\]

whose physical rows satisfy `q_i^{e_{q_i}}>X`. Suppose the binary origin
and its simple descendant forest supply `T_i>0` copies to the receiving
column at `q_i`.

For each `i`, let `H_i` contain the row `q_i^{e_{q_i}}` and every odd
physical row above `X` reachable from it by a directed odd-payment path
which stays above `X`. No disjointness is assumed among the sets `H_i`.
Put

\[
 H=\bigcup_{i=1}^m H_i,\qquad
 W=\sum_{i=1}^m T_i\log_2q_i,
\]

and let `C_H` be the total dyadic cost of the rows in `H`. Let `L_H`
be the set of distinct physical rows outside `H` which receive an odd
payment from `H`, and write `\ell_H=|L_H|`.

Then every row in `L_H` is at most `X`, and

\[
 \boxed{\quad
 W<C_H+\sum_{y\in L_H}\log_2y
 \le C_H+\ell_H\log_2X.
 \quad}                                                   \tag{1}
\]

In particular,

\[
 \boxed{\quad
 \ell_H>\frac{W-C_H}{\log_2X}
 \quad}                                                   \tag{2}
\]

whenever `W>C_H`. No disjointness or bounded multiplicity is assumed for
the low receiving columns in (1). Several closures may pay the same
repeated low row.

There is also the global feasibility constraint

\[
 \boxed{\quad C_H+\ell_H\le a+1.\quad}                    \tag{3}
\]

Indeed every row of `L_H` is outside `H` and costs at least one dyadic
unit.

## Proof

Take the physical cut consisting of all rows in `H`, and write `I_H`,
`O_H`, and `A_H` for its exterior odd input, exterior odd output, and
abundance. Every one of the selected binary-group payments comes from
outside `H`. The binary origin is not an odd row. A simple row in the
binary forest already receives its unique incoming copy inside that
forest, so it cannot also be reachable from any `q_i^{e_{q_i}}`.
Consequently

\[
 \prod_{i=1}^m q_i^{T_i}\mid I_H.                       \tag{4}
\]

The definition of `H_i` shows that every odd output from `H_i` to a row
above `X` stays in `H_i`. Hence their union is forward closed among rows
above `X`, whether the individual closures are disjoint, nested, or
partially overlapping. Every exterior output of the union therefore enters
a row in `L_H`, and every such row is at most `X`.

Exact column balance at one row `y=r^{e_r}` gives total incoming
`r`-valuation at most `e_r`. Summing the outputs of all donor rows in
the union `H`, counting an overlapping row only once and allowing arbitrary
mergers from different closures,
therefore proves

\[
 O_H\mid\prod_{y\in L_H}y.                              \tag{5}
\]

The exact physical-cut identity is

\[
 I_HA_H=2^{C_H}O_H.
\]

Since `H` is nonempty, `A_H>1`. Taking base-two logarithms and using
(4)--(5) gives

\[
 W\le\log_2I_H
 <C_H+\log_2O_H
 \le C_H+\sum_{y\in L_H}\log_2y,
\]

which is (1). Equation (2) follows from `y\le X`, and the global dyadic
balance gives (3).

## The almost-quadratic threshold

In the fixed-base, linearly funded regime of the high-physical-recipient
theorem, take

\[
 X=a^{2-\theta},\qquad 0<\theta<1.
\]

Every row in `H` is above `X`, while there are at most `a+1` odd rows.
Thus the entire union of the high closures has vanishing abundance:

\[
 \log A_H
 \le\frac{a+1}{X}
 =O(a^{\theta-1})=o(1).                                \tag{6}
\]

If an independent argument gives `C_H\le\eta W` for some fixed
`0\le\eta<1`, equation (2) becomes

\[
 \ell_H>
 \frac{(1-\eta)W}{(2-\theta)\log_2a}.                  \tag{7}
\]

This includes arbitrary sharing at the low repeated columns. It is the
aggregate counterpart of the one-receiver `Omega(a/log a)` boundary.

However, let `D` be the full binary transfer to repeated odd bases. The
selected funding is a subproduct of `D`, so

\[
 W\le\log_2D
 \le\log_2(2^a+1)
 =a+o(1).                                               \tag{8}
\]

For completeness, the exact binary-forest identity writes
`D=(2^a+1)A_{\rm bin}/2^{C_{\rm bin}}`, where `A_{\rm bin}<2` is
the abundance of its simple rows. If the simple forest is nonempty then
`C_{\rm bin}\ge1`, giving `D<2^a+1`; if it is empty, `D=2^a+1`.
This is also the transfer bound used in
[`erdos1052-common-multiple-transfer.md`](erdos1052-common-multiple-transfer.md).

Consequently even `C_H=o(W)` makes the forced right side of (7) at most
`O(a/log a)`. It is `Omega(a/log a)` only when `W=Theta(a)`. This fits
comfortably within (3). Splitting the same total funding among more
distinct receiver columns does not amplify (7), even when their high
closures overlap: the bound depends on the conserved total `W`, not on
the number of receivers.

High transported capacity is also compatible with negligible abundance.
For example, fix `0<\varepsilon<1-\theta`. A set of at most `a+1`
physical rows all lying between `a^{1+\varepsilon}` and `X` has total
log abundance at most
`O(a^{-\varepsilon})`, while its total receiving log capacity may be
`O(a\log a)`. Thus the low boundary in (1) need not be the abundance
core. An unrelated collection of small rows may carry almost all of the
odd abundance.

## Why conservation does not supply the missing coupling

The exact shared-site estimates in
[`erdos1052-two-receiver-shared-new.md`](erdos1052-two-receiver-shared-new.md)
give exponential cost when a fixed fraction of a component's abundance is
carried by rows which co-supply a large receiver product. The same note
constructs an exact prime-power local component in which that abundance
fraction tends to zero. Hence the component cut and conservation alone
cannot provide the required fraction.

The separated-branch calculation in
[`erdos1052-two-receiver-disjoint-new.md`](erdos1052-two-receiver-disjoint-new.md)
gives another obstruction: exact full-support terms are product-scale, but
the signed boundary can cancel to the sum scale even in an exact physical
prime-row fragment. Branch separation therefore does not manufacture a
stronger multiplicative version of (1).

Finally,
[`erdos1052-height-gap-model.md`](erdos1052-height-gap-model.md)
constructs partial ledgers with arbitrarily large repeated receivers,
arbitrarily small padding abundance, and a bounded number of far parents
repairing arbitrarily many named columns. Its countably infinite model
even has exact odd balance and abundance two. These are not finite unitary
perfect numbers, but they show that abundance and receiving-column
capacity can remain separated under much stronger closure than the cuts
used in (1).

## Scope and remaining target

Equation (1) is a genuine shared-column packing theorem for the union of
several binary-funded high closures. It improves the naive sum of the
one-receiver alternatives by allowing the high closures themselves to
overlap, allowing all low repeated outputs to merge, and charging every
physical row only once.

It is not a contradiction and does not construct a unitary perfect number.
A further proof needs at least one new input, such as:

1. an upper bound `C_H\le\eta W` together with more than logarithmic cost
   for each low boundary row;
2. a global upper bound `o(W)` on the exponent capacity of the low repeated
   boundary;
3. an ancestry theorem forcing the boundary rows into the abundance core;
   or
4. an iteration which produces genuinely new rows at enough disjoint
   threshold levels.

Without such an input, conservation permits the high closures to re-export
their entire funded mass into `O(a/log a)` abundance-negligible low rows,
while separate small rows supply the abundance required by the global
identity.
