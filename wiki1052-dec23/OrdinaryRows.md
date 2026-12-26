# A growing number of supplier rows or large steps after one deletion per tree

Let n be unitary perfect, a=ν₂(n), Y=2^a+1, X_p=p^ν_p(n),
t_p=ν₂(X_p+1), H=max_p log₂ X_p. Write log for log₂.
An odd prime is repeated if its exponent in n is at least two.
A seed divides Y. Call a prime split when two or more rows,
including the binary row if applicable, pay it. Choose **any**
set Q of repeated odd primes containing every split prime.
The two extremes are just the split primes and all repeated
primes. Root a tree at every seed and every member of Q, following
whole payments to odd primes outside Q. Each nonroot receives
its full power from one parent. Whole links strictly decrease
powers, so the trees partition the odd primes. A transfer is
any payment from an odd row to Q. Delete one largest t_p in
**every** tree.

A mark here is a member of Q whose full power is a square p²
and whose tree meets the three explicit tests of
[SquarePaths](SquarePaths.md#local-result). In particular the
tree must be a single path with the omission at the leaf,
even aggregate transfer exponents, an even step sum, a long
unit run and an exact square polynomial identity. Use the same
choices of longest run and omission throughout. Parents and
children on these paths may now be proper powers. We use only
the explicit tests, without the classification of unmarked trees.

Count an odd row p **once** if either

* it makes a transfer to an unmarked member of Q, or
* its t_p is at least nine and was not deleted.

Let s be that count. Both tests concern the actual payments.
A deletion removes only the binary step from the second test.
All transfers to marks are free, even on cycles. The binary
row is never counted.

**Theorem.** Uniformly as a grows,

    s ≥ (κ−o(1)) [log(H/a) + log log a],
    κ = 1/[6 log(1+λ) + 2 log λ] > 0.06801,
    λ = 1+1/0.53949.                                               (1)

In particular bounded s implies finiteness. No bound is placed
on the number of transfers per counted row, their sizes, the
number of simple primes, the deleted steps, the depth or the
cycles. Even arbitrarily large individual payments cannot make
a bounded number of counted rows sufficient.

See also [the average bound](OrdinaryAverage.md), which replaces log log a
by log a for all but a sparse set of exponents.

The proof uses [PairedTransfer](PairedTransfer.md),
[PureRoot](PureRoot.md), [SeedPathMass](SeedPathMass.md)
and [EightSteps](EightSteps.md). It needs the prime distribution
inputs there, including the Dedekind zeta ERH estimate, but
does not require abc. In the case Q equals the split primes,
the count involves only suppliers to unmarked split primes
and the undeleted large steps, even when there are many repeated
primes with just one supplier.

## Counting the marked trees

Write s=s₀+s₁ according as the counted row lies in an unmarked
or marked tree. In the graph on marks alone keep an edge when
a row in one tree pays the other root, **including** the omitted
row. Collapse parallel edges. A payment must then supply both
copies in aggregate by parity, so indegree is at most one.
The full powers strictly decrease on these edges. In fact for
each tree at p, with transfer product D, we have

    2^(∑ t_v) D = X_p ∏_{v in tree}(1+1/X_v) < 2 X_p,

and ∑ t_v≥1. Thus D<X_p and the graph is a forest.

Let m,f,l count its vertices, sources and leaves. A leaf
containing no counted row ends at a Mersenne prime and has
bounded height by PureRoot. At a vertex with exactly one child and no
counted row there is only one transfer recipient q. The two
copies cost nothing, but [PairedTransfer (1)](PairedTransfer.md)
with S=1 bounds its root height as well. There are only O(1)
such trees of either kind by distinctness of the roots.
The number of branching vertices is at most l−f. Consequently

    f≤l≤s₁+O(1),           m≤s₁+l−f+O(1)≤2s₁−f+O(1).             (2)

This is the step that rules out long strings of uncounted
squares, including strings with extremely large transfers.

## Which trees can be set aside

An unmarked tree containing a counted row or making a transfer
to a mark is kept. There are at most s₀+2f such trees because
a transfer from an unmarked tree to a mark can only go to a
source of the marked forest, and each source has two copies.
Among the other unmarked trees, any with a leaf of step at most
eight has a leaf among 3,7,31 or 127. Indeed an odd proper
power plus one cannot be a power of two, by reduction modulo
eight for an even exponent or factorisation for an odd exponent.
Keep those at most four trees. All others with no counted row
and no transfer are paths, since every leaf needs the omission.
If their root is repeated, PureRoot bounds its height. Keep these
O(1) trees as well.

Every remaining tree has a simple seed root and no transfers,
and has no undeleted large step. It is a single path to a Mersenne
prime with all earlier steps at most eight. Set these **entire** trees aside.

Let P be the product of their simple seed roots. Each is the
full payment from 2. Thus [SeedPathMass (2)](SeedPathMass.md)
with terminal odd part one gives, for fixed 0<ε<1/2,

    log P ≪_ε a/(log a)^(1−ε).                                    (3)

Each set-aside tree has abundance 2^(∑ t_v)/X_root by the tree
identity. Consequently the denominator of half their combined
abundance in lowest terms is at most 2P. Keep all marked trees
and the binary singleton. No discarded tree sends any odd
payment outside itself.

In particular, the number of members of Q is at most
s₀+2f+m+O(1) ≤ s₀+3s₁+O(1). There is no restriction on
transfers into any individual repeated prime.

## Counting paths that are left

Among the kept odd rows call a row special when it makes any
transfer or has t_p≥9, even if deleted. Let r₀,r₁ count these
rows in unmarked and marked trees, and τ₀ the number of kept
unmarked trees. We have

    τ₀ ≤ s₀+2f+O(1),
    r₀ ≤ s₀+2f+τ₀,           r₁ ≤ s₁+2(m−f)+m.

Indeed every mark with a marked predecessor takes at most two
rows from it, while each tree adds at most one deleted step.
It follows from (2) that

    r=r₀+r₁ ≤ 2s₀+7s₁−f+O(1).                                    (4)

Keep a link only when a nonspecial row has just one child.
This partitions the kept trees into paths with links
X↦2^g X−1 read upwards, 1≤g≤8. Every special row is a path
bottom. Other bottoms are leaves among 3,7,31,127 or branching
rows. All branching is inside unmarked trees. Their number of
leaves is at most r₀+4, and the number of branching vertices
is at most that leaf count minus τ₀. Hence the number b of
nonspecial bottoms satisfies

    b ≤ r₀+8−τ₀ ≤ s₀+2f+8.                                       (5)

## The denominator calculation

Start with half the abundance of the set-aside trees. Process
the remaining k=r+b+1 paths, including the binary singleton,
in increasing order of bottom X. Before each path the reduced
product U/V is strictly below one and the remaining abundance
is V/U. As in [PathPrices](PathPrices.md#exact-cancellation),
the sum of 1/(Y'+1) for the powers Y' on a remaining path is
at most 6/(X+1). For odd paths this follows by doubling Y'−1
at every step upwards. Thus

    1/V ≤ 1−U/V ≤ 6k/(X+1),       w=log(X+1)≤F=log V+log(6k).

For an odd path let Z be its top and g its total link cost.
Its abundance is 2^g(X+1)/Z. By [EightSteps (6)](EightSteps.md#a-uniform-height-estimate-on-each-path),
log Z≤λ w+O(1), hence g≤(λ−1)w+O(1).
Processing a special bottom increases F to at most
(1+λ)F+O(1). At a nonspecial bottom the entire odd part of X+1
is paid to smaller full powers, which have already been processed.
This odd part divides V by the exact valuation budget, so
the new denominator divides VZ/odd(X+1). Since t_X≤8 the new
F is at most λ F+O(1). The binary singleton at most doubles F.

After increasing F by a fixed constant the additive terms are
absorbed. The same path bound controls all intermediate heights.
Consequently

    H ≪ [1+log P+log(6k)] (1+λ)^r λ^b.                           (6)

Put L=log(1+λ), M=log λ. By (4),(5) and 2M>L,

    rL+bM ≤ (2L+M)s₀ + 7L s₁ + (2M−L) f + O(1)
           ≤ (6L+2M)s+O(1).

The valuation budget gives k≤a+2. Thus (3) and (6) imply

    log(H/a)+(1−ε)log log a ≤ (6L+2M)s+O_ε(1).

Let ε decrease to zero, using H≥a. This proves (1). Bounded a
gives finiteness by the [integer prefix bound](TwoSteps.md#counting-rows-even-with-arbitrarily-large-payments).

## A version without the square analysis

Count instead every row making a transfer to **any** member
of Q or having an undeleted t_p≥9. Call this count s*. Then

    s* ≥ (1/(2L+M)−o(1)) [log(H/a)+log log a].                    (7)

Use no marks. The tree selection and PureRoot argument give
r≤2s*+O(1) and b≤s*+O(1), proving (7). Nothing about
paired transfers or the structure of square roots is needed.
In particular Q can consist of exactly the split primes.

## Checks

The [Lean file](OrdinaryRows.lean) checks the linear count and
cost inequalities. [Axioms](OrdinaryRows.log). The
[finite replay](check_ordinary_rows.py) checks exact rational
certificates for κ>0.06801 and 1/(2L+M)>0.1849, the five
known examples with alternative starting denominators, 5,000
synthetic forest counts and 36 local partitions with unsplit
proper powers. [Transcript](ordinary_rows.log). The examples
do not establish the asymptotic threshold. The analytic
assembly has not been formalised.
