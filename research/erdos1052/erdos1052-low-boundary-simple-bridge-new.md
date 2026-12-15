# Low repeated capacity forces simple bridges back to high rows

The aggregate high-closure cut in
[`erdos1052-multi-receiver-high-closure-packing-new.md`](erdos1052-multi-receiver-high-closure-packing-new.md)
allows many high closures to merge their output at the same low repeated
columns.  Full physical-row capacity already limits that merger more
strongly than the per-row bound used there.  Among rows at most `X`, every
repeated base is at most `sqrt(X)`, so the total logarithmic capacity of
all low repeated rows is only

\[
 O(\sqrt X\log X).
\]

At the almost-quadratic threshold `X=a^{2-\theta}` this is `o(a)`.
Consequently a linearly funded high closure with sublinear cost cannot send
most of its mass directly into low repeated rows. It must enter simple
bridges or other high repeated rows. Following every such descendant to a
fixed point, while stopping only at low repeated rows, removes both
escapes: nearly all selected funding must be spent as dyadic cost.

Applied to the complete binary transfer, this gives a global saturation
statement. The binary simple forest together with the stopped reachability
closure consumes at least `a-o(a)` of the `a+1` available odd-row dyadic
cost. Only `o(a)` cost remains for every other row.

The final section gives an exact two-edge prime-power fragment showing why
order and congruence alone cannot improve the individual low-column
capacity.  A cost-one high simple row can supply an arbitrarily prescribed
valuation at a low repeated base while itself receiving exactly one copy
from an even-exponent high row.

## Total capacity of all low repeated rows

Let `N` be any integer with at most one odd prime-power row at each base.
For `X\ge9`, define

\[
 \mathcal R_X
 =\{q^{e_q}\parallel N:q\text{ odd prime},\ e_q\ge2,\
                         q^{e_q}\le X\}
\]

and put

\[
 B_X=\sum_{q^{e_q}\in\mathcal R_X}e_q\log_2q.
\]

Then

\[
 \boxed{\quad B_X\le\sqrt X\log_2X.\quad}               \tag{1}
\]

Indeed `e_q\ge2` and `q^{e_q}\le X` imply `q\le\sqrt X`.  There is at
most one row at each prime base, and every summand is at most
`log_2X`.  Bounding the number of eligible primes by `sqrt X` proves
(1).  A standard prime-counting bound improves the right side to
`O(\sqrt X)`, but the elementary form is enough below.

In particular, for fixed `0<\theta<1` and

\[
 X=a^{2-\theta},
\]

one has

\[
 B_X\le(2-\theta)a^{1-\theta/2}\log_2a=o(a).           \tag{2}
\]

This is a bound on full physical exponent capacity, not merely on the
number or abundance of the repeated rows.  It remains valid when
arbitrarily many donor sets share those columns.

## The stopped reachability fixed point

Let

\[
 N=2^a\prod_{p\ {\rm odd}}p^{e_p}
\]

be unitary perfect. Fix `X\ge9` and choose a nonempty finite set of distinct
repeated rows above `X` which receive selected copies from the binary
origin and its simple forest. Let

\[
 Q=\prod_iq_i^{T_i},
 \qquad W=\log_2Q.
\]

Starting with those repeated rows, construct `U_X` recursively. Whenever a
row is in `U_X`, include every physical recipient of its odd successor
unless that recipient is a repeated row at most `X`. Thus all simple
recipients, of every size, and all repeated recipients above `X` are
followed. Stop only upon entering a low repeated row.

This is a finite fixed point. Its only exterior odd outputs enter repeated
physical rows at most `X`. Moreover the selected binary funding remains
exterior. The binary origin is not an odd row, and no simple row of the
binary forest can enter `U_X`: at the first such intersection, that simple
column would receive both its unique binary-forest input and an input along
the reachability path. Therefore

\[
 Q\mid I_{U_X}.
\]

If `C_{U_X}` is the total dyadic cost of the fixed point, exact cancellation
and (1) give

\[
 \boxed{\quad C_{U_X}>W-B_X.\quad}                      \tag{3}
\]

Indeed the exterior output `O_{U_X}` divides the product of all repeated
rows at most `X`, so `\log_2O_{U_X}\le B_X`. The physical-cut identity

\[
 I_{U_X}A_{U_X}=2^{C_{U_X}}O_{U_X}
\]

has `A_{U_X}>1`, and hence

\[
 W\le\log_2I_{U_X}
 <C_{U_X}+\log_2O_{U_X}
 \le C_{U_X}+B_X.
\]

At `X=a^{2-\theta}`, equations (2)--(3) show that selected funding
`W\ge\kappa a` forces

\[
 C_{U_X}\ge(\kappa-o(1))a.                              \tag{4}
\]

This conclusion permits arbitrary high-low-high cycles, overlaps between
the initial closures, mergers at repeated rows, and unbounded simple
branching. All such rows are included once in the fixed point.

## Saturation by the complete binary transfer

Let `D` be the complete binary transfer to repeated bases, including direct
and simple-mediated payments. Split it according to the receiving physical
row:

\[
 D=D_{\le X}D_{>X}.
\]

Column capacity and (1) give

\[
 \log_2D_{\le X}\le B_X.                                \tag{5}
\]

Use every repeated row above `X` receiving a factor of `D_{>X}` as a seed
for the stopped fixed point, and denote its cost again by `C_{U_X}`.
The binary group and `U_X` are disjoint donor sets. At every shared low
repeated column, their valuations add within the same physical exponent
capacity. Hence

\[
 D_{\le X}O_{U_X}\mid
 \prod_{q^{e_q}\in\mathcal R_X}q^{e_q}.                 \tag{6}
\]

If `D_{>X}>1`, the fixed-point cut and (6) give

\[
 C_{U_X}>\log_2D-B_X.                                   \tag{7}
\]

If `D_{>X}=1`, take `U_X` empty. Then
`\log_2D=\log_2D_{\le X}\le B_X`, so the weak form of (7) still holds,
including the edge case `B_X=0` and `D=1`.

Let `C_{\rm bin}` and `A_{\rm bin}` be the cost and abundance of the simple
binary forest. Its exact cut identity is

\[
 (2^a+1)A_{\rm bin}=2^{C_{\rm bin}}D,
 \qquad A_{\rm bin}\ge1.
\]

Consequently

\[
 \log_2D\ge\log_2(2^a+1)-C_{\rm bin},
\]

and (7) yields the global cost saturation

\[
 \boxed{\quad
 C_{\rm bin}+C_{U_X}
 \ge\log_2(2^a+1)-B_X.
 \quad}                                                   \tag{8}
\]

The two row sets are disjoint by simple-column uniqueness. Since the total
cost of all odd rows is `a+1`, the cost `C_{\rm rem}` of every odd row
outside the binary forest and `U_X` satisfies

\[
 \boxed{\quad
 C_{\rm rem}<1+B_X.
 \quad}                                                   \tag{9}
\]

For `X=a^{2-\theta}`, equations (2), (8), and (9) become

\[
 C_{\rm bin}+C_{U_X}\ge a-o(a),
 \qquad C_{\rm rem}=o(a).                                \tag{10}
\]

This is not yet a contradiction. The known abundance core needs only
order `\log\log a` rows, which fits inside an `o(a)` residual cost. The
fixed point itself may also contain low simple rows with substantial
abundance. The theorem nevertheless removes unrestricted low repeated
capacity and high re-entry as separate escapes: almost the entire dyadic
budget belongs to two explicitly defined reachability systems.

## A one-bridge precursor

The fixed point above can also be exposed one simple generation at a time.
The following precursor identifies the new high repeated output before it
is absorbed into the next reachability stage.

Let

\[
 N=2^a\prod_{p\ {\rm odd}}p^{e_p}
\]

be unitary perfect, and fix `X\ge9`. Let `H` be a union of high forward
closures of distinct binary-funded repeated receivers as in the aggregate
packing note: every row of `H` exceeds `X`, and every odd output from
`H` to a row above `X` stays in `H`. The closures may overlap.

If the binary origin and its simple forest supply `T_i>0` copies to the
distinct receiver bases `q_i`, put

\[
 Q=\prod_iq_i^{T_i},
\]

and write

\[
 W=\log_2Q.
\]

Thus `W=\sum_iT_i\log_2q_i`. The binary origin and its simple forest lie
outside `H` by the unique receiving edge of a simple row.

Let `S` be the set of simple rows outside `H` which receive an odd
payment from `H`.  Starting from all rows in `S`, follow every simple
successor recursively and stop each branch immediately before its first
repeated row.  Let `F` be the resulting union of complete simple forests.
Simple-column uniqueness has three consequences.

1. Every root in `S` receives its unique copy from `H`.
2. The forests rooted at distinct rows of `S` are disjoint.
3. No row of `F` belongs to `H` or to the binary simple forest.

Put

\[
 U=H\cup F,
\qquad C_U=\sum_{x\in U}v_2(x+1).
\]

Every odd output from `U` enters a repeated row: the simple outputs from
`H` are internal roots of `F`, and `F` was followed until every simple
branch ended.  Split the exterior odd output as

\[
 O_U=O_{\le X}O_{>X},
\]

according to whether the receiving repeated physical row is at most or
greater than `X`.  Then

\[
 \boxed{\quad
 \log_2O_{>X}>W-C_U-B_X.
 \quad}                                                   \tag{11}
\]

The rows receiving `O_{>X}` are repeated rows above `X` outside
`U`.  Thus they are genuinely new high repeated targets, not returns to a
row already in the original high closure or its attached simple forests.

### Proof

The selected product `Q` still divides the exterior input `I_U`.  The
new rows in `F` have no exterior simple input: every root is filled from
`H`, and every other simple row is filled by its unique parent in
`F`.  In the binary-funded case no selected binary supplier lies in
`F`, again by simple-column uniqueness.

Exact receiving-column balance gives

\[
 O_{\le X}\mid
 \prod_{q^{e_q}\in\mathcal R_X}q^{e_q},
\]

even when several rows in `U` pay the same low repeated base.  Hence

\[
 \log_2O_{\le X}\le B_X.                               \tag{12}
\]

The exact physical-cut identity

\[
 I_UA_U=2^{C_U}O_{\le X}O_{>X}
\]

has `A_U>1`.  Therefore

\[
 W\le\log_2I_U
 <C_U+\log_2O_{\le X}+\log_2O_{>X}.
\]

Using (12) proves (11). Any payment to a row already in `U` is internal to
the cut, so every target counted by `O_{>X}` is outside `U`.

## Linear propagation at the almost-quadratic threshold

Take `X=a^{2-\theta}` with fixed `0<\theta<1`.  Suppose

\[
 W\ge\kappa a
\]

for a fixed `\kappa>0`. Equations (2) and (11) give the genuine
half-cut alternative

\[
 \boxed{\quad
 C_U\ge\frac W2
 \quad\text{or}\quad
 \log_2O_{>X}>\frac W2-B_X.
 \quad}                                                   \tag{13}
\]

Thus either `C_U\ge\kappa a/2` or
`\log_2O_{>X}\ge(\kappa/2-o(1))a`. More generally, if
`C_U\le(1-\delta)W` for fixed
`0<\delta<1`, then

\[
 \boxed{\quad
 \log_2O_{>X}\ge(\delta-o_{\kappa,\theta}(1))W.
 \quad}                                                   \tag{14}
\]

Thus shared low repeated columns are not a linear-mass sink.  A low-output
alternative from the high-closure cut can absorb linear mass only through
the dyadic cost of the attached simple forests or through actual payments
to new high repeated rows.

Equation (14) does not give a contradiction. A new high target can reach
back to an earlier high donor, producing circulation through a low simple
bridge, or it can start a further high closure. Iterating this propagation
therefore requires an additional SCC or acyclicity argument. The closely related
full-forest circulation inequalities in
[`erdos1052-carrier-component-circulation-new.md`](erdos1052-carrier-component-circulation-new.md)
also stop at unrestricted repeated circulation.

## Exact order obstruction at one low column

There is no uniform pointwise improvement of the capacity
`e_q\log q` based only on donor height, dyadic cost, multiplicative order,
or one high ancestry edge.

Fix an odd prime `q`, an integer `h\ge1`, and an even integer `E\ge2`
with `q\nmid E`.  There are arbitrarily large distinct primes `p,r` such
that

\[
 \operatorname{ord}_r(p)=2E,
 \qquad v_r(p^E+1)=1,
 \qquad v_q(r+1)=h,                                    \tag{15}
\]

and

\[
 v_2(p^E+1)=v_2(r+1)=1.                                \tag{16}
\]

Consequently the genuine prime-power rows give the local fragment

\[
 p^E\longrightarrow r\longrightarrow q^h,              \tag{17}
\]

where `r` is a simple column filled exactly once, both displayed donor rows
cost one, and the low column at `q` receives its full prescribed
valuation `h`.

To construct the fragment, impose

\[
 r\equiv q^h-1\pmod {q^{h+1}},
 \qquad
 r\equiv1\pmod {4E}.                                    \tag{18}
\]

The moduli are coprime because `q\nmid E`, and the combined class is
reduced.  Dirichlet's theorem supplies arbitrarily large prime values of
`r`. Equation (18) gives `v_q(r+1)=h` and
`2E\mid r-1`.

Choose a residue `g` of exact order `2E` modulo `r`.  Among the `r`
lifts of `g` modulo `r^2`, exactly one satisfies

\[
 x^E\equiv-1\pmod {r^2}.
\]

Indeed the linear coefficient in the lift is
`Eg^{E-1}\not\equiv0\pmod r`.  Choose any other lift `b`.  Dirichlet's
theorem gives arbitrarily large primes

\[
 p\equiv b\pmod {r^2}.
\]

Then `p` has order `2E` modulo `r` and `r` divides `p^E+1` exactly
once. Since `E` is even, `p^E\equiv1\pmod8`, proving the first equality
in (16). Since `r\equiv1\pmod4`, the second follows as well.

For any prescribed cutoff `X\ge q^h`, the choices can make
`p^E>X` and `r>X`. Thus (17) is exactly a high-even-row to high-simple-row
to low-column pattern.  Its other successor factors, the input columns at
`p`, and the successor of `q^h` remain open.  It is a physical local
fragment, not a unitary perfect number or a complete ledger.

The construction shows that no argument using only local order,
quadratic congruence, cost one, and one step of high ancestry can replace
the full low capacity by `o(h\log q)`.  The useful restriction is instead
the global support bound (1): there are too few repeated bases below
`sqrt X` to absorb linear mass collectively.

## Scope

The main conclusion is the fixed-point cost inequality (3), together with
the complete-transfer saturation (8)--(10). Shared low repeated columns,
arbitrary simple descendants, overlapping high closures, and
high-low-high circulation are all included before the cut is taken.

[`erdos1052-stopped-closure-replay.py`](erdos1052-stopped-closure-replay.py)
checks forest/closure disjointness, boundary type, joint low-column
divisibility, the dyadic budget, and the integer form of (8) on the five
known examples at `X=9,25,100,1000`. These are finite regression checks
only; they do not prove the theorem or exhaust unitary perfect numbers.

This still does not bound `a`. An `o(a)` residual cost can contain the
`O(\log\log a)` rows needed by the known abundance-core lower bound, and
rows inside the stopped fixed point may themselves carry substantial
abundance. The theorem says where almost all dyadic cost lies, not that
such a concentration is impossible.

The one-bridge inequality (11) remains useful when the next high targets
need to be identified before taking the fixed point. The exact fragment
(17) rules out a purely local order-theoretic treatment of that bridge.
A final obstruction must show that the cost-saturated union of the binary
forest and stopped reachability closure cannot also meet the global
abundance identity, or must exploit additional arithmetic inside its
small residual complement.
