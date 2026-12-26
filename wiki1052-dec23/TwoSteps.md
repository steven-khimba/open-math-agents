# Allowing every step of size one through four at no cost

Let n be unitary perfect, a=v₂(n), X_p=p^v_p(n), and t_p=v₂(X_p+1)
for odd primes in n. All logs are binary. For every odd q, select a
nontrivial q-part M_q of a single incoming X_p+1, allowing p=2.
Put G=∏_{odd q} X_q/M_q. A largest payment at each q minimises G.
Call q split if at least two rows supply it.

**Result.** For all sufficiently large a,

    log G + ∑_{odd p, t_p≥5} t_p ≥ a^0.15242.                     (1)

In the whole-power forest, start at 2 and follow all odd payments
up to the first split prime on each branch, excluding that prime.
Let D be the product paid to those stops, including direct payments
from 2. Then for all sufficiently large a,

    log D + ∑_{p reached, t_p≥5} t_p ≥ a^0.21244.                 (2)

These retain the limiting exponents in [ArtinForest](ArtinForest.md)
while removing arbitrarily many contributions of size 2, 3 and 4.
In particular, if every odd row has t_p≤4, every polynomial bound
on G in terms of a gives finiteness. The same holds for polynomial
D if just the reached rows have t_p≤4. A bound on a bounds the
number of prime factors by the valuation identity. Finiteness then
follows by the integer-gap argument in the last section.

A term contributes to either sum precisely when p≡31 modulo 32
and v_p(n) is odd, with the additional reachability requirement
in (2). Indeed an even power is 1 modulo 8, and for odd powers
t_p=v₂(p+1). Such p cannot divide 2^a+1. By the supplement to
quadratic reciprocity 2 is a square modulo p, and (p−1)/2 is odd.
In (2) the sum therefore uses only primes with an odd sole supplier
whose entire path from 2 avoids split primes.

**An unrestricted count.** Put H=max log X_p including 2. Let S
count odd rows that supply at least one split odd prime, counting
each row once. Let N count odd rows with t_p≥5. As H grows,

    S+N ≥ (1/(2 log(2+1/θ)) − o(1)) log H,    θ=𝔄/ln 2,          (3)

where 𝔄 is Artin's constant. The coefficient is about 0.25691.
This counts rows even when their payment sizes are unrestricted.
All three results allow arbitrarily large S or N.

## A finite bound along each path

A step upwards from y to x has x+1=2^t y, where x and y are
entire odd powers in n. Consider steps with 1≤t≤4. At a row with
base 3, 5 or 7 cut both incident links, if present. This costs
at most six links across all paths. On a remaining path read
upwards, after one step all values are 1 modulo 3 and subsequent
steps are odd. Indeed the product 2^t y must be 2 modulo 3.
Modulo 5 the two odd steps then act as follows.

| Input | t=1 | t=3 |
|---|---:|---:|
| 1 | 1 | 2 |
| 2 | 3 | forbidden |
| 3 | forbidden | 3 |
| 4 | 2 | 1 |

This is the [earlier one-terminal calculation](../erdos1052-research/research/erdos1052/erdos1052-one-terminal-chain.md#infinite-unary-prime-chains-have-irrational-abundance).
The point for finite paths is that state 4 cannot occur after the
initial step, since it would require an input divisible by 5.
State 2 lasts one step, and state 3 is absorbing. There can be
at most one step of size 3 before entering state 3. In state 3
all subsequent steps use x=8y−1, which subtracts one modulo 7.
Hence at most six such steps are possible in a path avoiding 7.

It follows that the sum of t−1 along these links is at most
3+2(1+6)=17 per path. All but a bounded number of steps belong
to a single consecutive run of t=1. The table allows a stray
t=1 after leaving state 1, but only one such step.

## Two elementary accounting inequalities

Take either all odd vertices or the reached ones in (2). Write
m for their number, B for their sum of t_p over t_p≥5, and use
S,N restricted to this set. A row outside the S rows has every
odd output paid as an entire power in this set. For all odd rows
this follows by definition of splitting. In the reached case it
follows also from closure under nonsplit children.

Keep edges from x to y exactly when x+1=2^t y and 1≤t≤4.
Every y has at most one incoming such edge since its entire power
is paid. Sizes strictly decrease, so we obtain disjoint paths.
Let b count them, including singletons. Equivalently b counts
vertices with no outgoing retained edge. Then

    b ≤ 2(S+N+2),      ∑(t_p−1) ≤ B+20b+120.                    (4)

For the first bound, a bottom vertex outside S and N is either a
leaf with x+1=2^t (only 3 and 7 qualify, as 15 is not a prime power)
or pays at least two whole children. If there are f vertices of
the latter kind, m−b+2f≤m by uniqueness at the children. Hence
b≤S+N+2+f≤S+N+2+b/2. For the second bound, bottom vertices cost
at most B+3b. The six cut links cost at most 18. The remaining
links cost at most 17(b+6) by the finite path bound.

## Consequences for two forests

For all odd rows, S≤2 log G. Indeed if q has k≥2 suppliers, at
least k−1 copies of q occur in G and k≤2(k−1). Thus (4) gives

    ∑(t_p−1)+2 log G ≤ 41B+82 log G+200.

Apply [ArtinForest (2)](ArtinForest.md) with its limiting exponent
θ/(3+θ)>0.15242. This proves (1), absorbing fixed constants by
first taking a strictly intermediate exponent.

For the reached rows S≤log D, since each such supplier contributes
at least one odd prime factor of D. If T is the sum of t_p over
the reached vertices, cancellation gives

    2^T D = (2^a+1) ∏_{p reached}(1+1/X_p),    a−T ≤ log D.

Consequently Δ=a+1−m≤41B+41 log D+201. Now use
[ArtinForest (1)](ArtinForest.md) and θ/(2+θ)>0.21244 to obtain (2).
The latter deduction needs only the base-2 Artin density input.
The former uses rational abc as well. See the [external sources and
verification limits](ArtinForest.md#inputs-and-provenance). The
finite path bounds (4) use neither input.

## A local alternative with larger allowed steps

One can allow t=5 and t=6 too, at the price of counting a particular
adjacent pair. Write B₇ for the sum over t≥7 and let C count pairs
of consecutive whole unary edges of steps 1 and 5, in either order,
within the chosen vertices. Then for sufficiently large a,

    log G + B₇ + C ≥ a^0.15242       on all odd rows,
    log D + B₇ + C ≥ a^0.21244       on the reached rows.           (5)

Indeed retain edges with 1≤t≤6. The argument for b still gives
b≤2(S+B₇+6) by allowing six possible leaf values. Cut out bases
3,5,7,31. This creates at most eight more paths. Beyond one initial
step, only 1,3,5 occur. In the table, steps 1 and 5 have identical
action. Thus at most seven 3-steps occur on this suffix. Between
them there are at most eight stretches on the alphabet {1,5}.
Each maximal block of 5-steps has length at most 30, since
32y−1 subtracts one modulo 31. Each such block except possibly
the first in a stretch is preceded by a 1-step. Therefore the
number of 5-steps on the suffixes is at most 30(C+8(b+8)).
The total excess is O(1+S+B₇+C), proving (5) as above.

In particular, under t≤6 and polynomial G, there must be a power
of a worth of distinct adjacent pairs. By taking every other edge
in each connected string of pairs one can keep at least half the
pairs with no shared step. This is stronger than just requiring
many rows with t=5. The same argument applies with 5 replaced by
any fixed u≡1 modulo 4 above one, using a prime divisor of 2^u−1.

## Counting rows even with arbitrarily large payments

Use the paths of (4) on all odd vertices and cut around bases
3,5,7 as before. Include 2^a as a singleton. There are k≤b+7
paths. On each, with bottom log size z, the top has log size

    ≤ (1+1/c) z + O_c(1)                                          (6)

for any fixed 0<c<θ. Indeed outside one run of steps of size one
all steps have bounded total cost by the table. On that run the
values above input y are 1+2^j(y−1) for 1≤j≤h. We claim log y≥ch
for all sufficiently large h, uniformly in y.

It suffices to consider log y≤h. In that case all exponents of the
prime powers on the run are at most 2h+1. As in the
[run modulus argument](ArtinForest.md#a-modulus-forced-by-a-long-run),
every odd prime p≤h−⌈5 log(4h)⌉ with 2 primitive must divide y−1.
Otherwise a position j>⌈5 log(4h)⌉ would be a power p^e, whereas
2^j≤(p+1)(p−1)(2e) by lifting the exponent after squaring.
The product of these primes has log (θ+o(1))h, proving the claim
and hence (6). The cutoff here depends on h alone. This is
important when a payment outside the path has unbounded size.

Order the paths by bottom log sizes z_i. After taking the first
i−1 paths, their abundance is strictly below 2 and has denominator
dividing the product of their tops. This follows by telescoping
each path. Thus one minus half the prefix abundance is at least
half the inverse of that product. It is also the loss in the
reciprocal abundance of the remaining paths. That loss is at most
3k·2^(−z_i), by summing reciprocals since x_parent−1≥2(x_child−1).
The singleton 2^a satisfies this bound too. Consequently

    z_i ≤ log(6k) + ∑_{j<i} ((1+1/c)z_j + O_c(1)).

Iteration gives H≪_c log(6k)(2+1/c)^k. Let c approach θ to get
(3) from k≤2(S+N+2)+7. Without the density input, using just
singleton paths in the same integer-gap argument gives a bound
on H whenever there are boundedly many prime factors.

## Checks

[Lean checks](TwoSteps.lean) cover the modular transitions, the
two hits under translation and two counting inequalities.
[Axiom report](TwoSteps.log). The assembly, exponent estimates
and external dependencies remain written mathematics.

[Finite controls](check_two_steps.py) check 1,479 integer-gap cuts
in 315 path covers of the five examples. They also verify finite
state bounds on paths of every length. With bases 3, 5 and 7
removed the maximum excess in the relaxed model modulo 105 is 13,
improving the sufficient 17 above. Modulo 3255 the excess minus
120 times the pair count is at most 129. The code constructs a
nonnegative potential on states and checks every edge inequality.
The [output](two_steps_checks.log) records both maxima.

## Forcing a specific four-step pattern

**Stronger version of (5).** In that result replace C either by
the number of occurrences of 1,1,1,5 or by the number of occurrences
of 5,1,1,1. The steps are read upwards, on consecutive whole edges
of the forest in question. Thus, for example, if G is polynomial
and all odd rows have t≤6, for all sufficiently large a there must
be at least a^0.15242 occurrences of each pattern. In the first
orientation the five full powers are

    y,  2y−1,  4y−3,  8y−7,  256y−225.

In the second they are y, 32y−1, 64y−3, 128y−7, 256y−15.
The first and last entries cannot coincide across the same
orientation at different starting values. The estimates concern
separate counts and do not require disjointness between orientations.

### A finite lemma on all lengths

Consider any path using just 1 and 5, all values coprime to

    P = 7·11·13·17·19·23·31.

If the path contains no three successive 1-steps, then its length
is less than L=410572800. This coarse bound suffices.

Keep the current unit residue modulo P and the trailing count of
ones, initially zero. A 5-step resets that count to zero and a
1-step increases it, disallowing an increase from two. Update the
residue by multiplying by 32 or 2 respectively and subtracting one.
There are 3φ(P)=L states. The graph has no directed cycle.

To check the last assertion, start with the three counter states
and append one prime coordinate at a time. Lift each remaining
edge over all nonzero input residues, discarding zero output
residues. After each lift discard all edges whose ends lie in
different strongly connected components, and discard isolated
vertices. This is safe because a directed cycle in the full
graph projects to a closed walk at every earlier stage, so all
its edges survive every such pruning. Conversely, this argument
does not discard transient paths when deducing the length bound.
That bound uses the size of the **unpruned** graph. A walk of L
edges there would repeat a vertex.

[Python computation](check_three_ones.py) using SciPy and an
[independent C++ traversal](replay_three_ones.cpp) using a different
prime order both end with zero cyclic edges. At the final prime 23
each considers 2,965,578 lifted states. [Python output](three_ones.log)
and [C++ output](replay_three_ones.log). Reproduce with
`python3 check_three_ones.py` and
`clang++ -O2 -std=c++17 replay_three_ones.cpp -o /tmp/replay_three_ones && /tmp/replay_three_ones`.

### From the finite lemma to the power bound

In the argument for (5) cut out the bases dividing 15P, at a cost
of at most 18 edges. As before each resulting path, apart from
one initial step and at most seven 3-steps, consists of at most
eight stretches of 1 and 5. For each stretch remove every 5-step
immediately preceded by three 1-steps. This cuts the stretch
into at most one more piece than the number removed. In each
piece the prefix ending at the last 5 contains no 111. Otherwise
the first 5 following that triple would have been removed.
So each piece has at most L five-steps by the finite lemma.
For the opposite orientation instead remove every 5 immediately
followed by three 1-steps, and use the suffix beginning at the
first 5. Its initial counter may be set to zero.

With C now counting the chosen orientation, there are at most
L(8(b+18)+C)+C five-steps within the stretches. All other
contributions to the excess are O(1+S+B₇). This proves the
same estimate O(1+S+B₇+C) as in (5), with a larger absolute
constant. Fixed numerical constants are absorbed by the strict
slack between the chosen exponents and the limiting exponents.
No assertion is made that the resulting threshold is small.
