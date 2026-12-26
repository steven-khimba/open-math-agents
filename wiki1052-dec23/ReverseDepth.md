# Concentrating the returns to 2 forces a long chain of split primes

Let n be unitary perfect, a=ν₂(n), X_v=v^e_v the full powers and
t_v=ν₂(X_v+1) for odd v. Logs are binary. Draw v→r for a positive
payment r^m from X_v+1. A prime is split if it has at least two
suppliers. The elementary part uses no external conjecture.

## An elementary bound along one path

Write m₀ for the number of odd bases, list t₁≥...≥t_{m₀} in
decreasing order with ties fixed and put R_j=a+1−Σ_{i≤j} t_i.
For 1≤k≤m₀ let G be the maximum, over simple odd paths ending
at any of the first k suppliers, of

    ∏_{v→r along the path} e_r/ν_r(X_v+1).

A path of length zero gives 1. Only split arrivals increase this
product. With c=1+log(m₀+1),

    a+1+c ≤ (1+G)^k (R_k+c).                                        (1)

Thus if each odd split exponent is ≤E, E≥2, some single simple
odd path ending at a top k supplier visits at least

    log_E( ((a+1+c)/(R_k+c))^(1/k) − 1 )

split arrivals. One can use c≤1+log(R_k+k+1) since each odd row
pays at least one bit. For fixed k,E and R_k=o(a), the required
depth tends to infinity. In particular with R_k bounded the
lower bound is (log_E a)/k−O(1). The bound concerns a path in
the original graph, even if it has cycles elsewhere.

### Proof

Take the first j≤k terminals and all odd vertices reaching them
by odd paths. Add 2, calling the resulting set U. No exterior
payment enters U except at 2. Let R≤R_j be the exterior input
at 2 and L the integer product of payments leaving U. Cancellation
including the extra copy of 2 gives

    W = ∏_{v∈U}(1+1/X_v) = 2L/2^R > 1.

Integrality gives 1/(2^R+1)≤1−1/W≤Σ_{v∈U}1/(X_v+1).
Some v in U therefore has log(X_v+1)≤R_j+c. If v is odd take
a simple path to one of the first j terminals. Each step to r
pays r^m≤(X_v+1)/2, whence

    log(X_r+1) ≤ (e_r/m) log(X_v+1).

The terminal's binary contribution is at least t_j. If the
minimum is at 2 we have a<R_j+c. For m₀≥2 each t_j≤a since
all m₀ terms are positive and sum to a+1. For m₀=1 the sole
odd power must equal both 2^a+1 and 2^(a+1)−1, giving a=1
and t₁=2=c.

Thus t_j≤G(R_j+c). Iterate R_{j−1}+c≤(1+G)(R_j+c)
to prove (1).

## Large primes along the chain, with no bound on odd exponents

**Conditional result.** Use the written [SaturatedPaths](SaturatedPaths.md)
deduction from OpenAI's truncated Vojta inequality. The external
proof and geometric argument have not been independently verified.
Fix C,k,d. There are positive constants η,δ such that for all
sufficiently large a, if

    log n ≤ C a,      R_k ≤ η a,

there is a simple odd path to a top k supplier with at least d
distinct split arrivals. Every odd vertex of that path has
log prime base ≥δa, the final payment to 2 is ≥δa, and the
vertices lie in the same strongly connected component as 2
using only payments of weight ≥δa. Thus each indicated split
has at least two inputs of weight ≥δa, and its exponent is at
most C/δ. Constants may depend on all three fixed parameters.

This is stronger in this regime than finding just one large split
or allowing a single growing exponent to account for the full
gain in (1). The argument uses the size hypothesis to bound the total limiting height.

### A limiting graph

Otherwise take a sequence with a tending to infinity, R_k=o(a)
and no such path at any fixed positive threshold, by diagonalising
η and δ down to zero. Order the odd vertices by decreasing log
full height, pad missing slots by zero, and retain 2 separately.
Take a diagonal subsequence on which all individual log heights,
log bases and payment weights divided by a converge, as do the
top k binary shares. Fix finite incidences when needed. The
positive limiting heights have sum at most C including 2.
In particular a vertex of height at least εa has rank ≤C/ε.
A positive limiting binary payment comes from a prime of positive
limiting log base, since an even exponent pays one bit and an
odd exponent pays ν₂(v+1). The top suppliers of positive limiting
share therefore stabilise at fixed ranks on a further subsequence.
They are a nonempty finite set T and their limiting payments sum
to one.

Keep positive-height vertices and positive-weight edges. For any
odd vertex of positive limiting log base, its exponent is bounded.
All its suppliers have log height at least that log base minus
one, so they occur in a fixed finite set of ranks. It follows
that all its incoming weight is visible and equals its height.
This also holds for 2 since T supplies one. At any vertex the
sum of visible outgoing weights is at most its height by finite
partial sums and log abundance.

Let A be the odd ancestors of T along visible odd paths, including
T itself. **Every vertex of A has positive limiting log base.**
Otherwise follow a finite simple path from such a vertex to T
and restart at the last vertex of zero limiting log base. Its
full height is comparable with a and its exponent tends to
infinity. Every later exponent is bounded. For successive full
powers X,Y on this suffix, Y divides (X+1)^B with B a fixed
common bound on the later exponents. Apply SaturatedPaths (2)
at the starting odd power with the prime set {2}. It forces the
terminal binary payment to be o(a), impossible.

Consequently A together with 2 receives all its height from
within itself. Summing the nonnegative weights over this possibly
countable set is justified by total height at most C. All outgoing
capacity must be used internally. Moreover every member is
reachable from 2. The set of unreachable vertices has no incoming
weight from its complement and therefore cannot send out any
weight by the same summation. Yet each such vertex has a finite
positive path to 2. This proves strong connectivity.

### Why there must be infinitely many splits

If A were finite, the actual suppliers of all its odd vertices
eventually belong to A or are 2, by the finite-rank observation.
Only o(a) bits enter at 2 from outside. The elementary cut bound
above gives a member of A or 2 of log height o(a), impossible.
Thus A is infinite.

Start from the finite set T and trace odd suppliers backwards.
This is finitely branching since each member of A has positive
limiting log base. There are arbitrarily long simple backwards
paths, since otherwise only finitely many vertices would be
reached. By the infinite path lemma there is an infinite simple
backwards path. It must meet infinitely many splits. Otherwise
eventually each step has a unique supplier paying the whole
power, so the limiting full heights are nondecreasing backwards.
Infinitely many distinct heights bounded below by a positive
constant contradict the finite sum.

Take a finite prefix witnessing d split arrivals, extending one
more step if necessary. Join its vertices to 2 in both directions
by finitely many visible paths. Every edge used, every relevant
odd log base and the terminal payment have strictly positive
limiting weight. A fixed positive threshold below their minimum
transfers the configuration to the actual numbers, a contradiction.

## Scope

The same reachability argument for the odd ancestors of **one**
positive limiting binary payment works without concentration.
At 2 there may then be missing incoming weight, so for this
version apply the balance argument only to the unreachable set,
which excludes 2. Thus under log n≤Ca every positive subsequential
limit of t_v/a is rational by SaturatedPaths (3) on a fixed
visible path from 2 to v. The infinitude argument does use
concentration. If the odd exponents are uniformly bounded, the
entire split-chain proof is elementary because the zero-base
case is absent.

[Lean](ReverseDepth.lean) checks local cut, step and iteration
inequalities ([axioms](ReverseDepth.log)). [Integer tests](check_reverse_depth.py)
check all nonempty terminal subsets of the five known examples
([counts](reverse_depth.log)). These are local checks only.
Neither many deep splits nor diffuse binary returns are excluded.
