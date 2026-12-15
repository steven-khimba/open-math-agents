# Tracing the forced charged-root child to a terminal

Fix an odd binary transfer $D>1$. The charged-root child theorem in
erdos1052-charged-root-large-child-new.md gives an absolute $c>0$ such
that, for all sufficiently large binary exponents $a$, some charged
seed root has an immediate simple child $q$ with

\[
 \log_2q>c\sqrt{\log_2a\,\log\log(a+3)}.                \tag{1}
\]

There is no unconditional implication that a terminal below $q$ is
large. Instead, every terminal path from $q$ obeys an exact
terminal--cost--fork identity. It forces a large terminal, a large
off-path product, or large path cost.

## Exact identity along a terminal path

Choose any descending simple path

\[
 q=p_0>p_1>\cdots>p_h=T,
\]

where $T$ is terminal. If $h=0$, the forced child itself is the large
terminal. Assume $h\ge1$. At the row $p_i$, for $0\le i<h$, write

\[
 p_i+1=2^{c_i}M_i\,p_{i+1}S_i.                         \tag{2}
\]

Here $c_i=v_2(p_i+1)\ge1$, $M_i$ is the repeated-prime output at that
row, and $S_i$ is the product of the other immediate simple children.
Thus $S_i=1$ at a unary step. Put

\[
 C=\sum_{i<h}c_i,\qquad
 M=\prod_{i<h}M_i,\qquad
 S=\prod_{i<h}S_i.
\]

The physical rows on the path are distinct, so their repeated outputs
are disjoint parts of the binary transfer, including multiplicity:

\[
 M\mid D.                                               \tag{3}
\]

Multiplying (2) and cancelling consecutive path vertices gives the
exact identity

\[
 \boxed{\quad
 2^CMS
 =\frac{q+1}{T}
   \prod_{i=1}^{h-1}\left(1+\frac1{p_i}\right).
 \quad}                                                 \tag{4}
\]

In particular,

\[
 \frac{q+1}{T}\le2^CMS<\frac{2(q+1)}{T}.               \tag{5}
\]

Indeed, the product in (4) is a subproduct of the abundance of the
whole binary simple forest, which is strictly below two. Thus the
three logarithmic contributions $C$, $\log_2M$, and $\log_2S$ account
for the entire drop from $q$ to $T$ to within one bit. Using $M\mid D$
also gives

\[
 q+1\le T\,2^C D S.                                    \tag{6}
\]

The factors in $S$ are roots of off-path simple subtrees. They are
distinct from one another and from every path vertex by unique supply.
Thus $S>1$ records an actual fork, not an algebraic multiplicity.

## A quantitative long-tail consequence

Suppose that, for fixed real numbers $\alpha,\beta\ge0$ with
$\alpha+\beta<1$, the chosen path satisfies

\[
 T\le q^\alpha,\qquad S\le q^\beta.                    \tag{7}
\]

Taking base-two logarithms in (6) gives

\[
 C>(1-\alpha-\beta)\log_2q-\log_2D.                    \tag{8}
\]

If every path row has dyadic cost at most $K$ (necessarily $K\ge1$
because $h\ge1$), then $C\le Kh$, so

\[
 h>
 \frac{(1-\alpha-\beta)\log_2q-\log_2D}{K}.             \tag{9}
\]

Combining (1) and (9), for fixed $D,K,\alpha,\beta$ there is an
effective threshold after which

\[
 h>
 \frac{c(1-\alpha-\beta)}{2K}
 \sqrt{\log_2a\,\log\log(a+3)}.                         \tag{10}
\]

Consequently the following escape class has bounded binary exponent:
the forced child has a terminal path of uniformly bounded length,
uniformly bounded row costs, terminal $T\le q^\alpha$, and total
off-path product $S\le q^\beta$, for fixed
$\alpha+\beta<1$. This is a genuine conditional closure; the
hypotheses are imposed only on one terminal path below the child
located by charged order recovery.

## Short paths force a terminal or a fork

Without power assumptions, if $h\le H$ and every $c_i\le K$, (6)
gives

\[
 TS\ge\frac{q+1}{2^{KH}D},
\qquad
 \max(T,S)\ge
 \sqrt{\frac{q+1}{2^{KH}D}}.                            \tag{11}
\]

Thus a uniformly short, bounded-cost path from the forced child has a
growing terminal or a growing product of incomparable sibling roots.
If at most $W$ sibling roots occur along the whole path and $S>1$,
one of them is at least $S^{1/W}$. In this bounded-fork regime (11)
therefore produces either a large terminal or a second large simple
row incomparable with the path.

The bounded-fork assumption can be removed at the price of a weaker
individual size. We use the following antichain consequence of the
terminal-witness count. There is an absolute constant $c_1>0$ and,
for each fixed $D$, an effective threshold $P_0(D)$ such that every
antichain
of simple binary rows with product $P\ge P_0(D)$ contains a row $r$
with

\[
 \log_2r>
 c_1\sqrt{\log_2P\,\log\log(P+3)}.                     \tag{12}
\]

To prove this, put $X=2^L$. Every antichain member at most $X$ has a
terminal descendant at most $X$, and the assigned terminals are
distinct. There are at most $M(X)+J$ such terminals, where $M(X)$
counts Mersenne primes and $J=\Omega(D)$ counts charged valuation
units: an uncharged terminal is Mersenne, while distinct charged
terminals spend distinct units of $D$. Hence the product of all
antichain members at most $2^L$ is at
most

\[
 2^{L(M(2^L)+J)}
 \le
 2^{K L^2/\log(L+2)+JL}
\]

for an absolute $K$. More explicitly, if every antichain member were
at most $2^L$, this would bound the full product $P$. With
$y=\log_2P$, take
$L=c_1\sqrt{y\log(y+3)}$ and choose $c_1$ sufficiently small. For
fixed $D$ and large $P$, the displayed upper bound is less than $P$,
proving (12).

The sibling roots occurring in $S$ form an antichain. A sibling at one
path row lies in a subtree disjoint from the continuing path and from
all sibling subtrees at other path rows. Apply (12) to the second
alternative in (11). For fixed $D,H,K$, the forced child from (1)
therefore has the following sharper terminal-or-branch consequence
for every terminal path of length at most $H$ and row costs at most
$K$: for all sufficiently large $a$, either

\[
 \log_2T\gg_{D,H,K}
 \sqrt{\log a\,\log\log a},
\]

or there is an off-path simple sibling $r$, incomparable with the
path, for which

\[
 \boxed{\quad
 \log_2r\gg_{D,H,K}
 (\log a)^{1/4}(\log\log a)^{3/4}.
 \quad}                                                 \tag{13}
\]

Indeed (11) makes either $T$ or $S$ at least a fixed multiple of
$q^{1/2}$. The first case uses (1) directly. In the second, (12) and
$\log q\gg\sqrt{\log a\log\log a}$ give (13).

## Why a large terminal is not forced unconditionally

A single high-cost edge can collapse a large prime to a small
terminal. The exact local row

\[
 383+1=2^7\cdot3
\]

has a prime parent and the small Mersenne terminal $3$, with no
off-path child and no repeated output. This is a physical prime-row
fragment, not a complete binary seed component, and it does not
provide an infinite family. It shows why any argument based only on
monotonicity of prime values must retain the path cost in (6).

Likewise, a large $S$ can distribute the forced size into off-path
subtrees. Even the individual growing sibling forced by (13) may start
a long pure tail, precisely the second escape in the fixed-transfer
dichotomy. Equations (5)--(13)
therefore isolate the next missing input: either control large dyadic
costs on the selected path, or show that the large sibling product
forces a collision, a bounded terminal, or a nonvanishing abundance
gap.
