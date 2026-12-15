# An equality fork retains its primitive layer

The cost-three equality classification gives a quadratic self-return bound
after forgetting which primitive layer produced each root.  This note keeps
that layer label.  It gives a stronger necessary condition when an equality
fork occurs high in the source-prime or coprime-divisor direction.  It is
still a conditional local obstruction, not a uniform bound for the binary
exponent.

Let `p^e` be a repeated odd row in a unitary perfect number and write

\[
 e=2^t p^k n,\qquad t\ge1,\quad k\ge1,\quad
 (p,n)=1,\quad n\text{ odd}.
\]

For `1<=j<=k` and `w|n`, let `r` be the primitive recipient in the
all-divisor layer `d=p^j w`, so

\[
 \operatorname{ord}_r(p)=2^{t+1}p^j w.               \tag{1}
\]

Suppose the complete simple forest rooted at `r` is a nonexporting
cost-three equality forest.  By the audited equality classification there
are distinct positive integers `alpha,beta` and distinct simple primes
`x,y` such that, after interchanging them if necessary,

\[
 \alpha<\beta,\qquad
 x=2p^\alpha-1,\quad y=2p^\beta-1,\quad
 r=2xy-1.                                             \tag{2}
\]

Then

\[
 \boxed{\alpha\ge j}                                 \tag{3}
\]

and

\[
 \boxed{
  2^{t-1}w\mid 2p^\beta-1-p^{\beta-\alpha},
  \qquad p^\beta>2^{t-2}w.
 }                                                     \tag{4}
\]

Indeed, expanding (2) gives

\[
 r-1=4p^\alpha
       \bigl(2p^\beta-1-p^{\beta-\alpha}\bigr).       \tag{5}
\]

The factor in parentheses is `-1 mod p`.  Since the order (1) divides
`r-1`, its `p^j` part must therefore lie in `p^alpha`, proving (3).
The odd number `w` is coprime to `p`, so it divides the parenthetical
factor; its `2^{t-1}` part does as well after removing the leading factor
four in (5).  The parenthetical factor is positive and strictly smaller
than `2p^beta`, which proves (4).

Define `lambda_{p,t}(w)` to be the least positive integer `ell` such that

\[
 p^\ell>2^{t-2}w.                                    \tag{6}
\]

The return `alpha+beta` from this one equality forest consequently obeys

\[
 \boxed{
  \alpha+\beta\ge
  j+\max\{j+1,\lambda_{p,t}(w)\}.
 }                                                     \tag{7}
\]

The divisibility in (4), rather than only the size bound (7), is the exact
layer-retention condition.

## Several equality layers

Let `A` be any set of `S` all-divisor layers whose primitive-root forests
attain cost three.  Write their labels as `(j,w)`.  All `2S` return
exponents are pairwise distinct, as in the equality-rigidity theorem.
Therefore the complete source-group self-return satisfies both

\[
 V_{p,p}\ge S(2S+1)                                  \tag{8}
\]

and the independent layer-sensitive bound

\[
 \boxed{
 V_{p,p}\ge
 \sum_{(j,w)\in A}
 \left[j+\max\{j+1,\lambda_{p,t}(w)\}\right].
 }                                                     \tag{9}
\]

One may take the maximum of the right sides of (8) and (9); they should not
be added, because they price the same return exponents in two ways.  A still
sharper finite bound is obtained by assigning `2S` distinct positive
integers to the two slots of every layer subject to (3), (4), and
`alpha<beta`.

Two explicit threshold-count versions of that assignment are sometimes
more convenient.  For `J>=1`, let `A_J` count selected equality layers with
`j>=J`.  Both return exponents of each such layer are at least `J`.  Among
`N=2S` distinct positive integers, if at least `M` are at least `T`, their
least possible sum is

\[
 {N(N+1)\over2}+M\max\{0,T-(N-M+1)\}.                \tag{10}
\]

Indeed, without the threshold use `1,...,N`.  If the largest `M` of these
do not reach `T`, keep `1,...,N-M` and replace the rest by
`T,...,T+M-1`.  Thus

\[
 V_{p,p}\ge S(2S+1)
 +2A_J\max\{0,J-[2(S-A_J)+1]\}.                      \tag{11}
\]

Likewise, if `B_L` counts selected layers with
`lambda_{p,t}(w)>=L`, their larger return exponents give

\[
 V_{p,p}\ge S(2S+1)
 +B_L\max\{0,L-[2S-B_L+1]\}.                         \tag{12}
\]

The maximum over `J` and `L` is valid.  These refinements matter when a
large fraction of the equality forests lie high in one of the two layer
directions; if all low integers can already be assigned to the constrained
slots, the original quadratic bound remains stronger.

There is also a phase-only consequence which needs no information about
which layers attain equality.  Put `Lambda=lambda_{p,t}(1)`.  Every selected
layer has `lambda_{p,t}(w)>=Lambda`, so (12), with `B_L=S`, gives

\[
 V_{p,p}\ge S(2S+1)
 +S\max\{0,\Lambda-S-1\}.                             \tag{13}
\]

If every one of the `K=k tau(n)` all-divisor roots is an equality forest,
the divisor-product identity

\[
 \sum_{w\mid n}\log_p w={\tau(n)\over2}\log_p n
\]

and the strict size inequality in (4) also give

\[
 \boxed{
 V_{p,p}>
 {\tau(n)k(k+1)\over2}
 +K(t-2)\log_p2+{K\over2}\log_p n.
 }                                                     \tag{14}
\]

Equation (14) can be weaker than the quadratic distinctness bound when
`tau(n)` is large, but it retains information from a large coprime part of
the exponent which (8) discards.

## Global consequences and limitation

Let `H=e-V_{p,p}>0` be the exterior input of the complete source group.
Equations (8)--(14) give corresponding strict necessary lower bounds on
the physical exponent `e=H+V_{p,p}`.  In particular every selected set `A`
satisfies

\[
 e>\max\left\{
 S(2S+1),
 \sum_{(j,w)\in A}
 \left[j+\max\{j+1,\lambda_{p,t}(w)\}\right]
\right\}.                                           \tag{15}
\]

The complete-group abundance identity supplies a separate exterior-input
price.  If the `S` equality forests are contained in a group of dyadic cost
`C` and odd output `O` to other repeated bases, then `C>=1+3S` and

\[
 1<{2^C O\over p^H}<2
\quad\Longrightarrow\quad
 H>3S\log_p2+\log_p O.                               \tag{16}
\]

The self-return and exterior-input prices concern disjoint summands of
`e=V_{p,p}+H`, so they can be added.  If `V_A` denotes the maximum of the
applicable lower bounds (8), (9), (11), (12), (13), and, when all layers
attain equality, (14), then

\[
 \boxed{
 e>V_A+3S\log_p2+\log_p O.
 }                                                     \tag{17}
\]

This makes explicit that the quadratic burden is paid inside the source
column, while its equality forests also require linear exterior input (or
more when the group exports).  Neither burden is uniform in `p`, and the
source exponent `2^t p^k n` can grow much faster than their right sides.
Thus (3)--(17) sharpen the cheapest escape but do not close it.

The dyadic part of (4) is compatible with the phase-collision constructions
in `erdos1052-branching-strata.md`: those constructions deliberately solve
the root congruence.  The new retained information is the odd primitive
layer factor `p^j w`, especially (3) and the `w`-divisibility in (4).
