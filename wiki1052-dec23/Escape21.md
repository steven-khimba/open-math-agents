# A vanishing abundance tail on disjoint cycles of arbitrary length

Let n be unitary perfect. Write X_p=p^e_p, H_p=log X_p,
b_p=log(1+1/X_p) for p dividing n and draw p→q when
q divides X_p+1. A simple prime is an odd p with e_p=1.
Use natural logs. All bounds below are unconditional.

**Any union of vertex-disjoint directed cycles** has

    Σ_(p in union, X_p≥T) b_p ≪ log log T / log T.                  (1)

This includes a single arbitrarily long cycle, with any exponents,
and permits the binary vertex. More generally the same bound holds
for a union of cycles with bounded overlap at each vertex, with a
constant depending on the overlap. In fact it suffices to bound the
number of distinct incoming **simple** suppliers used at each vertex.
Edges from repeated primes can overlap without restriction.

## A weighted statement

Take any nonnegative edge weights w_pq on the graph satisfying
Σ_q w_pq≤1 for every simple p. Write

    d_q = Σ_(p simple) w_pq,        D=max(1,max_q d_q).

There is no conservation requirement. For T sufficiently large,

    Σ_(p simple, p≥T) b_p Σ_q w_pq
       ≪ min(1, (log D + log log T)/log T).                       (2)

The weights may be chosen after seeing all prime powers and edges.
For a union of cycles choose one used outgoing edge per simple p
in the union and give it weight one. Now d_q is bounded by the
number of different simple predecessors used at q. Add the binary
term at most 1/T and the repeated-prime tail O(1/√T) to obtain (1)
when D=1. For the latter bound sum the geometric tails over all
bases ≤√T starting at their first power ≥T, and over larger bases
starting at the square.

For any collection of cycles with arbitrary overlap one may take
nonnegative coefficients on the cycles, summing to at most one
through each simple p. Assign each edge the sum of its coefficients.
Then (2) bounds the abundance of simple vertices weighted by the
fraction of each used. Repeated vertices need no such coefficient
bound when only the simple abundance is measured.

## Proof by the size of the complementary factor

The bound by an absolute constant follows from Σ_p b_p=log 2.
It is enough to consider D≤T^(1/8). In X≤p<2X put h=log X
and R=D h³. If the multiplier m=(p+1)/q is above R then
q≤3X/R. Thus these edges contribute at most

    X^(−1) Σ_(q≤3X/R) d_q ≤ 3D/R = 3/h³.

For m≤R we have R≤X^(1/4) for large T, so q is odd and m
is even. The [prime pair upper sieve](WindowLoss.md#large-factors-of-a-shifted-prime)
for q and mq−1 bounds the count for a fixed m by

    O(X/(φ(m)h²) + √X).

Indeed both forms are prime above X^(3/4) up to harmless endpoint
rounding, and the variable ranges over an interval of length
comparable to X/m. Since Σ_(m≤R) 1/φ(m) ≪ 1+log R, these edges
cost O((log D + log h)/h² + X^(−1/4)) after division by X.
Sum over X=T·2^i for i≥0 to get (2).

The proof uses the same sieve as the
[simple-successor exclusion](IndirectOrderCost.md#discarding-very-large-factors-and-simple-successors).
Here the actual exponent of the recipient can be arbitrary. The
restriction concerns only the part used in the chosen graph or flow.

## Ordinary circulations and a growing threshold

Give edges their actual log capacities M_pq=ν_q(X_p+1) log q.
Let 0≤f_pq≤M_pq have equal incoming and outgoing totals F_p at
each vertex, allowing 2. At every odd prime F_p≤H_p by the product
identity. Use w_pq=f_pq/H_p at simple p. Thus the relevant load is

    d_q = Σ_(p simple) f_pq / log p.

In (2) we can restrict the sum to edges with d_q≤D₀ for any
D₀≥1 by setting the other weights to zero. Consequently if
Σ_(p odd, X_p≥T) b_p F_p/H_p ≥δ>0, at least δ/2 of this
weighted abundance must pass **immediately** from simple primes
to recipients with d_q>T^c, for some c=c(δ)>0 and large T.
In particular each such recipient has more than T^c distinct
active simple predecessors. No restriction is needed on activity
at other incoming edges or on the lengths of cycles in a
decomposition. The same conclusion holds using loads calculated
only from simple p≥T, by zeroing the smaller sources first.

There is also a local version independent of the starting cutoff.
For any fixed ε>0 set

    V(x)=exp(log x/(log log x)^(1+ε))

for large x, extended positively and boundedly at small x.
The total weighted simple abundance above T on edges to q
with d_q≤V(q) is O_ε((log log T)^(−ε)). Indeed in each band
use D=V(2X) in the band proof and sum
O(1/(h(log h)^(1+ε))). Since d_q≤e_q for odd q (each active
simple predecessor uses at least one actual copy), this also
bounds every circulation restricted to odd vertices of exponent
≤V(q). In particular all clusters made entirely of simple and
bounded-exponent odd vertices have uniformly vanishing abundance
on their cyclic vertices, even allowing all cycles at once.
For this last assertion take one used outgoing edge per cyclic
simple vertex as above, so that d_q≤e_q directly, and add the
repeated tail. The cluster may have arbitrary extra incident edges
outside the selected cycles.

## The full graph actually admits a saturating circulation

Keep the full capacities except on p→2 for odd p, where we
subtract b_p. This is nonnegative because ν₂(X_p+1)≥1.
At each odd p the resulting outgoing total is H_p, equal to
the incoming total. The binary vertex balances by summation.
This gives a circulation saturating every odd vertex, so every
odd vertex lies on a cycle when 2 is allowed. In particular any
cycle cover of the odd tail with abundance ≥δ must have at least
T^c cycles, even if they can overlap freely. Otherwise the number
of distinct selected predecessors at every vertex is below T^c,
contradicting (2) for sufficiently small c. Here cycles are simple
directed cycles, with no repeated vertex before returning.

Even in this saturating circulation the binary target cannot by
itself explain a positive weighted tail. The contribution from
p→2 is at most

    Σ_(p≥T simple) ν₂(p+1) log 2 / (p log p) = O(1/log T).

Indeed in a dyadic band sum the count of p≡−1 modulo 2^i.
For 2^i≤√X Brun–Titchmarsh bounds it by O(X/(2^i log X)),
and for larger powers the trivial count sums to O(√X+log X).
After division by X log X the band estimates are summable
with the stated tail. Thus the large-load conclusion can
require odd recipients even for the full graph.

These arguments close the disjoint-cycle and low-load cases for
escaping abundance. They leave heavily overlapping cycles through
high-load recipients uncontrolled.
