# Bounded boundary: growing repeated exponent or several dense pure tails

This note sharpens the bounded-boundary side of the global escape in
`erdos1052-wiki-boundary-depth-synthesis-new.md`.  It uses the limiting-forest
argument and unary-chain irrationality from `erdos1052-one-terminal-chain.md`,
and the rational-product overlap theorem from
`erdos1052-many-path-overlap.md`.  The conclusion is a dichotomy, not a
uniform bound.

Let `N_j` be unitary perfect numbers with

\[
 a_j=v_2(N_j)\longrightarrow\infty,
\]

and suppose that

\[
 K_j=|R_j|+|T_j|\le K.                                  \tag{1}
\]

Here `R_j` is the set of repeated odd bases and `T_j` is the set of
terminal simple bases.  After passing to a subsequence, at least one of the
following occurs; the second is guaranteed when the first fails.

1. **A fixed repeated base has growing exponent.**  Some odd prime `r`
   occurs in every sufficiently late `N_j` and
   `v_r(N_j) -> infinity`.

2. **Several pure tails survive.**  The limiting simple forest contains
   `h` disjoint infinite unary tails, with `2 <= h <= K`.  Beyond finite
   prefixes every edge on those tails is pure:

   \[
   q_{i,n+1}+1=2^{u_{i,n}}q_{i,n},\qquad u_{i,n}\ge1.  \tag{2}
   \]

   The product of their normalised limits is rational.  Consequently, if
   `z_1 <= z_2 <= ...` are their merged cumulative dyadic positions (ties
   retained), then

   \[
   z_n=O(\rho_h^n)                                      \tag{3}
   \]

   for the strict rate `rho_h < lambda_h` proved in
   `erdos1052-many-path-overlap.md`, where `lambda_h` is the positive root
   of the `h`-step Fibonacci characteristic equation.  In particular the
   number of tail vertices through cumulative position `Z` is
   `Omega_h(log Z)`.

In alternative 1, the boundary results found through the LTS Wiki add a
further restriction.  Writing

\[
 v_r(N_j)=2^{s_j}m_j,\qquad m_j\ \text{odd},            \tag{4}
\]

the common bound (1) gives

\[
 \Omega(m_j)\le K,\qquad \tau(m_j)\le K+1.             \tag{5}
\]

Thus, after another subsequence, exponent growth in alternative 1 is caused
by `s_j -> infinity` or by at least one moving odd prime divisor of `m_j`
tending to infinity.  It cannot be caused by an increasing number of odd
prime factors counted with multiplicity. Quantitatively, for every such
exponent `e=2^s m`, either

\[
 s\ge\tfrac12\log_2 e
 \quad\hbox{or}\quad
 P^+(m)>e^{1/(2K)},                                    \tag{6}
\]

where `P^+(m)` is the largest prime divisor of `m` (and the second
alternative is omitted when `m=1`).

## Proof of the dichotomy

Use the diagonal subsequence from the bounded-terminal limiting-forest
argument.  For every fixed odd prime, its exponent is eventually constant
(possibly zero) or tends to infinity.  The chain-tail abundance estimate
gives a uniform tail in the prime size, so the limiting odd abundance is
exactly two.  The limiting simple forest has at most `K` terminals.  After
its finitely many initial merge or branch points, its infinite part is a disjoint union of
unary tails.  Unary-chain irrationality excludes exactly one infinite tail,
so their number `h` satisfies

\[
 2\le h\le |T|\le K.                                   \tag{7}
\]

Suppose alternative 1 fails.  Every repeated prime which survives as a
fixed base then has a finite eventually constant exponent.  A fixed simple
row has a fixed successor, so every repeated prime receiving an odd factor
from an edge of the limiting forest is itself a fixed repeated base.  The
total number of valuation units which all such edges can send to fixed
repeated bases is bounded by the sum of their eventual exponents.  This is a
finite integer because there are at most `K` repeated bases.  Therefore only
finitely many edges of the limiting unary tails have any odd repeated output.

Beyond those edges there are no off-tail simple children, by the definition
of the disjoint unary tails, and no repeated output.  The complete odd part
of the successor at such an edge is its unique simple child.  This proves
(2).

All fixed rows outside these pure suffixes contribute one finite rational
abundance factor. Moving simple mass tends to one by the uniform tail bound,
and moving repeated bases also contribute a factor tending to one;
fixed repeated bases have eventually constant exponent by the present case.
Since the full limiting odd abundance is two, the product of the pure-tail
abundances is rational.  For tail `i`, if

\[
 S_{i,n}=\sum_{k<n}u_{i,k},\qquad
 x_i=\lim_n q_{i,n}/2^{S_{i,n}},
\]

then its abundance is `(q_{i,0}+1)/x_i`.  Hence
`prod_i x_i` is rational.  The hypotheses of the merged-overlap theorem now
hold verbatim, giving (3).  Its logarithmic vertex-count consequence follows
by taking logarithms of `z_n <= C rho_h^n`.

Finally, (5) is the `odd_order_size` / `component_valuations` consequence
recorded and independently checked in
`erdos1052-wiki-boundary-depth-synthesis-new.md`.  If both `s_j` and every
odd prime divisor of `m_j` were bounded, then (5) would leave only finitely
many possible `m_j`, contradicting growth of the exponent.  This proves the
qualitative assertion. For (6), if `2^s < sqrt(e)` then `m>sqrt(e)`, while
`Omega(m)<=K` gives `m <= P^+(m)^K`.

## Scope

The first alternative remains viable: a fixed repeated base may have a
rapidly growing dyadic exponent, or a bounded number of moving odd exponent
primes.  The second alternative also remains viable: the rational-product
overlap theorem forces dense marks but does not prove that the product of two
or more pure prime-path abundances is irrational.  Thus this result removes
the mixed possibility in which bounded repeated capacities continue to
charge infinitely many edges, but it does not prove the uniform `v_2` bound.
