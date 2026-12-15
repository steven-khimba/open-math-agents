# Exact boundary cost and domination of the scalar layer count

This note audits the proposed synthesis of three ingredients in the
unbounded `CoreBoundary` branch:

1. the exact two-resource budget for repeated exponent mass and Mersenne
   terminals;
2. the cumulative prime-index cost of the Mersenne terminals; and
3. the all-source primitive-layer count.

There is one exact strengthening of the dyadic estimate.  There is also a
structural obstruction to obtaining anything further from the *cardinality*
version of the primitive-layer budget: that layer count is already at most
half of the repeated exponent mass.  Thus it contributes no third scalar
constraint.  This does not weaken the older weighted Pratt-replenishment
theorem, which retains order and branch-cost information discarded here.

## Notation

Use the notation of
`erdos1052-two-resource-boundary-layer-budget-new.md`.  Thus $R$ is the
set of repeated odd bases,

\[
 E_R=\sum_{r\in R}e_r,
\]

and the simple terminals split into $M$ Mersenne terminals and $C$
charged terminals.  The actual boundary size is

\[
 K=|R|+M+C.                                           \tag{1}
\]

Write $\ell_j$ for the $j$-th rational prime,
$S_m=\sum_{j=1}^m\ell_j$, and $S_0=0$.  For a repeated exponent
$e=2^s m$, with $m$ odd, put

\[
 \lambda(e)=
 \begin{cases}
   \tau(m),&s\ge1,\\
   \tau(e)-1,&s=0,
 \end{cases}
 \qquad
 L=\sum_{r\in R}\lambda(e_r).                       \tag{2}
\]

The quantity $L$ is the eligible primitive plus-layer count previously
denoted by \(\ell(e)\) source by source.  A different letter is used here
to avoid collision with the rational primes \(\ell_j\).

## The boundary rows must be paid in addition to the Mersenne indices

For every odd prime-power row $x$, let $d(x)=v_2(x+1)$.  The exact
dyadic ledger is

\[
 \sum_{x\text{ odd row}}d(x)=a+1,
 \qquad a=v_2(N).                                    \tag{3}
\]

Repeated rows, charged terminal rows and Mersenne terminal rows are three
disjoint sets of rows.  Every row in the first two sets has dyadic cost at
least one.  A Mersenne terminal $t=2^{c_t}-1$ has cost $c_t$.  Therefore

\[
\boxed{
 a+1\ge |R|+C+\sum_{t\in\mathcal M}c_t
      =K-M+\sum_{t\in\mathcal M}c_t
      \ge K-M+S_M .
}                                                     \tag{4}
\]

The last inequality uses the fact that the $c_t$ are distinct rational
primes.  Formula (4) is stronger than retaining only the Mersenne rows,
which gives $a+1\ge S_M$: it also pays every other boundary row and has no
overlap because all payments in (3) are row-indexed.

The exact two-resource budget gives

\[
 M\ge q,
 \qquad
 q=\max\!\left(0,K-E_R-\left\lfloor E_R/2\right\rfloor\right). \tag{5}
\]

For fixed $K$, the function $f(m)=K-m+S_m$ is strictly increasing,
because

\[
 f(m+1)-f(m)=\ell_{m+1}-1>0.
\]

Combining (4) and (5) consequently gives the exact aggregate lower bound

\[
\boxed{
 a+1\ge K-q+S_q .
}                                                     \tag{6}
\]

This improves the previous $a+1\ge S_q$ by the unavoidable $K-q$
non-Mersenne boundary-row costs.  With the elementary first-prime estimate
already proved in
`erdos1052-mersenne-terminal-prime-index-cost-new.md`, it also gives

\[
 a+1\ge K-q+
 \frac{q^2}{16}\log\!\left(\frac q2+1\right).       \tag{7}
\]

No assertion about the existence or distribution of Mersenne primes is
used.

## The scalar primitive-layer budget is dominated by exponent mass

For every repeated exponent $e\ge2$,

\[
\boxed{2\lambda(e)\le e,}                            \tag{8}
\]

with equality if and only if $e=2$.

Indeed, first suppose $e=2^s m$ is even.  Then $s\ge1$, so

\[
 \lambda(e)=\tau(m)\le m\le e/2.
\]

Equality in both inequalities requires $s=1$ and $\tau(m)=m$.  Since
$m$ is odd, this happens only at $m=1$, hence at $e=2$.

If $e$ is odd, then $e\ge3$.  Every proper divisor $d<e$ satisfies
$d\le e/3$, because the odd integer $e/d$ is at least three.  The
$\tau(e)-1$ proper positive divisors are distinct integers in
$[1,\lfloor e/3\rfloor]$.  Hence

\[
 \lambda(e)=\tau(e)-1\le\lfloor e/3\rfloor<e/2.
\]

Summing (8) over the repeated support proves

\[
\boxed{2L\le E_R,}                                   \tag{9}
\]

with equality precisely when every repeated exponent is two.
More precisely, if (R_o) is the set of odd-exponent repeated rows and
(R_{e,>2}) the set of even-exponent repeated rows whose exponent is not
two, integrality and the equality statement in (8) give

\[
 \boxed{
  2L+|R_o|+2|R_{e,>2}|\le E_R .
 }                                                     \tag{10}
\]

The gap is at least one for an odd exponent and, being a positive even
integer, at least two for an even exponent other than two.

In particular, the full-graph charging result

\[
 L\le M+E_R                                           \tag{11}
\]

is, as a scalar inequality in $L,M,E_R$, automatically implied by (9)
without using any graph structure.  If one tries to feed (11) back into
the Mersenne lower bound, it gives $M\ge L-E_R$, but (9) makes this lower
bound nonpositive.  Thus the combined lower bound

\[
 M\ge
 \max\!\left(0,
 K-E_R-\lfloor E_R/2\rfloor,
 L-E_R\right)
\]

is exactly (5); the primitive-layer cardinality does not increase $q$.

There is a concrete unbounded countermodel to any argument using only
these scalar inequalities.  For every integer (n\ge2), assign

\[
 |R|=L=K=n,\qquad E_R=2n,\qquad M=C=q=0,\qquad a=n-1. \tag{12}
\]

This simultaneously saturates (2|R|\le E_R), (9), and the boundary-row
cost (a+1\ge K), while satisfying the terminal-capacity and
primitive-layer inequalities.  It is only an integer-ledger countermodel,
not an arithmetic graph and not a claimed unitary perfect number.  Its
role is to prove that no contradiction, hence no uniform bound on (K),
can follow from those aggregate inequalities alone.

## Consequence for the unbounded-boundary programme

Equations (6) and (9) sharply delimit what these three aggregate resources
can prove.  The prime-index cost strengthens the dyadic lower bound, but it
still permits $a$ to grow.  The primitive-layer *count* cannot obstruct
the repeated-heavy escape, and its extremal case is exactly the difficult
one in which all repeated exponents equal two.

Therefore a further attack on unbounded $K$ cannot come from another
linear recombination of $K,M,E_R,L$.  It must retain information erased by
these four counts, for example the weighted primitive-root costs and
branch separation in `erdos1052-pratt-replenishment.md`, exact-order target
congruences, or an abundance loss attached specifically to exponent-two
sources.  The present note is a necessary-condition audit, not a proof of a
uniform boundary bound and not a construction of unitary perfect numbers.
