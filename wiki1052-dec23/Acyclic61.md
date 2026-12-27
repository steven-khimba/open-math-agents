# An exact inventory classification of the acyclic odd graph

Let `n` be unitary perfect, let `a=nu_2(n)`, and write

    Y=2^a+1,       X_q=q^nu_q(n),       h(X)=oddpart(X+1).

Draw the odd payment graph on the odd prime bases of `n`, with an edge
`p -> q` whenever `q | X_p+1`.  Assume this graph is acyclic.

The topological inventory argument in [Bases60](Bases60.md) gives more
than a height bound.  It gives an exact finite classification procedure
for every fixed `a`.  At each step the exponent of the next prime is
forced by the current inventory.  There is no separate choice of payment
multiplicity.

## The inventory theorem

Start with the odd integer

    I_0=Y.

At a state `I`, choose a prime `q | I` which has not been used before.
Let

    X=q^nu_q(I),

so `X` is the complete `q`-part of the current inventory, and replace

    I  by  I'=(I/X) h(X).                                      (1)

Record also `t(X)=nu_2(X+1)`.  Reject a branch if a later output contains
a previously used prime.  Accept precisely when

    I=1,       sum t(X)=a+1.                                   (2)

**Classification theorem.**  The accepted multisets of full powers in
this procedure are in bijection with the unitary perfect numbers having
binary exponent `a` and acyclic odd payment graph.

### From a number to an inventory path

Choose any topological ordering `q_1,...,q_m` of the odd graph.  After
the first `i-1` vertices have been processed, define

    I_i = Y product_(j<i) h(X_(q_j)) / product_(j<i) X_(q_j).   (3)

Every incoming copy at `q_i` comes from the binary block or an earlier
vertex.  All of those copies occur in `I_i`, and no later vertex can add
another copy.  Hence

    nu_(q_i)(I_i)=nu_(q_i)(n),

which proves that the next full power is uniquely the complete
`q_i`-part of `I_i`.  Cancellation of its incoming copies gives exactly
the update (1).  The odd part of the unitary perfect identity is

    Y product_q h(X_q)=product_q X_q,                           (4)

so the final inventory is one.  The valuation at two gives the second
condition in (2).

### From an inventory path to a number

Conversely, let a path satisfy (1)--(2), and put

    n=2^a product X.

Telescoping (1) gives (4).  Since

    X+1=2^t h(X),

condition (2) now gives `sigma*(n)=2n`.  A factor produced by a row can
only be removed at a later step.  Thus every odd edge points forward in
the processing order.  The odd graph is acyclic.

This also shows that the explicit rejection of a payment to a used prime
is only an early pruning rule.  Such a factor could never be removed
again, so a branch containing it cannot finish at inventory one.

## Uniqueness and commuting sources

For a fixed topological order, every exponent is forced.  Suppose two
currently available source vertices `q` and `r` are incomparable.  Then
`r` does not divide `h(X_q)` and `q` does not divide `h(X_r)`.  Their two
updates commute and give

    I'' = I h(X_q) h(X_r)/(X_q X_r).

Consequently different topological orderings of the same graph produce
the same multiset of full powers.  Search duplicates arise only from
permuting incomparable sources.  They can be removed by processing a
whole source layer at once or by retaining the resulting multiset in a
memo table.

The inventory does not always identify the next source without branching.
A prime may already occur in `I` and still be waiting for another incoming
copy from an unprocessed row.  This is the precise remaining ambiguity.
The multiplicity is unique once the source choice is made.

## Finiteness and terminal structure

Every chosen `X` is odd and at least three.  Therefore

    h(X)/X <= (X+1)/(2X) <= 2/3.

The inventories strictly decrease and satisfy

    I_i <= Y (2/3)^i,       X_(q_i) <= I_i.                     (5)

Thus the classification tree is finite for every fixed `a`, without an
external bound on the number or size of the odd prime powers.  A successful
path has at most `a+1` rows because every `t(X)` is positive.

At the last step one has `X=I` and `h(X)=1`.  Hence `X+1` is a power of
two.  An even exponent at an odd base gives a successor congruent to two
modulo eight, and a proper odd exponent leaves a nontrivial odd quotient
after division by the base plus one.  The final block is therefore a
simple Mersenne prime.  More generally every sink of the acyclic odd graph
is a simple Mersenne prime.

Equation (5) recovers the topological height estimate in Bases60 and
strengthens its interpretation.  The whole acyclic solution is generated
from `Y` by a decreasing sequence of exact prime-power removals.

## Exploratory finite classification

A memoised direct implementation of (1)--(2) was run for
`1<=a<=80`.  It found exactly

| `a` | odd full powers | `n` |
|---:|---|---:|
| 1 | 3 | 6 |
| 2 | 3, 5 | 60 |
| 6 | 3, 5, 7, 13 | 87,360 |

No other acyclic solution appeared in that range.  At `a=80` the search
visited 159,548 memo states.  This was an exploratory calculation rather
than a permanent replay certificate.  The theorem above supplies the
exhaustive algorithm, while the stated range should be reproduced by a
checked script before it is used as a formal finite result.

The other two known unitary perfect numbers illustrate the boundary.
The odd graph of `90` contains the cycle `3 -> 5 -> 3`.  The largest known
example contains the cycle

    5 -> 313 -> 157 -> 79 -> 5.

## Remaining obstruction

The inventory theorem completely classifies the acyclic branch at each
fixed binary exponent.  It does not give a uniform bound on `a`.  The
branching source choice can persist as `Y` changes, and the decreasing
inventory may contain long chains of new prime factors.  A full proof that
only the three displayed acyclic examples occur would need a uniform
obstruction to those inventory paths.  Congruence restrictions from
[OddChains59](OddChains59.md) and the deficit restrictions from
[Deficit60](Deficit60.md) are natural inputs for such an obstruction.
