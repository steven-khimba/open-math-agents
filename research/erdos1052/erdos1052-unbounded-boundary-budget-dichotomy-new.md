# Unbounded boundary must spend repeated demand or Mersenne cost

The boundary--depth estimate leaves an escape in which

\[
 K=|R|+|T|
\]

is unbounded. Here `R` is the set of repeated odd prime bases and `T` is
the set of simple terminals. This note gives an exact decomposition of that
boundary and a quantitative three-way alternative. It does **not** bound
`K`.

The forest Euler identity and the repeated-row Euler-product bound already
occur separately in the research tree. The new point here is their
combination with exact repeated-column capacity and distinct Mersenne costs
to control the actual boundary cardinality used by `CoreBoundary`.

Let `N` be unitary perfect and put `a=v_2(N)`. Let `P` be its set of
simple odd prime bases. Direct an edge `p -> q` in `P` when `q | p+1`.
Every `q` in `P` has at most one parent, because its required incoming
valuation is one, and every edge strictly decreases the prime. Thus this is
a finite forest.

Write `U` for its number of roots, `T` for its number of terminals,
`d_p` for the number of simple children of `p`, and

\[
 B=\sum_{p\in P}\max(d_p-1,0)
\]

for its branching excess. Then

\[
 \boxed{T=U+B},\qquad \boxed{K=|R|+U+B}.              \tag{1}
\]

Indeed the forest has `|P|-U` edges, so

\[
 \sum_{p\in P}(d_p-1)=-U.
\]

The terminal terms contribute `-T`, unary terms contribute zero, and the
remaining terms contribute `B`. This proves (1). In particular the wiki
boundary is exactly repeated width plus external-root width plus simple
branching excess; it is not an unrelated auxiliary cardinality.

## Terminals consume one of two finite resources

Split the terminals into two sets. A Mersenne terminal has

\[
 p+1=2^c,
\]

and a charged terminal has a nontrivial odd factor in `p+1`. Let their
counts be `M` and `C`, so `T=M+C`.

Every odd factor of the successor of a terminal is a repeated base: it must
occur in `N`, and terminality excludes a simple child. A charged terminal
therefore supplies at least one valuation unit to a repeated column. If
`e_r=N.factorization(r)` and

\[
 E_R=\sum_{r\in R}e_r,
\]

then exact column balance gives

\[
 \boxed{C\le E_R}.                                    \tag{2}
\]

For a Mersenne terminal, its row has dyadic cost `c>=2`. Distinct terminals
have distinct `c`. The sum of the dyadic costs of all odd rows is `a+1`, so

\[
 a+1\ge\sum_{p\text{ Mersenne terminal}}c
      \ge2+3+\cdots+(M+1)=\frac{M(M+3)}2.             \tag{3}
\]

Define the exact elementary cap

\[
 m(a)=\max\left\{m\in\mathbb N:\frac{m(m+3)}2\le a+1\right\}.
\]

Equations (1)--(3) give the global boundary budget

\[
 \boxed{
 U+B=T\le m(a)+E_R,
 \qquad
 K\le |R|+m(a)+E_R.
 }                                                       \tag{4}
\]

This also gives, whenever `R` is nonempty,

\[
 \boxed{
 \max_{r\in R}e_r\ge
 \frac{\max(0,K-|R|-m(a))}{|R|}.
 }                                                       \tag{5}
\]

Taking the ceiling of the right side gives the integer form. Formula (5) is
useful when the boundary is large compared with both the repeated width and
`sqrt(a)`.

## A three-way alternative for unbounded boundary

Since `K=|R|+M+C`, at least one of the following holds for every unitary
perfect number:

1. `|R| >= K/3`;
2. `M >= K/3`, and hence
   \[
   a+1\ge\frac{(K/3)(K/3+3)}2;
   \]
3. `E_R >= C >= K/3`.

Thus an unbounded-boundary family must have, after passing to a subsequence,
at least one of: linearly many repeated bases; linearly many distinct
Mersenne terminals, forcing quadratic dyadic cost; or linearly growing total
repeated-column demand.

More sharply, if `|R|=o(K)` and `M=o(K)`, then

\[
 E_R\ge(1-o(1))K.                                     \tag{6}
\]

If the repeated width is bounded, (6) forces the exponent of some repeated
row to diverge, although its base may move with the member of the family.
If both `|R|` and `E_R` are `o(K)`, then `M=(1-o(1))K` and (3) gives

\[
 a\ge\left(\frac12-o(1)\right)K^2.                  \tag{7}
\]

These conclusions separate a genuinely wide repeated core from a narrow
core carrying high exponents and from a Mersenne-heavy simple boundary.

## The many-repeated-bases branch cannot carry the abundance

There is a complementary restriction on the first alternative. The
abundance contributed by all repeated odd rows is uniformly bounded:

\[
 A_R=\prod_{r\in R}(1+r^{-e_r})
 \le\prod_{r\text{ odd prime}}(1+r^{-2})
 =\frac{12}{\pi^2}.                                  \tag{8}
\]

Writing

\[
 A_P=\prod_{p\in P}(1+p^{-1}),
\]

the unitary-perfect identity is

\[
 (1+2^{-a})A_RA_P=2.
\]

Consequently

\[
 \boxed{A_P\ge\frac{\pi^2}{6(1+2^{-a})}}.           \tag{9}
\]

If the least repeated base tends to infinity along a family, then the tail
of `sum_p p^-2` shows `A_R -> 1`. Since unbounded `K` implies `a ->
infinity` (the `K` boundary rows are distinct and each odd row costs at least
one dyadic unit), one obtains

\[
 \boxed{A_P\longrightarrow2}.                        \tag{10}
\]

Otherwise a subsequence retains a fixed repeated prime base. Thus the
linearly-many-repeated-bases branch itself splits into a fixed repeated
anchor or a simple sector whose abundance approaches two. Equation (10)
does not make the simple sector successor-closed: its payments to the moving
repeated bases are exactly the obstruction, so the strict gap for pure
forests cannot be applied without further work.

## What remains open

The alternatives are necessary conditions, not contradictions. Repeated
width can grow linearly with `K`; a bounded number of moving repeated bases
can carry exponents comparable to `K`; and many distinct Mersenne terminals
are not known impossible. In the least-repeated-base escape, simple abundance
approaching two forces substantial charged interaction but does not by itself
control its support.

The useful reduction is that an unbounded boundary cannot be treated as one
featureless case. It must be attacked through one of three physical resources:
repeated width, repeated valuation demand, or the quadratic dyadic cost of
Mersenne terminals. This complements the bounded-boundary depth dichotomy but
does not prove the uniform `v_2` bound.

As a finite consistency check, the five known unitary perfect numbers were
reconstructed by `erdos1052-exact-ledger-check.py`. Direct extraction of
`R,P,T,M,C,U,B,E_R` from those factorizations satisfies (1)--(5); this is a
regression check, not part of the proof.
