# Primitive roots: the deep simple-forest dichotomy

The primitive-layer counts for a repeated source previously stopped after one
simple generation. This note follows the complete simple-descendant forest.
It replaces the number of *immediate* repeated children by the number of
primitive-root forests which eventually export to another repeated base, and
it charges an extra dyadic unit when such a forest has no non-source export.
The result closes neither the all-simple case nor the uniform-bound problem:
the new charge is still only linear in the number of primitive layers.

Let `N` be a unitary perfect number and put `a=v_2(N)`. All rows, columns,
successors, and compressed groups below refer to its physical valuation
ledger.

Throughout, a simple-descendant forest contains all physical simple rows
reachable through odd successor factors. A branch stops when it reaches a
repeated row or a simple terminal row. This really is a finite forest. A
simple column has only one incoming occurrence, so two branches cannot merge
at a simple row; and if an odd prime `q` divides `x+1`, then

\[
 q\le {x+1\over2}<x.                                  \tag{1}
\]

Thus simple edges strictly decrease their labels.

## The extra-unit lemma

Let `p` be an odd repeated base, and let `r` be a simple nonterminal row such
that

\[
 r\equiv1\pmod p.                                      \tag{2}
\]

Suppose the complete simple-descendant forest rooted at `r` sends no odd
factor to a repeated base different from `p`. Then its physical dyadic cost
satisfies

\[
 \boxed{\sum_{x\text{ in the }r\text{-forest}}v_2(x+1)\ge3.} \tag{3}
\]

Indeed, `p` does not divide `r+1`, while `r` is nonterminal. Consequently
every immediate odd successor is a simple child. The root and at least one
child already cost two units. If the total cost were at most two, the root
would have cost one and exactly one child `x`, also of cost one, with no other
simple row. Because `x` is a simple column, its occurrence in `r+1` has
valuation exactly one. There could be no other odd factor in the root
successor, so

\[
 x={r+1\over2}\equiv1\pmod p.                          \tag{4}
\]

But `v_2(x+1)=1` makes `x` nonterminal, and (4) says its odd successor cannot
be `p`. It cannot be another repeated base by the hypothesis. It must
therefore have a simple child, contradicting the assumed total cost. This
proves (3). Notice that a terminal descendant is allowed; its cost is what
prevents the two-unit counterexample.

Forests rooted at different direct simple recipients are disjoint before
their repeated endpoints. Otherwise the shared simple column would have at
least two incoming occurrences. Hence (3) can be summed over primitive roots
without double-counting rows.

## Even source exponent

Let `p^e` be a repeated odd row, with

\[
 e=2^t m,\qquad t\ge1,\qquad m\text{ odd},\qquad
 k=v_p(e)\ge1.                                         \tag{5}
\]

For `1<=j<=k`, the established primitive-layer construction supplies
distinct primes `r_j` with

\[
 \operatorname{ord}_{r_j}(p)=2^{t+1}p^j,\qquad
 r_j>2^{t+1}p^j,\qquad r_j\equiv1\pmod{4p}.           \tag{6}
\]

In particular no physical row at `r_j` can directly return a copy to `p`.
Every such row has exact dyadic cost one, regardless of its exponent. If it
is simple, it is nonterminal.

Classify the `k` primitive roots as follows.

* `R` roots are physical repeated rows.
* `E` roots are simple and their complete simple-descendant forests send at
  least one occurrence to a repeated base different from `p`.
* `P` roots are simple and their forests send no occurrence to a repeated
  base different from `p`.

Thus `R+E+P=k`. Let `D` be the number of the `E` roots which already have an
immediate repeated odd successor. Direct return to `p` is impossible, so
these immediate repeated successors are all non-source exports and
`0<=D<=E`.

A root counted by `D` costs at least one unit. A root in `E-D` has at least
one immediate simple child and therefore its forest costs at least two. A
root in `P` costs at least three by (3). The source row has exact cost one.
Since the sum of all odd-row dyadic costs is `a+1`, the disjoint forest count
gives

\[
 \boxed{a\ge k+(E-D)+2P.}                              \tag{7}
\]

This improves the earlier immediate-generation bound by one unit for every
non-exporting primitive-root forest.

Let `G` be the complete compressed group of `p^e`, let

\[
 H=e-V_{p,p}>0,                                        \tag{8}
\]

and let `O_G` be the odd product, with valuation multiplicity, sent by `G`
to repeated bases different from `p`. Choose one non-source repeated-output
occurrence from each of the `E` forests. Every supplier row in such a forest
is assigned to the same complete group `G`. The chosen occurrences are
distinct from one another and from the direct primitive-root occurrences;
valuation multiplicity retains them separately even when their endpoint
bases coincide. Together with one direct occurrence of each repeated
primitive root, (6) gives

\[
 O_G\ge3^E\prod_{j:\ r_j\ {\rm repeated}}r_j
 \ge3^E2^{(t+1)R}p^{R(R+1)/2}.                        \tag{9}
\]

The second comparison is strict when `R>0`; for `R=0` it correctly becomes
the non-strict bound `O_G>=3^E`. Here the last exponent uses the smallest
`R` layer indices. Combining (9),
`e>=2^t p^k`, and the established complete-group estimate

\[
 e<3H{p^H\over O_G}                                   \tag{10}
\]

yields

\[
 \boxed{
 k+{R(R+1)\over2}+E\log_p3
 <H+\log_p(3H)-\bigl(t+(t+1)R\bigr)\log_p2.
 }                                                     \tag{11}
\]

Unlike the earlier version, `E` counts exports at arbitrary simple depth,
not only immediate repeated children.

## Odd source exponent

Now suppose `e` is odd and `k=v_p(e)>=1`. The primitive roots satisfy

\[
 \operatorname{ord}_{r_j}(p)=2p^j,\qquad
 r_j>2p^j,\qquad r_j\equiv1\pmod p.                  \tag{12}
\]

Some simple `r_j` can be terminal Mersenne primes. Let `T` count these and,
for their indices, write

\[
 r_j+1=2^{c_j}.                                       \tag{13}
\]

Classify the remaining roots by `R,E,P` exactly as above, and let `D` count
the `E` roots with an immediate repeated successor. Then
`R+T+E+P=k`. Put `c_0=v_2(p+1)`, the exact source cost. Repeated roots and
the forests in `D`, `E-D`, and `P` cost at least one, one, two, and three
units respectively. Consequently

\[
 \boxed{
 a\ge c_0-1+k+(E-D)+2P+
       \sum_{j\in\mathcal T}(c_j-1).
 }                                                     \tag{14}
\]

The same deep export selection gives

\[
 O_G\ge3^E2^R p^{R(R+1)/2},                           \tag{15}
\]

with strict comparison to the right-hand monomial when `R>0`, and hence,
using `e>=p^k`,

\[
 \boxed{
 k+{R(R+1)\over2}+E\log_p3
 <H+\log_p(3H)-R\log_p2.
 }                                                     \tag{16}
\]

The terminal lower bounds from the odd primitive-layer theorem remain
available for the last term of (14); in particular it is at least the
larger of the previously proved quadratic and prime-power-order bounds.

## All repeated bases which divide the exponent

The forest charge is not special to the source base. Let `q` be any odd
prime with `k_q=v_q(e)>=1`, and suppose that `q` is itself a repeated base
of `N`.
For `e=2^t m` with `m` odd, put

\[
 d_{q,j}=2^tq^j\qquad(1\le j\le k_q).                 \tag{17}
\]

Bang--Zsigmondy supplies a primitive prime `r_{q,j}` of the plus layer with

\[
 \operatorname{ord}_{r_{q,j}}(p)=2d_{q,j},\qquad
 r_{q,j}\equiv1\pmod q.                              \tag{18}
\]

The usual exceptional cases do not occur for odd source base `p`. Hence no
physical row at `r_{q,j}`, with any exponent, can supply `q`. Roots belonging
to distinct pairs `(q,j)` are distinct: their orders are distinct because
distinct prime powers `q^j` are distinct.

Let `Q` be the set of repeated odd bases dividing `e`, and put

\[
 K=\sum_{q\in Q}v_q(e).                               \tag{19}
\]

For each `q`, classify its `k_q` roots relative to the repeated target `q`:
`R_q` roots are repeated; `E_q` simple-root forests eventually export to a
repeated base different from `q`; `P_q` simple-root forests do not; and
`D_q` of the `E_q` roots export immediately. These roots and all their simple
forests are disjoint across all pairs `(q,j)`.

If `e` is even, every root in (18) is `1 mod 4`, has exact cost one, and is
nonterminal. Applying the same count simultaneously gives the global
exponent-support incidence bound

\[
 \boxed{
 a\ge K+\sum_{q\in Q}\bigl((E_q-D_q)+2P_q\bigr).
 }                                                     \tag{20}
\]

If `e` is odd, let `T_q` denote the simple terminal roots for target `q`, so
that `R_q+T_q+E_q+P_q=k_q`, and write their costs as `c_{q,j}`. The
corresponding bound is

\[
 \boxed{
 a\ge c_0-1+K+
   \sum_{q\in Q}\left((E_q-D_q)+2P_q+
      \sum_{j\in\mathcal T_q}(c_{q,j}-1)\right).
 }                                                     \tag{21}
\]

Equations (20)--(21) are global cost cuts on prime factors of a source
exponent which also occur in the repeated support. They do not have a direct
analogue of (11) or (16) when `q` differs from the source `p`: an export to
`p` is an export away from `q`, but it is self-return rather than a factor of
`O_G`. Repeated primitive roots can also receive transfers from other source
groups. Thus this generalisation supplies a cost constraint, not an
exterior-input bound.

## What the deeper count does and does not settle

In the exact escape left open by the earlier argument, all primitive roots
are simple and none of their forests exports to another repeated base. The
new classification has `R=E=D=0` and `P=k`. Equations (7) and (14) now give

\[
 a\ge3k
 \quad\hbox{(even source)},\qquad
 a\ge c_0-1+3k
 \quad\hbox{(odd source, with no terminal primitive root)}. \tag{22}
\]

This is a genuine strengthening of the previous coefficient two. It is
still compatible with `a`, `H`, and `k` growing together, while (11) or
(16) only forces `H` to grow roughly with `k`. A fork or one additional
dyadic unit can absorb the new forest obstruction independently at each
layer. Thus the deep-forest dichotomy sharpens the surviving case but does
not prove a uniform bound for `a`.
