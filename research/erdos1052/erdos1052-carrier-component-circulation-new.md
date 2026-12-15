# Full-forest carrier export forces exterior transfer or circulation

This note combines the
[rank-free nearly-linear carrier export](erdos1052-carrier-nearly-linear-export-new.md)
with the exact cut of a repeated strongly connected component.  It follows
every selected simple recipient through its complete simple-descendant
forest, with no bound on depth, branching, component width, receiving
support, or transfer multiplicity.  The dyadic cost of those forests
cancels against the component cut.  Consequently direct carrier weight
can disappear only by spending actual dyadic cost, by reaching an
external repeated base, or by making an actual repeated-prime circulation
payment inside the same component.

All logarithms are natural.  Let `D>1` be the binary transfer, put

\[
 G=2^b-D>0,\qquad L=\log(D/G),\qquad
 \Delta=\log(1+G/D).                                  \tag{1}
\]

Thus the abundance of the complete residual odd configuration is
`exp(Delta)`.

## The component inequality

Let `Q` be a strongly connected component of the compressed graph of
repeated odd groups.  Its external odd input and output products are
`I_Q,O_Q`, its dyadic cost is `K_Q`, and its abundance is `A_Q`.  Exact
cancellation gives

\[
 \log O_Q=\log I_Q-K_Q\log2+\log A_Q.                 \tag{2}
\]

Select any collection of actual direct odd payments made by repeated
donors in `Q`.  A selected payment to a repeated base is stopped
immediately.  For every selected payment to a simple base, retain that
simple root and its complete simple-descendant forest, stopping each
branch at its first payment to a repeated base.  Simple receiving
capacity one makes all the retained forests disjoint, even when their
terminal repeated targets coincide.

Write:

- `W_Q` for the selected direct log weight;
- `T_Q` for the selected weight which is paid, directly or at a terminal
  of a retained forest, to repeated bases in `Q`;
- `E_Q` for the corresponding terminal weight paid to repeated bases
  outside `Q`;
- `C_Q` and `A_F` for the dyadic cost and abundance of the retained
  simple forests.

Cancelling their internal simple edges gives the exact identity

\[
 W_Q=T_Q+E_Q+C_Q\log2-\log A_F.                       \tag{3}
\]

Every payment counted by `E_Q` is part of the full component output, so
`E_Q<=log O_Q`.  Let `A_rest=A_Q/A_F`.  The rows outside the selected
forests have dyadic cost `K_Q-C_Q`; in particular they include every
repeated donor row of `Q`.  Combining (2)--(3) therefore gives

\[
 \boxed{
 T_Q\ge W_Q-\log I_Q
       +(K_Q-C_Q)\log2-\log A_{\rm rest}.
 }                                                       \tag{4}
\]

Let `r_Q` be the number of repeated bases in `Q`.  Every repeated donor
row costs at least one dyadic unit, so `K_Q-C_Q>=r_Q`.  Also `A_rest` is
the abundance of a subset of the residual physical rows, whence
`1<=A_rest<=exp(Delta)`.  Thus the support-free consequence of (4) is

\[
 \boxed{
 T_Q\ge W_Q-\log I_Q+r_Q\log2-\Delta.
 }                                                       \tag{5}
\]

In particular

\[
 W_Q<T_Q+\log I_Q,                                     \tag{6}
\]

because every omitted odd row has abundance strictly below the power of
two supplied by its dyadic cost.  Formula (5), rather than (6), retains
the useful near-ceiling additive margin.

This is a circulation statement, not merely a receiving-capacity
statement: `T_Q` counts actual valuation payments which return to the
same repeated component after at most one complete simple forest.

## Antichains of components

Let `mathcal Q` be an antichain in the condensation DAG.  This aggregation
imports, and does not independently reprove, the
[component-antichain input budget](erdos1052-near-ceiling-simple-export-budget.md#the-input-budget-for-a-component-antichain)
from the cited note.  That budget uses the predecessor-closed cut and the
disjoint binary valuation units assigned to incomparable components to give

\[
 \sum_{Q\in\mathcal Q}\log I_Q\le\log D.              \tag{7}
\]

Summing (5), and putting

\[
 R_{\mathcal Q}=\sum_{Q\in\mathcal Q}r_Q,
\]

yields the uniform full-forest bound

\[
 \boxed{
 \sum_{Q\in\mathcal Q}T_Q
 \ge \sum_{Q\in\mathcal Q}W_Q-\log D
      +R_{\mathcal Q}\log2-|\mathcal Q|\Delta.
 }                                                       \tag{8}
\]

No recipient cardinality has been assumed.  Shared repeated recipients
cause no loss, because `T_Q` and `E_Q` count valuation weight with its
physical multiplicity.

## Applying the rank-free carrier estimate

Assume the carrier regime

\[
 L\longrightarrow\infty,
 \qquad C\log\log(C+3)=o(L),                            \tag{9}
\]

where `C` is the binary simple cost.  Fix `0<epsilon<1`, put

\[
 U=(L/\log L)^{1-\varepsilon},                         \tag{10}
\]

and let `S` contain every repeated base at most `U`.  There is a uniform
`delta_epsilon(L)->0` such that every `q in S` sends direct log weight at
least

\[
 (1-\delta_\varepsilon(L))e_q\log q
\]

to odd bases above `U`.  In each component `Q`, select precisely these
direct payments from the donors in `S intersect Q`; this is the `W_Q`
used above.  Since every residual repeated row satisfies
`e_q log q>=L`, equation (8) gives

\[
 \boxed{
 \sum_{Q\in\mathcal Q}T_Q
 \ge (1-\delta_\varepsilon(L))L
      \sum_{Q\in\mathcal Q}|S\cap Q|
      -\log D+R_{\mathcal Q}\log2
      -|\mathcal Q|\Delta.
 }                                                       \tag{11}
\]

Thus every antichain obeys a genuine input-or-circulation alternative.
If the carrier mass on that antichain exceeds `log D`, almost all of the
excess is forced to return as actual repeated-prime payments inside the
same components; arbitrary depth and branching of the intervening simple
forests do not absorb it.

For example, if `L>=gamma*a` for fixed `gamma>0` and the selected
antichain contains `M` low donors, then `log D<(a+1)log2` gives

\[
 \sum_QT_Q
 \ge \big((1-o(1))\gamma M-\log2\big)a-O(1).          \tag{12}
\]

Hence `gamma*M>log2` forces linearly growing internal circulation, with
no bound on the number or sizes of repeated bases in those components.

## The whole low cut: exterior transfer after the full forest

There is a complementary inequality which does not select components or
require an antichain.  Let

\[
 H_S=\sum_{q\in S}e_q\log q
\]

be the full log capacity of the low repeated set, let `W_S` be its actual
selected direct weight above `U`, and put

\[
 \Xi_S=H_S-W_S\ge0.                                   \tag{13}
\]

Nonnegativity holds because the complete odd part of `q^{e_q}+1` is
strictly smaller than `q^{e_q}` for every odd `q`.

Follow every selected simple recipient through its complete simple
forest as before.  Let `C_F` be the combined dyadic cost of these forests
and let `X_S` be their terminal repeated output outside `S`, together
with the selected direct payments to repeated bases outside `S`.  Thus
`C_F` counts only selected simple descendant rows; it does not include
the dyadic cost of any repeated donor row.

Let `I_S` be the product, with valuation multiplicity, of **all** odd
payments crossing into the repeated columns in `S`.  This includes the
binary-group `D`-units assigned to those columns, whether supplied directly
or through the binary simple forest, and every payment from a repeated
group outside `S`, whether direct or simple-mediated.  Every boundary input
therefore fills a valuation unit in one of the repeated columns counted by
`H_S`.  The remaining capacity available to payments originating in the
groups of `S` is exactly `H_S-log I_S` in log weight.

Forest cancellation says that the total repeated terminal weight of the
selection is at least

\[
 W_S-C_F\log2.                                        \tag{14}
\]

The selected part which lands back in `S` is at most this full internal
receiving capacity.  Therefore

\[
 X_S\ge \log I_S-\Xi_S-C_F\log2.                      \tag{15}
\]

This union of groups has abundance

\[
 A_S=\frac{2^{K_S}O_S}{I_S},
 \qquad 1<A_S\le1+e^{-L}.
\]

The positive integer `2^{K_S}O_S-I_S` is at least one, so
`A_S-1>=1/I_S`.  Hence `I_S>=e^L`, and (15) gives the width-free
full-forest inequality

\[
 \boxed{
 X_S+\Xi_S+C_F\log2\ge L.
 }                                                       \tag{16}
\]

Under the rank-free estimate, `W_S>=(1-delta)H_S`, so

\[
 \boxed{
 X_S+C_F\log2\ge L-\delta H_S.
 }                                                       \tag{17}
\]

Thus nonterminal simple recipients are not a terminal escape.  After
their full forests are included, either they spend dyadic cost or they
make an actual payment to a repeated base above `U`; the only other loss
in (17) is the explicit first-generation omission.

For a completely unconditional formulation, (16) gives the trichotomy

\[
 X_S\ge L/3,
 \quad\text{or}\quad
 \Xi_S\ge L/3,
 \quad\text{or}\quad
 C_F\ge\frac{L}{3\log2}.                              \tag{18}
\]

More quantitatively, let

\[
 B_{\rm res}=a+1-C-\sum_p v_2(p^{e_p}+1)
\]

be the dyadic cost left after the binary simple forest and all repeated
donor rows.  Every selected simple root has a repeated residual supplier,
so simple capacity one makes it, and recursively all of its selected simple
descendants, disjoint from the binary simple forest.  The retained forests
stop before every repeated row.  They are consequently disjoint from both
the binary forest and all repeated donor rows, and `C_F<=B_res`.  Fixed
constants `eta,theta>=0` with
`eta+theta<1` give

\[
 \delta H_S\le\eta L,
 \qquad B_{\rm res}\log2\le\theta L
 \quad\Longrightarrow\quad
 \boxed{X_S\ge(1-\eta-\theta)L}.                     \tag{19}
\]

Every repeated target counted by `X_S` is larger than `U`.  Formula
(19) therefore forces genuine high-base repeated capacity after
arbitrarily deep and branching simple descendants, without a support or
width bound.

## Polynomial low-donor exponents remove the omission loss

Fix

\[
 0<\alpha<\frac12
\]

and take `epsilon=1-alpha` in the rank-free carrier theorem.  Thus

\[
 U=(L/\log L)^\alpha,                                  \tag{20}
\]

and `S` is the set of all repeated bases at most `U`.  Suppose, for one
fixed constant `A>0`, that

\[
 e_q\le L^A\qquad(q\in S).                             \tag{21}
\]

In this section select all direct odd payments above `U`, so that
`W_S=sum_{q in S}W_{>U}(q)`.  The residual row comparison gives the
uniform lower bound

\[
 e_q\ge\frac{L}{\log U},                               \tag{22}
\]

although only the polynomial upper bound is needed for the following
sum.  The pointwise small-factor estimate used in the rank-free theorem
gives

\[
 H_q-W_{>U}(q)
 \le \log(q+1)+\log e_q+K_0U\tau(e_q)\log q.
\]

The maximal-order divisor bound is uniform under (21):

\[
 \max_{q\in S}\tau(e_q)
 \le\exp\!\left(O_A\!\left(\frac{\log L}{\log\log L}\right)\right)
 =L^{o(1)}.
\]

There are at most `U` bases in `S`, while `log q=O(log L)`.  Summing the
preceding pointwise estimate therefore gives

\[
 \begin{split}
 \Xi_S
 &\le |S|\,O_A(\log L)
      +K_0|S|U L^{o(1)}\log U\\
 &\le L^{\alpha+o(1)}+L^{2\alpha+o(1)}
  =o(L).                                                \tag{23}
 \end{split}
\]

Substitution in the exact full-forest bound (16) proves

\[
 \boxed{X_S+C_F\log2\ge(1-o(1))L.}                   \tag{24}
\]

In particular, if `C_F=o(L)`, then the actual repeated output beyond `S`
after the complete selected forests satisfies

\[
 \boxed{X_S\ge(1-o(1))L.}                             \tag{25}
\]

Equivalently, for fixed `eta>0`, if `X_S<=(1-eta)L` and all low-donor
exponents satisfy (21), then

\[
 C_F\ge\frac{(\eta-o(1))L}{\log2}.                    \tag{26}
\]

Thus a sequence with both `X_S=o(L)` and `C_F=o(L)` must violate every
fixed polynomial bound (21): for every fixed `A`, one has
`max_{q in S}e_q>L^A` eventually.  Indeed, an infinite subsequence on
which (21) held would contradict (24).  Hence the maximum low-donor
exponent is superpolynomial in `L` along the full sequence.  This is a
genuine width-free exponent-or-cost-or-export alternative; it does not
bound the number or capacity of the repeated targets counted by `X_S`.

## What remains open

The inequalities do not by themselves contradict a unitary perfect
number.  In (17), the rank-free error is relative to `H_S`, and
unrestricted circulation permits `H_S/L` to grow; hence `delta H_S`
need not be `o(L)`.  The simple cost `C_F log2` may also have the same
order as `L`.  These are the two precise losses in the whole-cut result.

A wide or high-capacity repeated component may also recycle the forced
weight from (11).  This obstruction is real even in an exact unitary perfect
number: in the standard example with binary transfer `D=5^3`, the row

\[
 5^4+1=2\cdot313,
 \qquad313\longrightarrow157\longrightarrow79
 \longrightarrow5
\]

sends a large direct simple root through a complete forest back to its
own repeated component.  Here (5) is close to equality.  Closing the
growing-transfer regime therefore requires arithmetic control of the
forced internal packets in (11), not another support-only capacity
estimate.  Promising targets are order restrictions on a large packet,
or a theorem showing that too many such packets cannot share the finite
dyadic cost while returning to the same component.
