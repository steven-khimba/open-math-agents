# All divisor layers: the deep-forest corollary

This note combines the all-divisor primitive roots from
[`erdos1052-nonreturn-all-divisor-layers-new.md`](erdos1052-nonreturn-all-divisor-layers-new.md)
with the complete simple-forest charge in
[`erdos1052-primitive-deep-forest-dichotomy-new.md`](erdos1052-primitive-deep-forest-dichotomy-new.md).
It strengthens the immediate-child counts but remains conditional on a
repeated source whose exponent is divisible by its own base.

Let `p^e` be a repeated odd row in a unitary perfect number `N`, put
`a=v_2(N)`, and write

\[
 e=2^t p^k n,\qquad t\ge0,\quad k\ge1,\quad
 (p,n)=1,\quad n\text{ odd}.                          \tag{1}
\]

Let `G` be the complete compressed group of the source, let
`H=e-V_{p,p}>0`, and let `O_G` be its output, with valuation multiplicity,
to repeated bases different from `p`. Define

\[
 \mathcal D=\{p^ju:1\le j\le k,\ u\mid n\},\qquad
 K=|\mathcal D|=k\tau(n).                             \tag{2}
\]

For every `d` in the index set (2), there is a distinct primitive recipient
`r_d` satisfying

\[
 \operatorname{ord}_{r_d}(p)=2^{t+1}d,\qquad
 r_d>2^{t+1}d,\qquad r_d\equiv1\pmod p.              \tag{3}
\]

Thus no physical row at `r_d`, with any exponent, can directly supply `p`.

Classify the `K` roots as follows. Let `R` count physical repeated roots;
let `E` count simple roots whose complete simple-descendant forests
eventually send an occurrence to a repeated base different from `p`; and let
`P` count simple nonterminal roots whose forests have no such export. In the
odd-source case, let `T` separately count simple terminal roots. Let `I`
count the `E` roots which already have an immediate repeated successor. Then

\[
 R+E+P=K\quad(t\ge1),\qquad
 R+T+E+P=K\quad(t=0),\qquad 0\le I\le E.             \tag{4}
\]

The simple forests rooted at distinct `r_d` are physically disjoint: a
simple column has only one incoming occurrence, while every root is already
supplied by the source. A root in `I` costs at least one dyadic unit. A root
in `E-I` has an immediate simple child and its forest costs at least two. A
root in `P` has no non-source repeated output and costs at least three by the
deep-forest lemma.

Let `D_R` be the product of the `R` smallest elements of the index set (2), with
`D_0=1`. Choose one non-source repeated-output occurrence from every `E`
forest. All its supplier rows lie in `G`; valuation multiplicity keeps these
occurrences distinct from one another and from the direct repeated-root
occurrences, even when endpoint bases coincide. Consequently

\[
 O_G\ge 3^E2^{(t+1)R}D_R,                             \tag{5}
\]

where the comparison is strict when `R>0`. Combining (5) with

\[
 e<3H{p^H\over O_G}                                   \tag{6}
\]

gives the deep all-divisor output constraint

\[
 \boxed{
 k+\log_p n+\log_p D_R+E\log_p3
 <H+\log_p(3H)-[t+(t+1)R]\log_p2.
 }                                                     \tag{7}
\]

The strictness in (7) comes from (6), including when `R=0`.

## Even and odd cost consequences

If `t>=1`, every `r_d` is `1 mod 4`, has exact row cost one, and is
nonterminal. The source also has exact cost one. Since all odd-row costs sum
to `a+1`, the disjoint complete-forest count gives

\[
 \boxed{a\ge K+(E-I)+2P.}                             \tag{8}
\]

In particular, under the explicit all-simple, no-non-source-export
assumption

\[
 R=E=I=0,\qquad P=K,
\]

equation (8) becomes

\[
 \boxed{a\ge3K=3k\tau(n).}                            \tag{9}
\]

This replaces the previous coefficient two for precisely that surviving
branch.

If `t=0`, put `c_0=v_2(p+1)`. For a terminal root write
`r_d+1=2^{c_d}`. The same count gives

\[
 \boxed{
 a\ge c_0-1+K+(E-I)+2P+
       \sum_{d\in\mathcal T}(c_d-1).
 }                                                     \tag{10}
\]

The established terminal order bounds can be inserted into the final sum.
Equations (7)--(10) do not bound `a` uniformly: `K`, `H`, and `a` may still
grow together, and each non-exporting forest can pay its extra local cost.
The corollary identifies the exact deeper-forest burden across all
`k tau(n)` non-returning divisor layers; it does not close their global
completion.
