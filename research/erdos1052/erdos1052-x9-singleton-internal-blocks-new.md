# Exact internal blocks behind the singleton complement at nine

The
[`X=9` stopped-complement classification](erdos1052-x9-stopped-complement-classification-new.md)
leaves one return case:

\[
 R=\{3^2\},
 \qquad 3^2\longrightarrow5^{e_5},
 \qquad e_5\ge2.
\]

The repeated row at base `5` belongs to the stopped system.  The binary
origin and rows of that system supply both copies in the column at `3^2`.
This note tests whether the internal closure of the row at `5` can itself
exclude the singleton case.

It cannot do so without additional global information.  The first three
exponents at `5` give exact terminal physical blocks.  Each block has
distinct prime bases, every displayed successor is fully factored, every
simple column is filled exactly once, and its cut abundance lies strictly
between one and two.

These are local blocks, not unitary perfect numbers.  Their exterior input
may come from other rows of the stopped system rather than directly from
the binary forest.

## The square row: a terminal chain with input 45

For `e_5=2`, take

\[
 \mathcal B_2=\{3^2,5^2,13,7\}.
\]

The complete successor ledger is

\[
 \begin{aligned}
 3^2+1&=2\cdot5,\\
 5^2+1&=2\cdot13,\\
 13+1&=2\cdot7,\\
 7+1&=2^3.
 \end{aligned}                                       \tag{1}
\]

The row `3^2` supplies one of the two copies required at base `5`.
The other copy of `5`, and both copies of `3`, are exterior input.  Thus

\[
 I_2=3^2\cdot5=45,
 \qquad O_2=1,
 \qquad C_2=6,
\]

and

\[
 A_2
 =\frac{10}{9}\frac{26}{25}\frac{14}{13}\frac87
 =\frac{64}{45},
 \qquad I_2A_2=2^6.                                  \tag{2}
\]

This is a terminal block, although its repeated-origin graph is a chain
rather than a strongly connected component.

## The cube row: a genuine reciprocal component with input 25

For `e_5=3`, take

\[
 \mathcal B_3=\{3^2,5^3,7\}.
\]

Here

\[
 3^2+1=2\cdot5,
 \qquad
 5^3+1=2\cdot3^2\cdot7,
 \qquad
 7+1=2^3.                                             \tag{3}
\]

The repeated-origin graph has the reciprocal edges `3\to5` and
`5\to3`.  The row `5^3` supplies both copies required at base `3`,
while `3^2` supplies one of the three copies required at base `5`.
The two remaining copies of `5` are exterior input.  Consequently

\[
 I_3=5^2=25,
 \qquad O_3=1,
 \qquad C_3=5,
\]

and

\[
 A_3
 =\frac{10}{9}\frac{126}{125}\frac87
 =\frac{32}{25},
 \qquad I_3A_3=2^5.                                  \tag{4}
\]

This is the sharpest warning for an SCC-only argument: the smallest odd
exponent at the repeated row produces a genuine, exact, terminal
reciprocal component.  It also saturates the two-copy exterior budget at
base `3` from the viewpoint of `R={3^2}`: both copies are exterior to
`R` but internal to `\mathcal B_3`.  Hence an embedding would require an
even binary exponent and would forbid every other payment to `3`.

## The fourth power: the Wall return chain with input 225

For `e_5=4`, take

\[
 \mathcal B_4=\{3^2,5^4,313,157,79\}.
\]

The ledger is

\[
 \begin{aligned}
 3^2+1&=2\cdot5,\\
 5^4+1&=2\cdot313,\\
 313+1&=2\cdot157,\\
 157+1&=2\cdot79,\\
 79+1&=2^4\cdot5.
 \end{aligned}                                       \tag{5}
\]

The rows `3^2` and `79` supply two of the four copies at base `5`.
The other two copies of `5`, together with both copies of `3`, are
exterior input.  Therefore

\[
 I_4=3^2\cdot5^2=225,
 \qquad O_4=1,
 \qquad C_4=8,
\]

and

\[
 A_4
 =\frac{10}{9}\frac{626}{625}
   \frac{314}{313}\frac{158}{157}\frac{80}{79}
 =\frac{256}{225},
 \qquad I_4A_4=2^8.                                  \tag{6}
\]

The four rows after `3^2` are the repeated-`5` return chain occurring in
Wall's known unitary perfect number.  The present input allocation is
different: the singleton at `3^2` supplies one copy of `5` and itself
needs two exterior copies of `3`.

## Why the existing exact exclusions do not close an embedding

All three row sets were already visible separately in prior work.

* The [four-row enumeration](erdos1052-four-row-transfer-range.md) lists
  `\mathcal B_2` as the residual ledger at binary transfer `45`, and the
  [small-transfer forest search](erdos1052-compressed-suppliers.md#exact-searches-on-the-binary-forest) excludes a
  unitary perfect number whose complete binary transfer and complete
  residual are exactly that ledger.
* The [three-row primitive-supplier classification](erdos1052-k3-cost-one-primitive.md)
  reduces `\mathcal B_3` to transfer `25`.  The
  [unrestricted split-layer certificate](erdos1052-transfer-25-residual-ledger.md)
  excludes a unitary perfect number whose complete binary transfer is
  exactly `25` and whose complete residual is this block.
* The repeated-`5` part of `\mathcal B_4` is Wall's actual local core.

Those statements do not exclude the displayed blocks inside the stopped
system.  In the `X=9` decomposition, their exterior input can be supplied
partly by other high repeated components or their simple descendants.
The total binary transfer can therefore strictly contain `45`, `25`, or
the factors visible in (6).  A complete-transfer certificate cannot be
applied after silently discarding those extra components.

Likewise, the fixed-width anchor gaps around abundance `3/2` and the
Fermat exterior-core gap around `9/5` use hypotheses absent from the
unrestricted stopped system: respectively a bounded residual width with
growing components deleted, or a Fermat total transfer with progression
rows deleted.  Neither is an unconditional gap for a stopped system with
arbitrarily many repeated origins.

## Consequence and scope

The singleton complement is not merely an artefact of a loose capacity
bound.  It admits a genuine reciprocal terminal component at `e_5=3` and
two neighbouring exact terminal blocks.  Any exclusion must control how
the exterior inputs `25`, `45`, or `225` are funded in the complete
binary-plus-stopped graph, or must prove an abundance gap for the entire
stopped system.  Internal SCC balance and local abundance alone do not
supply that control.

[`erdos1052-x9-singleton-blocks-replay.py`](erdos1052-x9-singleton-blocks-replay.py)
checks every factorisation, distinct-base condition, cost, abundance, and
cut identity in (1)--(6) using exact integer and rational arithmetic.

No embedding of these partial blocks into a new unitary perfect number is
claimed.  The prior complete-ledger exclusions remain valid in their
stated scopes.
