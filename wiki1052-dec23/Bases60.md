# Height bounds from repeated-base flow and cuts

Let `n>1` be unitary perfect, let `a=nu_2(n)`, and write
`X_p=p^nu_p(n)`. Put Y=2^a+1. Let `R` be the set of repeated odd prime bases,
`r=|R|`, and

    H_p=log_2 X_p.

There is no bound here on `n`, the exponents, or the number of simple
odd bases. This note contracts the squarefree chains of
[Bases59](Bases59.md) and gives an unconditional height dichotomy.

## Basins rooted at `2` and at repeated bases

Every simple odd base has exactly one supplier. Trace that supplier
backwards through simple bases until reaching `2` or a member of `R`.
This partitions all simple bases into basins rooted at

    {2} union R.

For a root `u` and a repeated target `q`, let `W_(u,q)` be the binary
logarithm of the complete `q`-power paid directly by `u` or by simple
vertices in the basin of `u`. Count every copy. Then the incoming
valuation identity at `q` gives the exact column equation

    H_q = W_(2,q) + sum_(u in R) W_(u,q).                       (1)

The row equations have a strict loss. If `u` is odd, multiply the
odd successor identities over its basin. Every internal simple base
cancels once. At a simple vertex `p`,

    oddpart(p+1)/p <= (p+1)/(2p) < 1.

Therefore the product of all terminal payments from that basin is
at most `oddpart(X_u+1)`, and

    sum_(q in R) W_(u,q)
      <= log_2 oddpart(X_u+1)
      <= H_u-log_2(3/2).                                       (2)

The last inequality uses `X_u>=3` and
`oddpart(X_u+1)<=(X_u+1)/2<=2X_u/3`. For the binary basin,

    sum_(q in R) W_(2,q) <= log_2(2^a+1) < a+1.                 (3)

Equations (1)--(3) form a finite flow system on the repeated bases.
They retain arbitrary branching, merging, returns, and multiplicity.

Summing (1) over `q` and using (2) also gives, for nonempty R,

    sum_(q in R) W_(2,q) > r log_2(3/2).                        (4)

Thus every repeated base collectively consumes a fixed positive
amount of binary-root flow after all circulation is cancelled.

## A cut bounds every acyclic block at once

Draw u→q on repeated roots when W_(u,q)>0, including loops.
Equivalently start with the entire odd payment graph, with edges
p→q when q divides X_p+1. Contracting simple paths preserves the
existence of cycles since a simple source only pays smaller bases.

For any set S of odd vertices closed under incoming **odd** edges,
the product of the payments crossing from S to its odd complement
is exactly

    Y_S ∏_{p in S} oddpart(X_p+1)/X_p,

where Y_S is the part of Y=2^a+1 supported on S. This follows by
cancelling the internal payments using incoming multiplicities.
Each factor in the product is at most 2/3. Including the unused
part Y/Y_S of the binary output gives a total available product

    Y ∏_{p in S} oddpart(X_p+1)/X_p ≤ Y(2/3)^|S|.                 (5)

Every minimal vertex of the complement (one with no incoming edge
from that complement) gets its full power from this product.
All these powers jointly divide the product. If S is nonempty,
each such power is thus strictly below 2^a for a≥2. For empty S
the endpoint X_q=Y must be allowed, for example n=6 and n=60.

In particular in the acyclic case order all odd bases topologically.
The i-th satisfies

    X_i ≤ (2^a+1)(2/3)^(i−1).

Multiplying the exact products in (5) instead of the bound gives

    log₂ X_i ≤ log₂ Y − Σ_{j<i} ν₂(X_j+1)
                         + Σ_{j<i} log₂(1+1/X_j)
              < a+1 − Σ_{j<i} ν₂(X_j+1).

The strict inequality follows since the prefix including the binary
block has abundance below two. This yields a quadratic height bound
by summation. More generally, an odd block larger than Y must have a
directed cycle among its odd ancestors, possibly including itself.
Apply (5) just to its ancestors if there is no such cycle.

## Limits

The earlier proposed count of fewer than 4^q simple suppliers at a
fixed q is withdrawn. Ordering their cofactors m_i gives m_i≥i,
hence 1/m_i≤1/i. No lower harmonic bound follows. A single basin
must account for at least 1/(r+1) of a repeated target's height by
(1), but its contribution could be spread over many simple rows.
The flow identities alone do not rule out high cyclic returns.

For clarity, (4) follows with strict inequality for r>0 because a
repeated odd block is at least nine and hence its odd output ratio
is strictly smaller than 2/3.
