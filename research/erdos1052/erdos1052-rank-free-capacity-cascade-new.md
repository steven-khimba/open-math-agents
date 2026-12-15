# Rank-free cascading through high-exponent receivers

This note removes the rank loss from the high-exponent alternative in
`erdos1052-carrier-export-capacity-trichotomy-new.md`.  The construction is
an artificial fractional flow on the actual valuation-payment ledger.  It
does not assume bounded receiving support, bounded width, or a bound on the
number of stages.

Fix `B>1`, choose

\[
 0<\eta<1-B^{-1},\qquad
 1<\lambda<B(1-\eta).                                  \tag{1}
\]

Then fix `C_0>0`.  In the carrier application it may, in particular, be
the included-small-bases constant `C_0(B,lambda)` from
`erdos1052-large-order-rank-escape.md`.

Call a repeated base `q` **high** when

\[
 e_q\ge C_0q^B.                                        \tag{2}
\]

All constants below may depend on `B,C_0,eta,lambda`.

## A pointwise rank-free output estimate

Put `H_q=e_q log q`, and write `e_q=2^s m` with `m` odd.  Equation (3) of
`erdos1052-large-order-rank-escape.md` gives, for every real `Y>=2`,

\[
 W_{\le Y}(q)\le \log m+K_0Y\tau(m)\log q,             \tag{3}
\]

where the left side is the actual odd valuation weight in the direct
successor `q^{e_q}+1` at recipient primes at most `Y`.  Take

\[
 Y_q=e_q^{1-\eta}.
\]

The elementary divisor estimate, with the fixed exponent `eta/2`, gives
`tau(m)<=K_eta e_q^{eta/2}`.  Since the total odd output is at least
`H_q-log(q+1)`, subtraction in (3) gives

\[
 \begin{split}
 G_q
 &:=W_{>Y_q}(q)\\
 &\ge H_q-\log(q+1)-\log e_q
       -K_0K_\eta e_q^{1-\eta/2}\log q.
                                                               \tag{4}
 \end{split}
\]

Define `delta_q=max{0,1-G_q/H_q}`.  Consequently there are effective
constants `A,Q_0` such that every high base `q>=Q_0` satisfies

\[
 \boxed{
 G_q\ge(1-\delta_q)H_q,
 \qquad 0\le\delta_q\le Aq^{-\kappa},
 \qquad \kappa=\frac{B\eta}{2}.
 }                                                        \tag{5}
\]

Increase `Q_0` so that `Aq^{-kappa}<=1/2` for every `q>=Q_0`.  Thus
`0<=delta_q<=1/2` throughout the flow construction.  Increasing `Q_0`
again if necessary, (1)--(2) also give

\[
 r>Y_q\quad\Longrightarrow\quad r>q^\lambda.            \tag{6}
\]

Thus (5) retains nearly all of one high row's log height, while every
retained recipient grows superlinearly in the donor base.  Unlike the
large-order rank theorem, (5) is pointwise and has no `1/J` factor.

## The capacity-cascade lemma

For `Q>=Q_0`, let the cascade vertex set be

\[
 \mathcal H_Q=\{q:q>Q,\ q\text{ repeated},\ e_q\ge C_0q^B\}.
\]

Consider any fractional subledger of actual valuation payments from donors
outside `mathcal H_Q` into bases in `mathcal H_Q`.  Let its total log
weight be `I`.  Fractions here are only bookkeeping: an actual payment
of weight `v_r(q^e+1) log r` may be assigned any weight between zero and
that value.  No fractional divisibility assertion is made.

At a high base `q`, let `x_q` be all cascade flow which has arrived there.
Exact valuation conservation gives

\[
 x_q\le H_q.                                             \tag{7}
\]

Indeed each incoming network edge is used only up to the weight of its
actual donor-to-`q` valuation payment; summing those actual payments is at
most the full capacity `e_q log q`.  Choose from the actual good output in
(4) a subflow of total

\[
 (1-\delta_q)x_q.                                       \tag{8}
\]

This is possible by (5) and (7).  For example, distribute (8)
proportionally over the good actual output.  The multiplier is at most
`x_q/H_q<=1`, so no outgoing actual payment is overused.  Retain a label
for each incoming route cohort, including its source and prior route.  If
cohort `c` contributes `x_{q,c}` to `x_q`, assign it the fraction
`x_{q,c}/x_q` of every chosen outgoing edge
and discard exactly `delta_q x_{q,c}` at `q` (with nothing to do when
`x_q=0`).  Thus merging cohorts cannot change any cohort's retention
factor or duplicate an outgoing capacity.  Stop a branch when its
recipient is simple or is a repeated base which fails (2), and continue
it when the recipient is high.

The continued high-to-high graph is finite and acyclic: the unitary
perfect number has finitely many rows, and every continued edge obeys
(6).  The proportional cohort rule just specified decomposes the
resulting finite fractional flow into source-to-sink routes while every
unit of flow retains the factor `1-delta_q` at an internal high vertex.
If a route starts at `q_0>Q`, then (6) gives

\[
 q_i>q_0^{\lambda^i}.
\]

For all sufficiently large `Q`, (5) therefore gives, uniformly over the
length of the route,

\[
 \sum_{i\ge0}\delta_{q_i}
 \le A\sum_{i\ge0}Q^{-\kappa\lambda^i}
 \le 2A Q^{-\kappa}.                                   \tag{9}
\]

Since `1-product_i(1-delta_i)<=sum_i delta_i`, every route retains at least
`1-2AQ^{-kappa}` of its starting flow.  Summing over the coloured routes
proves the rank-free cascade bound

\[
 \boxed{
 I_{\rm sink}\ge(1-KQ^{-\kappa})I,                     \tag{10}
 }
\]

for an effective constant `K`.  Every sink counted in (10) is either

1. a simple recipient, or
2. a repeated recipient `r` with `e_r<C_0r^B`.

Moreover, after the first high vertex, every recipient on a nontrivial
cascade route is strictly larger than its preceding base to the power
`lambda`.  Splitting, merging, and an
unbounded number of distinct high receivers do not weaken (10).

The requirement that the initial subledger comes from outside
`mathcal H_Q` prevents counting one actual high-to-high payment both as
an initial input and as propagated flow.  This exterior-input hypothesis
is retained throughout; no extension to initial donors inside
`mathcal H_Q` is asserted.

## Consequence for the carrier export

Use the notation of
`erdos1052-carrier-export-capacity-trichotomy-new.md`.  Thus

\[
 E=\frac{L}{\log L},\qquad U=E^{1-\varepsilon},
\]

the small repeated set `S` lies at bases at most `U`, and its actual
direct export above `U` has weight at least

\[
 W=(1-o(1))\sum_{q\in S}e_q\log q
   \ge(1-o(1))L|S|.                                    \tag{11}
\]

Select, fractionally if needed, a subledger of this export having total
weight exactly `W`.  Partition it into terminal simple, nonterminal
simple, low repeated, and high repeated recipients as in the capacity
trichotomy.  The high recipients are all above `U`, while the donors in
`S` are at most `U`, so their selected incoming payments satisfy the
exterior-input hypothesis of the cascade lemma with `Q=U`.  Let `I` be
the selected weight entering those high recipients, and cascade only that
part.  If `rho_U=KU^{-kappa}`, the combined selected fractional
weight ending at terminal-simple, nonterminal-simple, and low-repeated
outcomes is at least

\[
 W-I+(1-\rho_U)I
 =W-\rho_UI
 \ge W-\rho_UW.                                        \tag{12}
\]

Let

\[
 \mathcal B=(a+1-C-N_{\rm rep})\log2                  \tag{13}
\]

be the global terminal-Mersenne log budget from that note.  All terminal
simple outcomes in (12), including both first-generation payments and
later cascade payments, are subweights of actual inputs into terminal
Mersenne rows.  Hence their total selected weight is at most
`mathcal B`; the budget is used only once.  It follows that the weight
ending at nonterminal simple rows or low-exponent repeated rows satisfies

\[
 \boxed{
 W_{\rm nonterminal\ simple}^{\rm(final)}
 +W_{\rm low\ repeated}^{\rm(final)}
 \ge W-\mathcal B-\rho_UW.
 }                                                       \tag{14}
\]

The left side counts a fractional subledger and is consequently bounded
above by the actual capacities of its distinct sinks:

\[
 \sum_{p\in T_N}\log p
 +\sum_{r\in R_{\rm low}}e_r\log r
 \ge \max\{0,W-\mathcal B-\rho_UW\}.                  \tag{15}
\]

Here every `p in T_N` and every `r in R_low` is above `U`, and
`e_r<C_0r^B`.  Thus the high-exponent alternative (10) of the earlier
capacity trichotomy is not a permanent escape: apart from a uniformly
vanishing loss, its received weight eventually reaches a simple or
low-exponent sink, with no rank denominator.

There is a further unconditional scale bound on every low repeated sink.
Every repeated full row belongs to the proper residual configuration, so
the residual abundance comparison gives

\[
 e_r\log r\ge L.                                       \tag{16}
\]

Together with `e_r<C_0r^B`, this implies, for all sufficiently large
`L`,

\[
 \boxed{
 r>\left(\frac{L}{C_0\log L}\right)^{1/B}.
 }                                                       \tag{17}
\]

Indeed, if `r<L`, use `log r<log L` in (16); if `r>=L`, (17) is
immediate for large `L`.  In the carrier application, first fix
`epsilon` and then choose the fixed constant `B` so that

\[
 1<B<\frac1{1-\varepsilon}.                            \tag{18}
\]

The interval is nonempty, and one can subsequently choose fixed
`eta,lambda` satisfying (1).  With `E=L/log L` and
`U=E^{1-epsilon}`, (17) becomes

\[
 \frac rU>C_0^{-1/B}E^{1/B-(1-\varepsilon)}
 \longrightarrow\infty.                               \tag{19}
\]

Thus any low-exponent repeated sink is separated from the carrier cutoff
by a fixed positive power of `E`.  This scale separation does not bound
its full capacity.

## Exact remaining obstruction

Equations (14)--(15) do **not** close the carrier regime.  The terminal
Mersenne budget may absorb all the selected weight when `W<=mathcal B`.
When the right side of (15) is positive, it can still be carried by one
giant nonterminal simple prime, or by one or more moving repeated bases
whose exponents are below `C_0r^B` but whose full heights
`e_r log r` are arbitrarily large because `r` is arbitrarily large.
Neither valuation conservation nor the pointwise order estimate bounds
those two capacities without an additional relation among `a,L`, and the
moving sink bases.

The result therefore eliminates the iterated high-receiver/rank-loss
obstruction, but it does not eliminate the giant-simple, terminal-
Mersenne, or moving low-exponent receiver obstructions.
