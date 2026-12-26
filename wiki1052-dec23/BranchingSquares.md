# Combining successive square estimates on branching trees

Use [SquarePaths](SquarePaths.md) and [AdjacentSquares](AdjacentSquares.md),
with their external inputs, and its acyclic graph after ignoring the
marked omissions and cutting B. Work on the repeated vertices only.
Collapse parallel edges for counting paths. Keep the original b
as a bound on incoming multiplicity, at least one.

**Rank bound.** Assign a nonnegative integer K_i from the sinks
upwards. Use zero for any empty maximum. At an unmarked vertex
take the maximum rank of all children. At a marked vertex let M
be the maximum rank among unmarked children and let J₁,J₂ be the
two largest ranks among distinct marked children, padding with
zeros. Set

    K_i = max(1+M, J₁, 1+J₂).

Let K=max K_i, with K=0 for the empty graph. Then with the notation
of SquarePaths and C an absolute constant for fixed η,

    a^(γ/u^K) ≤ C T (C b)^(2d).                                   (1)

Here K is at most the maximum marked count on any path. It can
stay small even if every vertex of a long path is a branching
mark. To achieve rank j+1 within a purely marked forest requires
at least 2^j leaves. A chain of arbitrary length there has rank one.

**With at most m unmarked repeated roots**, put N=2+T+bm.
Then

    K ≤ (m+1)(1+log₂(C N)).                                      (2)

In particular bounded T, b and m force d ≫ log a regardless of
branching. In this case all but o(a) bits of the seed Y come from
a bounded number of primes. The case m=0 is already excluded at
large a by [the reciprocal bound](SparseSquares.md).
The mixed case still allows arbitrarily long paths.

## Why a sibling can be used without creating a cycle

At each marked i with at least one retained marked child choose
one of largest rank, q. Its two copies both came from i by the
even-transfer condition and the fact that its full exponent is
two. Even one retained transfer from i to q suffices to establish
this in the original graph. Thus q has no other predecessor, and
the choices are distinct. These facts hold also when one payment
has been cut or ignored.

Use the linear bound at each chosen q from AdjacentSquares (1).
The cost P_i(q) consists of the unit term, charged costs at i and
payments to **other** children. For y_j=H_j^β we get

    y_q ≪ 1+c_i+c_q+∑_{q→j} y_j + ∑_{i→j, j≠q} y_j.              (3)

Here the sums initially count multiplicity. View the last sum
as extra directed edges from q to its siblings. The other
vertices retain their previous inequalities, with exponent u
only at unchosen marks. A vertex receives at most twice the old
number of edges because each old edge is copied at most once.
The total of the modified charges is O(T), as each c_i is copied
at most once. As in AdjacentSquares, a unit term is absorbed by
a successor or the sink charge.

Every new edge from q to a sibling goes to an unchosen vertex.
In fact no new edge can enter a chosen vertex since its only
original predecessor chose it. Therefore no two new edges can
occur consecutively, and a new edge not at the start of a walk
is immediately preceded by the original i→q. Replace i→q→j
by i→j. For a walk beginning at q with a new edge, prepend i
before making this replacement. A cycle would give a cycle in
the original graph. Every walk visits at most 2d vertices by the
same replacements.

## Counting the remaining losses

Give each unchosen vertex rank R_i=K_i. For the child q chosen
by i put R_q=K_i−1. This is nonnegative, at least K_q−1, and
at most K−1. At every marked i the ranks R of its original
successors are at most K_i−1. Indeed the chosen child satisfies
this by definition, other marked children have rank at most J₂
and unmarked children have rank at most M. At an unmarked vertex
the child ranks are at most K_i since none can be chosen by
another vertex. Finally a new edge q→j to a sibling has
R_j≤K_i−1=R_q. Thus ranks do not increase and decrease by at
least one on leaving an unchosen mark, which itself has positive
rank.

It follows that each walk has at most K unchosen marks.
Apply the last propagation argument of SquarePaths on this new
graph with depth at most 2d and bound 2b on incoming multiplicity.
The seed estimate still uses only the original transfers, which
are among the edges being counted. This proves (1).

## Removing the unmarked vertices

Among marks the retained graph is a forest. Any marked predecessor
supplies both copies, so two distinct predecessors of this kind
are impossible. A leaf of this forest either sends a retained edge
to an unmarked vertex, with at most bm possibilities, or has no
retained edge. In the latter case its V_i is at most 1+c_i.
The positive charges sum to O(T), and zero-charge sinks have
bounded height by SquarePaths. Thus the number of leaves is O(N).

In a marked component, give rank one to a leaf and propagate the
rule with all external child ranks set to zero. A vertex of this
local rank j has at least 2^(j−1) leaves below it. Either a child
has rank at least j, or for j≥2 two children have rank at least
j−1. The local rank is at most 1+log₂(CN). Restoring external
children of maximum rank M adds at most M to every local rank by
induction. A directed path can visit at most m unmarked vertices
and hence at most m+1 marked stretches. Equivalently, repeatedly
take an external successor of largest rank reachable within the
current component, following the original directed edges only,
until none is available. This proves (2).

The marked forest has at most O(N) sources. A repeated seed
or a repeated prime receiving a payment from a simple seed tree
is either unmarked or such a source, since a marked predecessor
would exhaust its demand. A marked root accepts at most two
payments in total. Unmarked roots accept at most bm retained
incoming transfers in aggregate and O(T) cut transfers. Payments
from simple seed trees are never ignored at the omission. Thus
only O(N) simple seed trees send transfers, and only O(T) more
have unomitted large steps. By [FreeTree's zero-charge argument](FreeTree.md#trees-with-zero-charge),
apart from at most four trees the rest contribute o(a) bits
in total. This proves the assertion about the seed.

## Finite checks

[The graph replay](check_square_rank.py) tests all 18,620 admissible
ordered marked acyclic graphs through five vertices, including
5,736 copied edges. It checks indegrees, acyclicity, depth, rank
propagation and the leaf bound. [Transcript](square_rank.log).
