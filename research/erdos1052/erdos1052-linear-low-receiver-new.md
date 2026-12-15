# A linear-cost indirect receiver near the dyadic ceiling

This note gives a width-free low-row consequence of the pure-forest
abundance gaps.  It does not assume bounded receiving support, bounded
transfer multiplicities, or bounded forest depth.  Near the upper dyadic
ceiling it forces one repeated receiver of size linear in the binary-simple
dyadic cost, and hence a very large exponent at that receiver.  A
cost-refined use of the local receiver sieve improves the receiver base to
polylogarithmic in the cost, although it no longer bounds its supplying row.

Let `F` be the binary simple forest and put

\[
 C=\sum_{p\in F}v_2(p+1),\qquad
 b=a+1-C,\qquad D=2^b-G>1,\qquad
 L=\log(D/G),                                           \tag{1}
\]

where `G>0`.  Assume `C>=1`.  Its abundance is

\[
 A_F=\prod_{p\in F}\left(1+\frac1p\right)
     =\frac{2^C D}{2^a+1}<2.                            \tag{2}
\]

Call a row charged when its successor supplies at least one repeated odd
base.

## A general pure-gap cutoff

Suppose `(u,v)` is a certified open abundance gap for finite closed pure
squarefree forests.  Thus no such forest has abundance strictly between
`u` and `v`.  Let

\[
 1\le u<\ell\le h<v,
 \qquad A_F\in[\ell,h].                                 \tag{3}
\]

Then `F` has a charged row below every real cutoff

\[
 T>\frac{C}{\log(\ell/u)}.                              \tag{4}
\]

Indeed, if no row `p<=T` were charged, the prefix consisting of all rows
at most `T` would be a closed pure squarefree forest.  A simple child is
smaller than its parent, and an odd repeated factor in the successor of a
prefix row would make that row charged.  Each simple child occurs only
once, since its global exponent is one.

There are at most `C` simple rows because every row has dyadic cost at
least one.  Hence the omitted high rows have log abundance at most

\[
 \sum_{\substack{p\in F\\p>T}}\log(1+1/p)\le\frac CT.  \tag{5}
\]

Writing `A_<=T` for the prefix abundance, (3)--(5) give

\[
 u<\ell e^{-C/T}\le A_{\le T}\le A_F\le h<v,           \tag{6}
\]

contradicting the certified gap.  Thus every compact interior of every
certified pure gap forces an indirect receiver below `O(C)`.  The implied
constant depends only on the chosen gap and compact interval.
The positive-real numerical core is kernel-checked in
`erdos1052-pure-gap-cutoff.lean`; its hypotheses do not themselves prove
the forest closure, tail bound or certified gap.

## The explicit near-two form

Set

\[
 \eta=\frac1{20{,}000{,}000{,}000}.                    \tag{7}
\]

The [local pure-forest gap proof](erdos1052-terminal-prime-bounds.md#a-strict-abundance-gap-for-pure-forests)
gives that a finite closed pure squarefree forest of abundance below two
has abundance at most `2-eta`; the empty forest obeys the same bound. Take

\[
 T_C=\frac{16C}{\eta}.                                  \tag{8}
\]

If no row at most `T_C` is charged, the preceding prefix is pure, and (5)
gives

\[
 A_F\le(2-\eta)e^{\eta/16}<2-\frac\eta2.                \tag{9}
\]

For example, `e^(eta/16)<=1+eta/8` for `0<eta<=1`, which proves the strict
last inequality.

On the other hand, exact subtraction in (2) gives

\[
 2-A_F=\frac{2^C G+2}{2^a+1}<4\frac GD=4e^{-L}.         \tag{10}
\]

Consequently, if

\[
 L>\log(8/\eta),                                        \tag{11}
\]

there is a charged simple row `p<=T_C`.  Choose any repeated odd prime
`q` supplied by that row.  Since `2q` divides `p+1`,

\[
 q\le\frac{p+1}{2}
   \le\left(\frac8\eta+\frac12\right)C=:K_\eta C.      \tag{12}
\]

Let `q^e` be the full residual row at this base.  The abundance of this
single row is at most the abundance of the whole proper residual:

\[
 1+q^{-e}\le\frac{2^b}{D}=1+\frac GD.
\]

Therefore

\[
 \boxed{
 q^e\ge\frac DG=e^L,
 \qquad
 e\ge\frac{L}{\log(K_\eta C)}.
 }                                                       \tag{13}
\]

In particular, along any sequence satisfying

\[
 C\log(C+2)=o(L),                                       \tag{14}
\]

the forced exponent obeys `e/C -> infinity`.

## A polylogarithmic cost refinement

The proof of the [local receiver sieve](erdos1052-local-receiver-sieve.md)
has a stronger specialisation to the binary simple forest.  Its displayed
tail bound uses `a+1` only as an upper bound for the number of rows.  Here
the sharper bound is

\[
 |F|\le C.                                               \tag{15}
\]

Repeating that proof and truncating the dyadic blocks at `(C+1)^2`, rather
than `(a+1)^2`, gives absolute effective constants such that

\[
 \sum_{\substack{p\in F\\p>H}}\log(1+1/p)
 \ll e^{M_U}\left(
       \frac1{\log(3+H)}
       +\frac{\log\log(C+3)}{\log(3+U)}
      \right)
      +H^{-1/2}+(C+1)^{-1},                              \tag{16}
\]

where

\[
 M_U=\sum_{\substack{q\text{ fed by }F\\q\le U}}\frac1q.
\]

No other part of the sieve proof involves `a`: above `(C+1)^2`, (15)
bounds the reciprocal tail by `O((C+1)^{-1})`; below that point, the same
dyadic summation replaces `log log(a+3)` by `log log(C+3)`.

Apply (16) near two.  If there is no receiver below a sufficiently large
absolute constant `H` and `M_U<=1`, first choose `H` so that the first,
third terms in (16) are smaller than the fixed logarithmic distance
between `2-eta/2` and `2-eta`.  Then put

\[
 U=(\log(C+3))^K,                                       \tag{17}
\]

with a sufficiently large absolute effective `K`.  The second term is
`O(1/K)`, and the last tends to zero.  Thus for all sufficiently large
`C`, a forest with `A_F>2-eta/2` satisfies the alternative

\[
 \text{some receiver }q\le H
 \quad\hbox{or}\quad
 \sum_{\substack{q\le U\\q\text{ fed by }F}}\frac1q>1. \tag{18}
\]

Either branch of (18) contains an indirectly fed repeated prime

\[
 \boxed{q\le(\log(C+3))^{O(1)}}.                        \tag{19}
\]

The finitely many smaller values of `C` are already covered by the
explicit linear cutoff (12), so they can be absorbed by enlarging the
constant in (19).  Combining (19) with the residual-abundance comparison
in (13) gives

\[
 \boxed{e\gg\frac{L}{\log\log(C+3)}}.                   \tag{20}
\]

Consequently the repeated exponent satisfies `e/C -> infinity` under the
strictly weaker asymptotic condition

\[
 C\log\log(C+3)=o(L).                                   \tag{21}
\]

## Scope and relation to the tail results

The conclusions identify only one low repeated receiver.  They do not
bound the number of other receivers, the multiplicity distribution, or
the depth and width of the forest.  Thus it complements the
[vanishing-abundance carrier theorem](erdos1052-growing-transfer-vanishing-carrier-new.md):
most of the logarithmic transfer may still be carried by very high charged
rows.  Under (14), a row below `16C/eta` feeds a repeated base of
superlinear exponent.  Under the weaker condition (21), some
polylogarithmic repeated base has superlinear exponent, but its supplying
row need not be the low row supplied by the elementary cutoff.

The earlier [bounded-support tail](erdos1052-binary-transfer-support-tail.md)
forces an absolutely bounded receiver when the reciprocal mass of the
receiving support is bounded.  The [local receiver sieve](erdos1052-local-receiver-sieve.md)
gives finer polylogarithmic alternatives in terms of `a`; its cost-refined
form (16) gives (19).  The elementary linear cutoff remains useful because
it is explicit and avoids the sieve constants.  Both conclusions are
uniform in the entire receiving support and in all transfer multiplicities.
