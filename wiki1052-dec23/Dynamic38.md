# A bounded number of moving paid targets implies finiteness

**Conditional claim.** Fix M. There are only finitely many unitary
perfect numbers for which at most M distinct odd primes divide
successors x+1 of paid heads. The primes themselves may vary.

This uses the [chain decomposition of lania980 with OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
The geometric inputs are the rational-point truncated Vojta inequality
and the finite-cover input in [PrefixTorus](PrefixTorus.md), including
the written applications in [Odd37](Odd37.md) and
[Spine33](Spine33.md). For the local Mersenne case we use the
[unconditional bound](Unconditional36.md#the-power-of-two-exception). The last step
uses the elementary order bound of [ClosedChains](ClosedChains.md).
No Artin density input, tightness, or bound on the overall number of
paid heads is needed. This is a written proof conditional on the
indicated inputs and deductions. It does not bound M in general.

The key change from [Support37](Support37.md) is to normalise by the
largest end power reachable **from a chosen row**. At this scale
positive-rate vertices have finite sets of positive-rate descendants.
Their equations give an invertible linear system on differentials.
This prevents a long free path from entering the largest scale from
below. Controlling those paths is necessary even after bounding all
end exponents, since a seed can meet a split on a free path.

## Graph and two elementary bounds

Use binary logs and write a=ν₂(n) and Y=2^a+1. For a maximal odd
chain under X ↦ 2X−1 write

    x_p = head,       y_p = p^{e_p} = 1+2^{h_p}(x_p−1) = end,
    H_p = log y_p,    s_p = x_p+1,    t_p = ν₂(s_p).

All blocks are full prime powers on distinct prime bases. The odd
graph has one vertex per chain, labelled by its end prime. Draw
p→q if q divides s_p and count ν_q(s_p) copies there. This is the
payment orientation, the reverse of the companion arrows in Spine33.
The telescoped identities are

    Y ∏_p (s_p)_odd = ∏_p y_p,        a+1=Σ_p (h_p+t_p),
    A_p = 2^{h_p} s_p/y_p,            (1+2^{−a}) ∏_p A_p=2.          (1)

Here A_p is the abundance of the chain. Call the head paid if
s_p/2 is composite. Its odd recipients all belong to a set T with
|T|≤M by hypothesis. A free head is 3 with no odd recipient or
2q−1 with a single odd recipient q. The target q has exponent at
least two, since otherwise the block q would precede 2q−1. Each
vertex receives at most one free edge.

We use two elementary facts.

* A bounded head gives a bounded end. Indeed h_p<x_p since
  the term at the order of two modulo x_p would repeat a base.
* On a free run, three consecutive bases q,p,r each receiving a
  free edge and above 100 satisfy

      log r ≥ (3/2) log q − O(1).                                   (2)

  This is [Spine33 (3)](Spine33.md#paths-and-their-total-size)
  with the direction reversed. Its proof uses the elementary
  [companion ordering](Gaps32.md#ordering-the-companions). Free
  cycles have bounded size in total by the same argument. Indeed
  in the reversed orientation the bases decrease above 100 when
  the next base exceeds 100. From any small base the next head
  and hence end are bounded, so every cycle has bounded bases
  and must contain one of the boundedly many small bases.

For nonempty F of odd vertices define I and O to be the products
of odd prime copies entering and leaving F, including Y among the
external sources. Put d=Σ_{p∈F}(h_p+t_p). The exact cut from
[Support37](Support37.md#exact-cuts) gives

    1 < ∏_{p∈F} A_p = 2^d O/I < 2,
    min_{p∈F}(H_p−h_p)−log(4|F|) ≤ log I < d+log O.               (3)

In particular no nonempty set has all its incoming copies internal.

## The scale of a set closed under outgoing payments

For each solution take any nonempty set V of odd vertices closed
under outgoing edges. The intended example is the full set of
descendants of one vertex, including itself and allowing all
finite distances in that particular graph. Put

    A = max_{p∈V} H_p.

Consider any sequence with A tending to infinity. Work along one
nonprincipal ultrafilter. Label vertices by sequences in V, identified
up to agreement along the ultrafilter, and write λ_p=lim H_p/A
and β_p=lim (log p)/A. Call a vertex large if λ_p>0. All the chains
in V have log end powers at most A. We impose no such bound on Y,
on anything outside V or on the number of vertices of V.

**First, every large vertex has β_p>0.** Suppose instead that r
is large and β_r=0. Apply the odd support construction of
[Odd37](Odd37.md#an-odd-support-construction) at scale A. The
initial odd integer y_r has log radical o(A), height O(A) and
two-order zero. Thus every odd vertex p at fixed finite distance
from r satisfies

    h_p+t_p=o(A).                                                    (4)

For clarity, on this scale the construction gives two-order o(A)
for each fixed nonzero field expression at the current stage.
Apply it to y_p−1, then adjoin 2^{h_p} of height o(A) to express
s_p=2+(y_p−1)/2^{h_p}. This also gives t_p=o(A). Any next prime
dividing s_p is an allowed adjunction. If β_q>0 then e_q is fixed
along the ultrafilter since H_q≤A, so y_q is available. If β_q=0
then y_q itself is among the initial odd entries. This uses only
the local model proof of Odd37, whose O(height scale) hypotheses
hold within V. No assertion about a or R on this scale is required.

Starting from r, keep edges whose total log payment to that one
recipient, divided by A, has positive limit. At every reached
vertex the odd output has rate λ_p by (4) and (1), and every
retained recipient is large. There are at most max(M,1) recipients
per row. A free step p→q here has β_q=λ_p and hence λ_q≥2λ_p.
Therefore every run of free steps from a given reached vertex is
finite. Such a run starts at r or at one of at most M paid targets,
and the free step is deterministic. The set F thus reached is finite.
This argument includes repeated visits to its members.

Realise F simultaneously in the actual graphs. The odd output
leaving F has log o(A). Indeed a contrary payment can be selected
among finitely many recipient slots and would be a retained edge.
Also d=o(A) by (4). This contradicts (3), since the minimum of
the finitely many λ_p on F is positive. This proves the assertion.
In particular every large vertex now has a fixed exponent on
the ultrafilter.

## Algebraicity at the chosen scale

Let L be the field of rational sequences of height O(A), k those
of height o(A), U the group of nonzero entries of L of log radical
o(A) including denominators, and K=k(U).

**Every large end base belongs to the relative algebraic closure
of K in L.** Fix a large vertex and again follow the edges of
positive payment rate. Each recipient is large and has fixed
exponent by the first assertion. This time (4) is not assumed.
Nevertheless each run of retained free edges has finitely many
distinct vertices. Otherwise, after the first vertex, every one
receives a free edge and has positive base rate. Applying (2) to
each fixed triple gives growth by a factor at least 3/2 every two
steps, impossible since the rates are at most one. As before all
runs start at the initial vertex or one of at most M paid targets.
Hence the reached set F is finite.

For p,q in F let m_{pq}=ν_q(s_p), fixed since it lies between zero
and e_q. All omitted odd payments from F together have log o(A)
by the bounded recipient counts. Thus

    y_p+C_p=D_p ∏_{q∈F} q^{m_{pq}},      C_p=2^{h_p+1}−1∈K,
    D_p=2^{h_p+t_p} times the omitted odd part of s_p,     D_p∈U.    (5)

The matrix B with entries m_{pq}/e_q has column sums at most
one. It cannot have eigenvalue one. Otherwise take a nonzero
left eigenvector and the nonempty set of indices of maximum
absolute coordinate. Equality in the triangle inequality and
the column bounds forces each column of that set to sum to one
with all its positive entries in that set. Thus all copies entering
those vertices are internal, impossible by (3). In particular
diag(e_p)−(m_{pq})=(I−B)diag(e_p) is invertible.

Apply any derivation over K of the field generated by the bases
in F. Logarithmic differentiation of (5) gives a homogeneous
linear system on the logarithmic derivatives of the bases, with
matrix

    diag(e_p y_p/(y_p+C_p)) − (m_{pq}).

Its determinant is nonzero. Indeed each C_p/y_p≤2/(x_p−1)
tends to zero since H_p tends to infinity and bounded heads
have bounded ends. Thus the real determinants tend along the
ultrafilter to the nonzero determinant just found. All logarithmic
derivatives vanish. In characteristic zero any transcendental
generator could be extended to a transcendence basis and given
derivative one, extending through the finite algebraic extension.
This proves the assertion.

## No unbounded distance to a largest descendant

For any chosen starting vertex r, now take V to be precisely its
descendants including r. Choose a simple directed path from r to
a vertex attaining A. Along any sequence with A tending to infinity
the lengths of such paths are bounded. Suppose otherwise and pass
to lengths tending to infinity.

Read the paths backwards from their endpoints. Every vertex at
fixed backward distance is large. This follows by induction from
λ=1 at the endpoint, since a predecessor must pay at least one
copy of a base of positive rate, and log s_p≤H_p+1. Each paid
edge in the forward direction enters T and the path is simple.
Thus at most M edges on each path are paid. Among the fixed
backward positions, the ultrafilter therefore selects at most M
paid positions in total. Beyond them we obtain an infinite sequence
of distinct large bases p₀,p₁,… with free payments p_i→p_{i−1}
for every i≥1. Here only fixed finite portions need to occur
simultaneously. Each base receives a free payment and has fixed
exponent e_i≥2. The relations are

    p_i^{e_i}=1+2^{k_i}(p_{i−1}−1),       k_i=h_{p_i}+1≥1.            (6)

The positive base rates β_{p_i} tend to zero by (2), and
k_i=O(A). The algebraic path test of
[Spine33](Spine33.md#the-top-of-each-infinite-path-is-transcendental-over-k)
now says p₀ is transcendental over K, contradicting (5) and
its consequence for every large vertex.

To specify the scope of that test, it uses just (6), the fixed
exponents, positive rates tending to zero, distinctness, and
the Laurent representation for integral algebraic elements
over K. It does not need a global bound on a, on heights outside
the path or on the number of paths. In brief, scaling the
collected Laurent terms by their rates gives finite sums with
nonnegative exponents. A tail has nonzero constants. A binomial
on that tail would give two identical successive bases by the
trinomial calculation in Spine33. Otherwise the gap between the
two highest positive exponents is preserved under (6), impossible
as the degrees tend to zero. This argument uses the geometric
inputs of PrefixTorus at scale A.

## Two uniform consequences

For any such r along a sequence with A tending to infinity,
a simple path to the maximum has bounded length. Passing to
a fixed length and reading it backwards as above gives

    lim (log r)/A > 0                                               (7)

along the ultrafilter. First, **all end exponents are bounded
in terms of M**. Otherwise choose r with e_r tending to infinity.
Then A tends to infinity and log r≤A/e_r=o(A), contrary to (7).

Second, **simple runs of free edges have bounded length in terms
of M**. Suppose there are such runs with lengths tending to
infinity. In the payment orientation discard the first vertex,
so every remaining vertex receives a free edge. Choose the first
remaining vertex as r, equivalently the last nonterminal vertex
in the reversed orientation of Spine33. Its descendant scale A
tends to infinity since the run contains unboundedly many distinct
bases. For any fixed j, the first 2j+1 vertices from r eventually
exist. If β_r were positive, every one of them would have positive
base rate. Indeed a vertex above 100 receiving a free edge has
head greater than twice its base minus one by companion ordering,
so the next base along the run is larger. Now (2) gives base
rate at least (3/2)^j β_r at distance 2j, impossible for large j.
Thus log r=o(A), again contradicting (7). This controls long
free runs even when their seeds have no paid suppliers.

## Counting the exceptional chains and taking the limit

There are now only boundedly many paid heads with odd output
greater than one, since each uses at least one of the bounded
number of copies of primes in T. There are also only boundedly
many repeated ends of heads x=2^t−1 by the power-of-two case
of [Unconditional36](Unconditional36.md#the-power-of-two-exception).
This avoids needing a separate abc hypothesis in this step.
The earlier use of Odd37 is restricted to its field construction,
with heights bounded by the definition of A.

Reverse just the free edges as in Spine33, discarding paid edges.
Every component is a path starting at a paid head or 3, or is a
cycle. Nontrivial paths start at repeated ends since the initial
vertex has a companion. There are boundedly many such starts by
the preceding counts. Their lengths are bounded by the free-run
result. Cycles have bounded total size. Thus there are only
boundedly many free edges and repeated ends, including any
isolated repeated vertices.

Set aside the chains with free edges, those ending at repeated
powers, those with odd payments, the head 3 and those whose end
base belongs to T. This sets aside only boundedly many chains.
Every other chain has a Mersenne head, ends at a simple prime
dividing Y and is closed under odd payments. Indeed its end gets
no paid copy, and a free copy is impossible at a simple end.
Inside the chain every step pays twice the full preceding block,
so there is no split or further supply there. Its head pays only
a power of two. Consequently boundedly many distinct seed primes
touch a split, since every seed is an end base by (1). By the
elementary first bound of [ClosedChains](ClosedChains.md),
Ω(oddpart(a)) is bounded.

Finally use the compactness argument of
[FixedSupport36](FixedSupport36.md#compactness-and-the-orders-of-the-surviving-ends).
If n tends to infinity then a does too, since bounded a bounds
the number of odd blocks by the binary valuation identity and
successive abundance gaps bound all blocks at bounded count.
Pass diagonally to stabilise each fixed chain's presence and
whether it is set aside. The log abundance of chains with heads
above X is uniformly O_M(1/X), since A_p<(x_p+1)/(x_p−1),
there are boundedly many exceptions and the remaining heads
are distinct numbers 2^t−1. Thus the stabilised present chains
have product of abundances exactly two. Infinitely many must
be present, since a finite product already equal to two leaves
no room for the even block. Only boundedly many are set aside,
so infinitely many fixed primes divide Y eventually, each with
its own threshold.

For each such prime z, the order d_z of two divides 2a but not
a. One fixed z fixes ν₂(a) eventually. Hence Ω(2a) is bounded.
The least common multiple of every finite subset of these orders
divides 2a eventually, so successive least common multiples must
stabilise since each strict enlargement raises Ω. Infinitely many
primes would then divide the same fixed number 2^D−1 for the
stabilised order D. This contradiction proves the claim.

## Finite checks

[Replay](cuts38.py) and [output](cuts38.log) check (3) and positive
determinants of diag(e)−m on all 69 nonempty subsets of odd
chains in the five known examples. They do not check the limiting
or geometric arguments.
