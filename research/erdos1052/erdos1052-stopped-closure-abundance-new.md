# What cost saturation does and does not force about abundance

The stopped-closure theorem places almost all odd-row dyadic cost in the
binary simple forest and the high-funded stopped closure.  Cost saturation
alone does not force the abundance of that union to be small.  Wall's exact
unitary perfect number gives a physical counterexample: at a natural cutoff
the union contains every odd row and therefore has the full required odd
abundance.

There is nevertheless an exact arithmetic consequence for the complementary
rows.  Their abundance lies in a rational interval whose denominator is
bounded by the total capacity of the low repeated boundary.  In particular,
any nonempty complement has an abundance excess at least `2^{-B_X}`.  This
turns the remaining problem into an abundance-gap question at a subexponential
scale when `X=a^{2-\theta}`.

## The exact two-block identities

Let

\[
 N=2^a\prod_{p\text{ odd}}p^{e_p}
\]

be unitary perfect, and fix `X\ge9`.  Let `F` be the binary simple forest,
stopped at repeated rows.  Let `D_{\le X}` and `D_{>X}` be its complete
transfer to repeated physical rows at most and greater than `X`, respectively;
direct factors of `2^a+1` are included.

Let `U_X` be the reachability closure seeded by every receiver of
`D_{>X}`.  It follows every simple row and every repeated row greater than
`X`, and stops only at repeated rows at most `X`.  Put

\[
 G=F\cup U_X,
 \qquad R=\{\hbox{all odd rows}\}\setminus G.
\]

The sets are disjoint by simple-column uniqueness.  Write `J` for the odd
input sent from `R` into `U_X`, after internal factors have been cancelled,
and write `O_U` for the odd output from `U_X` into `R`.  Set

\[
 L=D_{\le X}O_U.
\]

Every prime in `L` is received by a repeated physical row at most `X`.
Moreover the binary donor set and `U_X` are disjoint, so their valuations add
inside the same physical columns.  Therefore

\[
 L\mid P_X,
 \qquad
 P_X=\prod_{q^{e_q}\in\mathcal R_X}q^{e_q},
 \qquad
 \log_2L\le B_X.                                      \tag{1}
\]

Let `A_G,A_R` be the physical-row abundances and `C_G,C_R` the dyadic
costs.  Multiplying the exact binary-forest cut by the exact stopped-closure
cut, and cancelling `D_{>X}`, gives

\[
 (2^a+1)J A_G=2^{C_G}L.                               \tag{2}
\]

The complementary cut gives

\[
 L A_R=2^{C_R}J.                                      \tag{3}
\]

There is no odd output from `R` into `F`: every simple column in `F` already
has its unique input from the binary origin or its forest parent.  Outputs
from `R` into `U_X` are precisely `J`; dyadic output is recorded by `C_R`.
Thus (3) includes every boundary factor.  Multiplying (2) and (3) recovers

\[
 A_GA_R=\frac{2^{a+1}}{2^a+1},
 \qquad C_G+C_R=a+1.                                  \tag{4}
\]

## A residual abundance gap

Suppose `R` is nonempty.  Then

\[
 1<A_R<2.
\]

By (3), the integer

\[
 \Delta_R=2^{C_R}J-L
\]

satisfies

\[
 1\le\Delta_R<L,
 \qquad
 A_R=1+\frac{\Delta_R}{L}.                             \tag{5}
\]

Combining (1) and (5) gives the exact gap

\[
 \boxed{\quad A_R\ge1+\frac1L\ge1+2^{-B_X}.\quad}     \tag{6}
\]

The upper half of (5) also gives

\[
 2^{C_R-1}J<L\le2^{B_X},
 \qquad
 J<2^{B_X-C_R+1}.                                     \tag{7}
\]

Thus a nonempty complement cannot have abundance `1+o(2^{-B_X})`.  At
`X=a^{2-\theta}`, fixed `0<\theta<1`, one has `B_X=o(a)`, so the forbidden
window around one has width `2^{-o(a)}` rather than merely `2^{-a}`.  A
separate estimate forcing `A_R-1=o(2^{-B_X})` would close the nonempty
residual case.  No such estimate is supplied here.

If `R` is empty, take `L=J=1`, `C_R=0`, and `A_R=1`; equations (2)--(4)
remain valid.  Conversely, (3) and `A_R<2` show that `L=1` forces `R` to be
empty.

## Where abundance inside the stopped closure must lie

The stopped closure contains no repeated row at most `X`.  Split it into
rows whose physical values exceed `X` and simple rows at most `X`.  Since
each row has cost at least one,

\[
 \log A_{U_X,>X}
 <\frac{|U_{X,>X}|}{X}
 \le\frac{C_{U_X}}{X}.                                \tag{8}
\]

Here and below `\log` is the natural logarithm.  If `q_0` is the least
simple prime in `U_X` at most `X`, then

\[
 \log A_{U_X}
 <\frac{C_{U_X}}X+\frac{C_{U_X}}{q_0}.                \tag{9}
\]

Indeed there are at most `C_{U_X}` rows in each part, and
`\log(1+1/y)<1/y`.

Consequently, if `A_{U_X}\ge1+\delta` and
`\log(1+\delta)>C_{U_X}/X`, then

\[
 \boxed{\quad
 q_0<\frac{C_{U_X}}
 {\log(1+\delta)-C_{U_X}/X}.
 \quad}                                                \tag{10}
\]

At `X=a^{2-\theta}`, a fixed positive abundance contribution from the
closure therefore forces a simple row `q_0=O_\delta(a)`.  Tracing its unique
ancestry backwards inside `U_X`, take the last ancestor whose physical value
exceeds `X`.  Every later intermediate row is simple and the path strictly
descends to this `O(a)` row.  Thus constant closure abundance cannot be
hidden solely among the high repeated rows; it must pass through genuinely
small simple arithmetic.

The same elementary argument applied to `R` shows that if
`A_R\ge1+\delta`, then `R` contains a physical row strictly below

\[
 \frac{C_R}{\log(1+\delta)}.                           \tag{11}
\]

Hence a constant abundance contribution from a residual of cost `o(a)`
forces an `o(a)` physical row.  Equations (10)--(11) localise the remaining
arithmetic problem but do not exclude it.

## Wall's exact counterexample to a cost-only finish

Wall's known unitary perfect number has `a=18` and odd rows

\[
 3,\ 5^4,\ 7,\ 11,\ 13,\ 19,\ 37,\ 79,\ 109,\ 157,\ 313.
\]

The seed factorisation is

\[
 2^{18}+1=5\cdot13\cdot37\cdot109.
\]

Its binary simple forest is

\[
 F=\{3,7,11,13,19,37,109\},
\]

with

\[
 C_F=12,
 \qquad
 A_F=\frac{102400}{52429}.
\]

For every cutoff `9\le X<625`, the repeated receiver `5^4` is high.  Its
stopped closure is the exact four-row cycle

\[
 5^4\longrightarrow313\longrightarrow157\longrightarrow79
 \longrightarrow5^4,
\]

because

\[
 \begin{aligned}
 5^4+1&=2\cdot313,\\
 313+1&=2\cdot157,\\
 157+1&=2\cdot79,\\
 79+1&=2^4\cdot5.
 \end{aligned}
\]

The binary origin and forest supply `5^3`: one copy comes directly from
the seed, and one each comes from rows `109` and `19`.  The closure has

\[
 C_{U_X}=7,
 \qquad
 A_{U_X}=\frac{128}{125},
 \qquad
 5^3 A_{U_X}=2^7.                                     \tag{12}
\]

There is no residual row.  The cost-saturated union has exactly the full
odd abundance:

\[
 C_F+C_{U_X}=19=a+1,
 \qquad
 A_FA_{U_X}
 =\frac{524288}{262145}
 =\frac{2^{19}}{2^{18}+1}.                            \tag{13}
\]

Thus no theorem using only cost saturation and the high/low stopped-closure
partition can prove that the union lacks abundance.

At `X=1000`, the same four rows instead form the entire residual `R`.  The
closure is empty, while

\[
 L=5^3=125,
 \quad J=1,
 \quad C_R=7,
 \quad \Delta_R=3,
 \quad A_R=\frac{128}{125}.                            \tag{14}
\]

This is also a physical exact ledger, not a relaxed graph.  It shows that a
small complementary block can carry a fixed abundance contribution while
respecting the low repeated boundary capacity.  It does not refute an
asymptotic argument in which `C_R=o(a)`; it shows that such an argument must
use the large-`a` arithmetic exposed by (6), (10), or (11), rather than cost
alone.

Two smaller known examples make the same limitation especially transparent.
For

\[
 87360=2^6\cdot3\cdot5\cdot7\cdot13,
\]

the complete binary forest is `\{3,5,7,13\}`.  It has no residual and

\[
 C_F=7=a+1,
 \qquad
 A_F=\frac{128}{65}
 =\frac{2^7}{2^6+1}.                                  \tag{15}
\]

Thus the binary forest alone can be both cost-saturated and fully abundant.
For

\[
 90=2\cdot3^2\cdot5
\]

and any `X\ge9`, both the binary forest and stopped high closure are empty.
The two residual rows have

\[
 L=3,
 \quad J=1,
 \quad C_R=2,
 \quad \Delta_R=1,
 \quad A_R=\frac43.                                   \tag{16}
\]

Hence even a two-row physical complement can carry the full required odd
abundance.  As with Wall's example, its small binary exponent means that it
does not refute an asymptotic theorem with genuinely new large-`a`
hypotheses.

[`erdos1052-stopped-abundance-replay.py`](erdos1052-stopped-abundance-replay.py)
reconstructs every displayed factorisation and checks (12)--(16) exactly.

## Scope

The new rigorous information is the exact two-block identity (3), the
residual gap (6), and abundance localisation (10)--(11).  The Wall ledger
is an exact counterexample to the missing cost-only implication.  No claim
is made that it models an unbounded family, and no bound on `a` follows.
