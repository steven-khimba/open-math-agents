# Boundary width or simple-forest depth must escape

This note combines the checked `CoreBoundary` results found through the LTS
Wiki with the local simple-forest framework.  It gives a new global
two-parameter bound and isolates the remaining escape more sharply.  It does
**not** prove that either parameter is uniformly bounded.

The external inputs are:

* `CoreBoundary.shifts_bound` and `CoreBoundary.component_valuations` from
  [the accepted LTS proof](https://github.com/lefttosolve2/open-math-agents/blob/0ec33fa095066a575ed14d320eb9e77b4e89e93e/proofs/Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H3.R1.H1.R1.H1.R3.H3.R1.H2.R1.H1.lean#L1-L390),
  found via the LTS Wiki;
* `CoreOrders.odd_order_size` from the same file; and
* `OMA.BoundedPrimeComponents.valuation_bound` from
  [this accepted LTS proof](https://github.com/lefttosolve2/open-math-agents/blob/0ec33fa095066a575ed14d320eb9e77b4e89e93e/proofs/Erdos1052.erdos_1052.R6.H2.R2.H2.R2.H2.lean#L199-L215),
  also found via the LTS Wiki.

Attributed local extractions of `CoreOrders.odd_order_size`, its
primitive-divisor dependencies, `CoreBoundary.shifts_bound` and
`CoreBoundary.component_valuations` have compiled with the pinned toolchain
and standard axioms. The bounded-prime-support theorem has also been compiled
and independently reviewed in a separate attributed local extraction. The
boundary source retains the upstream open conjecture
declaration for context; neither checked theorem depends on it.

## The boundary parameters

Let `N` be unitary perfect and put

\[
 a=v_2(N).
\]

Let `R` be the set of repeated odd bases of `N`, and let `P` be the set of
simple odd bases.  On `P`, draw an edge `p -> c` when `c | p+1`.  Let `T` be
the simple terminals, namely the elements `p` of `P` for which no `c` in `P`
divides `p+1`.  Put

\[
 K=|R|+|T|.                                             \tag{1}
\]

Every simple base has at most one simple parent: two distinct simple rows
cannot both supply its single required valuation copy.  Moreover an edge
strictly decreases the prime, because an odd divisor `c` of the even number
`p+1` satisfies `c <= (p+1)/2 < p`.  The simple graph is therefore a finite
forest.

Let `d` be the maximum number of simple vertices on a root-to-terminal path,
and put `D=max(1,d)`.  If `P` is empty, take `d=0`.

The checked `shifts_bound` theorem says that the union of the odd prime
supports of

\[
 2^a+1\quad\hbox{and}\quad r^{e_r}+1\ (r\in R)
\]

has cardinality at most `K`.  In particular every root of the simple forest
belongs to a set of at most `K` boundary primes.  This recovers the intuitive
meaning of (1): repeated columns and terminal rows control all entry and exit
support of the simple forest, even though they need not control its interior.

## A global support bound from boundary width and depth

Choose one terminal descendant below each simple vertex.  All vertices
assigned to a fixed terminal lie on that terminal's unique ancestor chain,
so at most `d` vertices are assigned to it.  Hence

\[
 |P|\le |T|d.                                          \tag{2}
\]

Since `2` is also a prime divisor of `N`, equations (1)--(2) give

\[
 |N.\operatorname{primeFactors}|
   =1+|R|+|P|
   \le1+|R|+|T|d
   \le1+KD.                                            \tag{3}
\]

Apply the checked bounded-component theorem with `H=1+KD`.  It gives the
explicit two-parameter estimate

\[
 \boxed{
 a\le \left(2^{1+KD}\right)^{2^{1+KD}}.
 }                                                       \tag{4}
\]

Thus any hypothetical sequence of unitary perfect numbers with `a ->
infinity` has, after passing to a subsequence, one of two forms:

1. `K -> infinity` (boundary-width escape); or
2. `K` stays bounded and `d -> infinity` (deep simple-forest escape).

This is stronger than merely saying that total prime support grows: in the
second branch the growth must occur along arbitrarily long simple ancestry
chains, rather than through additional repeated columns or terminals.

## Uniform exponent complexity on the bounded-boundary branch

The same checked declarations constrain every component exponent by this
single boundary parameter.  Write

\[
 e_r=2^{s_r}m_r,\qquad m_r\text{ odd},                 \tag{5}
\]

for `r` in `R`.  Applying `odd_order_size` directly to `r^{e_r}+1` gives

\[
 \tau(m_r)\le
 \begin{cases}
 K,&s_r>0,\\
 K+1,&s_r=0.
 \end{cases}                                           \tag{6}
\]

Indeed `oddQuotientIndices(e_r)` has cardinality `tau(m_r)` when `e_r` is
even, and `tau(m_r)-1` when it is odd; its distinct exact-order primes lie in
the common successor support bounded by `K`.  Consequently

\[
 \boxed{\Omega(m_r)\le K}                              \tag{7}
\]

because `prod_i (v_i+1) >= 1+sum_i v_i`.  The checked
`component_valuations` theorem gives the compatible pointwise statement

\[
 v_l(e_r)\le K                                         \tag{8}
\]

for every odd prime `l`.

There is an analogous binary statement.  Write `a=2^u m`, with `m` odd.  If
`u>0`, apply `odd_order_size` to base `2^(2^u)` and exponent `m`.  If `u=0`,
use the standard seed primitive representatives, with only the order-six
exception recorded in `erdos1052-exterior-divisor-layer-bound-new.md`.
Since the binary seed support is also contained in the support bounded by
`K`, both cases give

\[
 \boxed{\tau(m)\le K+1,\qquad \Omega(m)\le K.}         \tag{9}
\]

Equations (6)--(9) are simultaneous: one common `K`, rather than a separate
support parameter for every row, controls the odd divisor complexity of the
binary exponent and every repeated exponent.

Therefore, on the bounded-`K` escape branch from (4), neither unboundedly
many odd exponent-prime factors nor unbounded odd multiplicity can explain
the failure of a uniform bound.  Every large exponent must instead obtain
its size from a growing dyadic part or from one of at most `K` moving odd
prime factors, while the physical simple forest develops unbounded depth.

## What remains open

Equation (4) reduces this route to two concrete missing controls: uniformly
bound `K` and bound the simple-forest depth `d` in terms of `K` (or otherwise
rule out both escape branches). Either control alone still leaves the other
escape branch. The wiki lemmas prove neither. The local moving-sink construction shows why a bound on
`d` cannot come from a fixed sink abundance charge or proportional
logarithmic loss alone; full exterior ancestry or descendant closure must be
used.

The boundary-width branch is also still viable.  The exact dyadic balance
only gives `K <= a+1`, which is circular for the desired uniform bound.
Primitive-divisor counting explains how a large boundary can be forced, but
does not make it impossible.  Thus the genuinely new conclusion here is the
boundary-or-depth dichotomy (4), together with the bounded exponent
complexity (6)--(9) on its deep-forest side, not a solution of Erdős 1052.
