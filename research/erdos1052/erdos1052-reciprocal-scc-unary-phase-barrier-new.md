# A four-edge phase barrier for unary ancestry of the reciprocal SCC

The nine-row reciprocal SCC, together with its single feeder

\[
 q=225503,
 \qquad q+1=2^5 3^5 29,
\]

is a ten-row forward-closed block whose only missing column is `q`.  In
particular its columns at `3`, `5`, and `17` are already filled exactly by
odd-row successors.  This gives a stronger obstruction to a pure-simple
unary ancestry than testing the feeder alone.

## The saturated-column phase lemma

Let `R` be a prime row whose unit column is paid directly by the binary
origin.  Put

\[
 d=v_2(\operatorname{ord}_R(2)).
\]

If `R\mid2^a+1`, then the order is even and

\[
 a\equiv\frac{\operatorname{ord}_R(2)}2
       \pmod{\operatorname{ord}_R(2)},
 \qquad
 v_2(a)=d-1.                                        \tag{1}
\]

The three saturated columns have orders

\[
 \operatorname{ord}_3(2)=2,
 \qquad
 \operatorname{ord}_5(2)=4,
 \qquad
 \operatorname{ord}_{17}(2)=8.                     \tag{2}
\]

Therefore:

* `d=1` makes `a` odd, hence `3\mid2^a+1`;
* `d=2` makes `a\equiv2\pmod4`, hence `5\mid2^a+1`;
* `d=3` makes `a\equiv4\pmod8`, hence `17\mid2^a+1`.

Each conclusion would add a binary input to a column already full inside
the block.  Odd `\operatorname{ord}_R(2)` cannot divide any `2^a+1` at all.
Consequently every binary root of a pure-simple unary ancestry compatible
with this block must satisfy

\[
 \boxed{v_2(\operatorname{ord}_R(2))\ge4.}           \tag{3}
\]

This uses column balance, not merely divisibility of the binary seed.

## Consequence for the terminal unary tail

Write a pure-simple unary ancestry away from the block as

\[
 x_{i+1}+1=2^{c_i}x_i,
 \qquad x_0=q,                                      \tag{4}
\]

with every `x_i` prime.  Let `k` be the length of the maximal terminal run
of costs `c_i=1`.  If `k>0`, let `y` be the node immediately before this
run.  The initial node `q` is `3\pmod4`, and every node produced by a cost
at least two is also `3\pmod4`; hence

\[
 y\equiv3\pmod4,
 \qquad
 R=2^k(y-1)+1,
 \qquad
 v_2(R-1)=k+1.                                     \tag{5}
\]

The length-zero ancestry has `R=q`; it is impossible because
`\operatorname{ord}_{225503}(2)=112751` is odd.  For a nonempty ancestry
there are now exact cases.

1. If `k=0` and the final cost is at least three, then `R\equiv7\pmod8`. Thus
   `(2/R)=1` and `\operatorname{ord}_R(2)\mid(R-1)/2`, which is odd.  The
   root is not binary-eligible.
2. If `k=0` and the final cost is two, then `R\equiv3\pmod8`. Euler's criterion and
   `v_2(R-1)=1` give `d=1`, colliding with the saturated `3`-column.
3. If `k=1`, then `R\equiv5\pmod8`.  Euler's criterion and
   `v_2(R-1)=2` give `d=2`, colliding with the saturated `5`-column.
4. If `k\ge2`, then `R\equiv1\pmod8`, so
   `\operatorname{ord}_R(2)\mid(R-1)/2` and

   \[
   d\le k.                                          \tag{6}
   \]

Combining (3) and (6) proves the phase barrier

\[
 \boxed{k\ge4.}                                     \tag{7}
\]

Thus any compatible pure-simple unary ancestry must end in at least four
consecutive cost-one prime rows, and its terminal root must have order with
2-adic valuation at least four.

The bound is sharp at the level of terminal phases.  There is an exact
four-edge prime tail

\[
 24481\longrightarrow12241\longrightarrow6121
 \longrightarrow3061\longrightarrow1531,            \tag{8}
\]

where each row has successor twice the next prime and

\[
 \operatorname{ord}_{24481}(2)=12240,
 \qquad
 24481\mid2^{6120}+1,
 \qquad
 v_2(12240)=4.                                      \tag{9}
\]

The seed exponent `6120` triggers none of the saturated columns of the
ten-row block (namely `3,5,29,271,16493,17,2749,11,521,225503`), and the
`24481`-valuation of `2^{6120}+1` is one.  Thus saturated-column phases alone
cannot exclude a four-edge terminal tail.  This tail is not an ancestry of
`225503`: no connection from `1531` to the feeder is asserted.

## Every phase survivor forces a new repeated seed origin

Although (3) does not exclude a long simple tail, it has a global structural
consequence. Put

\[
 t=v_2(a)=d-1\ge3,
 \qquad
 F_t=2^{2^t}+1.                                    \tag{10}
\]

Since `a=2^t m` for odd `m`, the elementary factorisation of `X^m+1`
gives

\[
 F_t\mid 2^a+1.                                    \tag{11}
\]

Moreover `F_t\equiv2\pmod3`. Hence at least one prime divisor `s` of
`F_t` satisfies `s\equiv2\pmod3`. The binary origin therefore pays the
`s`-column. But an odd exponent on its row would give

\[
 s^{e_s}+1\equiv0\pmod3,
\]

overfilling the SCC's saturated `3`-column. Thus, in any hypothetical UPN
embedding, `e_s` must be even. The row at `s` is therefore distinct from
every row of the assumed simple unary chain. It cannot equal `q`, whose
base-two order is odd and which therefore cannot divide the binary seed.
Every other base of the forward-closed block already has a full column, so a
binary contribution would overfill it. Hence `s` is a new repeated,
binary-funded origin.

Consequently a phase-compatible pure-simple ancestry can never be the whole
exterior structure: every such survivor forces at least one additional
repeated seed origin. This is not a contradiction, because a completion may
contain several repeated origins, but it transfers the surviving case back
to the repeated-component problem.

For the sharp phase witness, `t=3` and `F_3=257`. Indeed
`257\mid2^{6120}+1` to valuation one. Any embedding of that tail would need
an even-exponent `257` row and therefore at least one further odd input to
its column. In fact `257\equiv2` modulo each of `3,5,17`. Avoiding all three
saturated columns successively forces

\[
 e_{257}\equiv0\pmod8.                              \tag{12}
\]

Since the binary valuation is one at `a=6120`, this particular phase witness
needs at least seven additional input copies in the `257`-column. This is a
constraint on an embedding, not an exclusion of one.

## A bounded connected search

A deliberately finite search enumerated every prime ancestry beginning at
`q=225503` with at most eight edges and every edge cost between `1` and `200`.
It reached `83` distinct prime nodes, with level counts

\[
 1,5,14,25,18,13,4,2,1,
\]

and none began a four-edge cost-one prime tail with a phase-compatible root.
PARI/GP `isprime` certifies the accepted nodes and all tested tail values, so
the exclusion is exact within that finite box. It says nothing about a chain
outside the stated depth and cost bounds.

[`erdos1052-reciprocal-scc-unary-connected-search.py`](erdos1052-reciprocal-scc-unary-connected-search.py)
replays the enumeration.

## The known short chain fails globally

The exact chain

\[
 472914067453\longrightarrow236457033727
 \longrightarrow225503
\]

has terminal root order

\[
 \operatorname{ord}_{472914067453}(2)=157638022484,
 \qquad v_2(157638022484)=2.
\]

Accordingly every exponent seeding that root is `2\pmod4`, so the binary
origin also pays the already saturated `5`-column.  The chain is locally
valid but cannot coexist with the reciprocal SCC in a completed ledger.

## Scope

This is a universal exclusion of all terminal unary tails of length at most
three for this block.  It is not an exclusion of arbitrary pure-simple unary
ancestry: (8) shows that four-edge tails can satisfy every current saturated
phase, and no theorem here proves that such a tail can or cannot be reached
from `225503`. The Fermat-factor argument proves that any phase survivor
brings a separate repeated seed origin, but does not exclude systems with
that additional origin. An upstream repeated supplier remains a separate
alternative.

[`erdos1052-reciprocal-scc-unary-phase-replay.py`](erdos1052-reciprocal-scc-unary-phase-replay.py)
checks the exact orders, saturated columns, short chain, and phase collisions
used above.
