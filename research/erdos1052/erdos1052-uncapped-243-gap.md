# An uncapped abundance gap for the transfer-243 core

Consider the classified residual core

\[
3^5,\qquad 61,\qquad31,
\]

with binary transfer `D=3^5=243`.  The simple binary forest cannot use
3, 31 or 61 as a simple vertex: 3 is repeated, while the sole copies of
61 and 31 are already supplied inside the residual chain.  At every simple
row its repeated-supported output is therefore a power of 3.  Across the
binary seed and all simple rows, the product of those outputs is `3^5`.

The exact verifier `erdos1052-transfer243-uncapped-gap.py` proves that no
such finite forest has abundance in the half-open interval

\[
\left[\frac{243}{128}-10^{-18},\frac{243}{128}\right). \tag{1}
\]

There is no bound on the forest's simple rows, forks, roots or terminals.
Forests that have already reached the upper endpoint are discarded because
adding rows only increases abundance.  Thus (1) is an interval exclusion,
not an upper bound on every abstract local forest.  The search visits
3,766,907 states; the largest finite row horizon is

\[
2^{65}-2=36,893,488,147,419,103,230,
\]

and the maximum number of visible roots in a state is 11.

## Search coverage

A state records the increasing row prefix, its exact rational abundance,
its current simple roots and the unspent divisor of `3^5`.  For every subset
of roots, the verifier enumerates all rows

\[
p+1=2^b3^j\prod_{q\in C}q
\]

through the current exact horizon, with `3^j` dividing the unspent budget.
It divides the budget by `3^j` after accepting a row.  Any final unspent
power is allowed as direct seed output, so the search does not assume where
the five units of 3-charge occur.  It rejects 3, 31 and 61 as simple rows.
The primality filter rejects only certified composites; retaining base-2
pseudoprimes is a conservative relaxation.

At a prefix of abundance `B`, every future vertex is assigned either to a
currently visible root or to a not-yet-seen terminal.  Vertices assigned to
one endpoint lie on one ancestry chain.  If its first omitted vertex is
`w`, successive ancestors are at least `2^j(w-1)+1`, so telescoping gives
chain abundance at most `(w+1)/(w-1)`.  Its relative deficit is therefore

\[
1-\frac{w-1}{w+1}=\frac2{w+1}.                     \tag{2}
\]

For several chains with abundance factors `F_i`,

\[
1-\frac1{\prod_iF_i}
 \le\sum_i\left(1-\frac1{F_i}\right).               \tag{3}
\]

This follows by expanding the complementary product, or inductively from
`1-xy <= (1-x)+(1-y)` for `0<x,y<=1`.  Thus the verifier may safely add
the deficits (2).  For `r` visible roots and a next-row cutoff `H`, their
total is at most `2r/(H+1)`.

An unseen terminal has successor `2^u3^j`.  In the dyadic block of
successors `[2^n,2^(n+1))`, the exponent pair `(u,j)` has at most `n+1`
possibilities, and each contributes relative deficit at most `2/2^n`.
The remaining smooth-terminal tail from block `N` is bounded by

\[
\sum_{n\ge N}\frac{2(n+1)}{2^n}
=\frac4{2^N}\left(\binom{N+1}{0}+\binom{N+1}{1}\right)
=\frac{4(N+2)}{2^N}.                                \tag{4}
\]

The helper also enumerates the possible terminals in the next 16 blocks
before applying (4).  It permits arbitrary `j`, ignoring the remaining
charge budget, so it only enlarges the continuation space.  Once (3), using
the visible-root and unseen-terminal bounds, cannot reach the lower endpoint
in (1), the state is pruned.  Otherwise every next row through the resulting
dyadic horizon is enumerated.  Exhaustion therefore proves (1) for arbitrary
terminal count.

## Consequence

For an actual binary group with exponent `a`,

\[
A=\frac{243/128}{1+2^{-a}},\qquad
\frac{243}{128}-A=\frac{243/128}{2^a+1}.
\]

An actual binary group has abundance below the upper endpoint, so (1) forces
it below the lower endpoint.  Combining this with the exact gap identity
gives

\[
2^a+1<\frac{243}{128}10^{18}
      =1,898,437,500,000,000,000<2^{61},
\]

so `a<=60`.  The independently audited Pratt-weight and supplier-collision
certificate already excludes every `a<=80` for this residual core.  Hence
the transfer-243 core has no candidate, without a terminal cap.

This closes only the classified `3^5,61,31` residual core.  The reductions
leading to that core and the small-exponent alternatives outside it are not
formalised or re-proved by this search.

Exact completed run:

```text
python3 erdos1052-transfer243-uncapped-gap.py --den 1000000000000000000 --states 10000000
uncapped D=243 gap of 1e-18 verified
```
