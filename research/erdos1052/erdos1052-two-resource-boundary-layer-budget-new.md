# Boundary width has only two independent resources

The boundary decomposition in
`erdos1052-unbounded-boundary-budget-dichotomy-new.md` separates repeated
width, Mersenne terminals and repeated-column demand.  The repeated-width
term is not independent: every repeated odd base already consumes at least
two units of repeated-column demand.  Combining this observation with exact
column capacity collapses the three-way alternative to two resources.  The
same capacity can simultaneously be shared with the primitive layers from
all repeated sources.

This gives sharper necessary conditions for an unbounded boundary.  It does
not bound either remaining resource.

## Notation

Let `N` be unitary perfect.  Let `R` be its set of repeated odd prime bases,
and write

\[
 e_r=N.\operatorname{factorization}(r),\qquad
 E_R=\sum_{r\in R}e_r.
\]

Let `T` be the set of simple terminals in the complete simple-supplier
forest.  Split `T` into `M` Mersenne terminals, whose successor has no odd
factor, and `C` charged terminals, whose successor has an odd factor.  Put

\[
 K=|R|+M+C.                                           \tag{1}
\]

The exact repeated-column capacity argument already gives

\[
 C\le E_R.                                           \tag{2}
\]

## Exact two-resource boundary budget

Every repeated base has exponent at least two.  Therefore

\[
 2|R|\le E_R.                                        \tag{3}
\]

Equations (1)--(3) give the exact integer estimate

\[
 \boxed{
 M\ge K-E_R-\left\lfloor E_R/2\right\rfloor,
 \qquad
 2K\le2M+3E_R.
 }                                                    \tag{4}
\]

Thus the `many repeated bases` branch of the earlier three-way alternative
is already contained in repeated exponent mass.  In particular

\[
 \boxed{\max(M,E_R)\ge {2K\over5}.}                  \tag{5}
\]

More flexibly, for any fixed `0<=theta<2/3`, either

\[
 E_R\ge\theta K
\]

or

\[
 M\ge (1-3\theta/2)K.                                \tag{6}
\]

Let `S_j` denote the sum of the first `j` rational primes and put

\[
 q=\max\left(0,K-E_R-\lfloor E_R/2\rfloor\right).
\]

The prime-index cost for distinct Mersenne terminals then makes (4)
quantitative:

\[
 \boxed{a+1\ge S_q},\qquad a=v_2(N).                 \tag{7}
\]

For example, if `E_R=o(K)` then `q=(1-o(1))K`, so the elementary first-prime
sum bound gives

\[
 a=\Omega(K^2\log K).                                \tag{8}
\]

Compared with the earlier condition `|R|+E_R=o(K)`, (8) needs only
`E_R=o(K)`, because (3) automatically makes `|R|=o(K)`.

## All repeated-source layers share the same two resources

For a repeated row `p^e`, write `e=2^s m` with `m` odd, and define its
eligible plus-factor layer count by

\[
 \ell(e)=
 \begin{cases}
   \tau(m),&s\ge1,\\
   \tau(e)-1,&s=0.
 \end{cases}                                         \tag{9}
\]

Let

\[
 L=\sum_{p\in R}\ell(e_p).
\]

Choose one exact-order primitive prime for every eligible layer.  Classify
each chosen source--target occurrence as repeated or simple according to its
target prime.  Let `x` be the number of chosen repeated occurrences.
Within one repeated source, two different eligible layers cannot choose the
same target prime, because that prime would then have two different exact
orders.  Across different sources the target prime may coincide, but the
source--target pairs are still distinct.  Thus the `x` choices give `x`
distinct source--target valuation occurrences into repeated columns, each
of valuation at least one.

Every chosen simple prime is directly supplied by its repeated source.
Chosen simple roots are distinct, and their complete simple-descendant
components are disjoint: a collision, including one root lying below
another, would give a simple column two distinct incoming occurrences.
Consequently their selected terminal descendants are distinct.

For every charged terminal choose one odd output prime.  Terminality makes
that prime repeated.  The resulting `C` source--target occurrences are
distinct because the charged terminals are distinct simple source rows.
They are also disjoint from the `x` primitive occurrences, whose sources
are repeated rows.  Hence these are `x+C` distinct valuation occurrences
into repeated columns.  Exact incoming valuation balance at those columns
therefore gives

\[
 x+C\le E_R.                                         \tag{10}
\]

The remaining `L-x` simple layers inject into the `M+C` terminals.  Hence

\[
 L-x\le M+C.                                         \tag{11}
\]

Adding (10)--(11) without double-counting the charged terminals yields

\[
 \boxed{L\le M+E_R.}                                 \tag{12}
\]

This is the actual-boundary form of the shared primitive-layer budget.  In
particular, because `tau(n)>=1+Omega(n)`, it implies

\[
 \boxed{
 |R_{\rm even}|+
 \sum_{p\in R_{\rm even}}\Omega(\operatorname{oddpart}(e_p))+
 \sum_{p\in R_{\rm odd}}\Omega(e_p)
 \le M+E_R.
 }                                                    \tag{13}
\]

The older Pratt replenishment argument contains a stronger weighted version
after a binary/residual cut.  The point of (12) is its direct compatibility
with the current `CoreBoundary` variables and with (4): both boundary width
and all primitive layers spend the same two global resources.

## What remains open

Neither resource is uniformly bounded.  A Mersenne-heavy family can pay the
prime-index cost by letting `a` grow, while a repeated-heavy family can let
`E_R` grow through many exponent-two bases, a few very large exponents, or a
mixture.  Equations (4), (7) and (12) eliminate repeated width as a third
independent escape and sharpen the accounting, but they do not prove a
uniform bound on `a`.
