# Reusing the same branches in a signed cancellation

Let n be unitary perfect. Write X_v=v^(ν_v(n)) for the full power of
each prime v dividing n, a=v₂(n), m for the number of odd bases
and H=max log X_v, including the binary power. All logs are binary.
Put M=m+3.

For each odd row v consider the odd part of X_v+1. Count by b the
rows for which this is **not exactly one full power X_w of an odd
prime w in n**. This includes rows with odd part 1, rows sending to
two or more odd primes, and rows sending only an incomplete power
to one odd prime. There is no upper bound on the size of any of
these payments in the argument.

**Result.** With k=b+1,

    H ≤ 6 M^((k+1)(k²+13k+3)).                                    (1)

Thus if H grows and m≤(log H)^C for fixed C, one must have

    b ≫_C (log H / log log H)^(1/3).

Since H≥a this last conclusion also holds with a everywhere in place
of H. At fixed b the bound on H is polynomial in m. One can have
many odd bases with a large b, and (1) does not bound a.

A second application sharpens [ChainWidth](ChainWidth.md). For
a forest and a band [L,U) under its hypotheses, let k≥1 bound
the width. With m₀ forest vertices and M=m₀+2,

    log(U/L) ≤ k (k²+13k+3) log M + k.                             (2)

The old right side grew exponentially in k. In particular with
omitted inputs F≤a^(1−δ) and width at most k in a fixed range
[a^α,a^β), 1−δ<α<β<1, the odd support must satisfy

    m+2 ≥ 2^(−1) a^((β−α)/(k(k²+13k+3))).

For the simple returns to an odd prime of log height E in ChainWidth,
with B the log cost of omitted returns and at most k leaves, this gives
B+3 ≫_k E^(1/(1+k(k²+13k+3))). Indeed m₀<B and we can take L=B+3
and U=E when L<E. The single-chain estimate there is stronger for k=1.

## 1. A local counting lemma

On an interval [L,U), let j≤M−2 chains have entries with heights
s log p in that interval, for nonnegative integers s and an integer
p≥2. M≥3 and L≥2. There are at most M−2 entries altogether.
A choice takes at most one entry per chain. Its height x is the sum
of the chosen heights. Suppose for this interval and **every**
subinterval the choices, restricted to entries in that subinterval,
have a signed relation of the following kind. Use the current
endpoints L,U in each relation. With d=16 M L, require

    0 < Σ_A c_A 2^(−x_A) ≤ 2^(d/2−U),       Σ_A |c_A| ≤ 2^(d/2),

where c_A are nonzero integers with sign (−1)^|A|, including a
positive constant for the empty choice. Coefficients may change
in a subinterval. Then

    log(U/L) ≤ (j²+13j+3) log M.                                  (3)

The point is that one can use the same entries again after
cancelling a full choice. The old argument used different entries
at successively smaller sizes.

### Allowance for carries

There are at most N=M^j choices. Sort their heights together with
a marker at U and break the list at gaps greater than d. Each
cluster strictly below the marker cluster sums to zero. Indeed at
such a gap, with last lower height h, the lower sum is a multiple
of 2^(−h), since the individual denominators are powers of p. The
absolute sum above the gap and the bound on the total sum are
both at most 2^(−h−d/2). Thus the lower sum vanishes. Subtract
successive lower sums to get the cluster assertion.

Put J=(N+1)d. At every height x<U−J in the list an opposite sign
occurs within J. In particular every choice occupying all j chains
at such a height has a neighbour occupying strictly fewer chains.
This remains true with coincident heights or large coefficients.

### Repetition

Assume j≥1 and let P=M^(j+6). We have 2J≤P L. If the central
interval [P L,U/P) is nonempty and every chain meets it, fix one
entry there from **each** chain.

Consider the finite set S of heights of choices occupying fewer
than j chains. It contains zero. Given any x in S, pick a choice
realising x and fill all vacant chains with the fixed entries.
The new height y satisfies

    x+2J ≤ y ≤ x+j U/P.

Put D=j U/P+J. Whenever x+D<U, we have y<U−J. Hence some height
z in S satisfies |z−y|≤J, so x<z≤x+D. This step starts afresh
from z. The entries are used to index terms of an identity, so a
previous use of an entry poses no restriction on the next choice.

Starting at zero, strict increase forces termination with x+D≥U
in at most |S|−1 steps. Consequently

    U ≤ |S| D ≤ N(j+1)U/P < U,

using J≤U/P from the nonempty central interval. This contradiction
shows that at least one chain is absent from the central interval.

### Removing one chain

When j=0 the constant integer alone forces U≤8ML, giving (3).
Otherwise either U≤P²L or [P L,U/P) satisfies the hypotheses with
at most j−1 chains. Consequently the loss in log(U/L) at this step
is at most 2(j+6) log M. Summing from 1 to j proves (3). There
is no multiplicative loss from the bound at j−1.

## 2. A path cover with arbitrary rational factors

In fact (1) is an instance of a bound on any partition of all
the X_v, **including 2^a**, into k ordered lists. Within a list
write the powers in order as x₀,...,x_f. Allow

    x_i+1 = p^h_i (A_i/B_i) x_(i−1)        for 1≤i≤f,

where p≥2 is the same integer in every list, h_i is a nonnegative integer, and A_i,B_i
are positive integers. Put

    Q=Σ log(A_i B_i)     over all links,    W=2+Q.

There is no required relation at x₀. In particular there is no
charge to Q for the factorisation of x₀+1. We claim

    H ≤ 3W M^((k+1)(k²+13k+3)).                                  (4)

Set s_i=h₁+...+h_i and r_i=∏_{l≤i} B_l/A_l. By telescoping,

    x_i r_i p^(−s_i) = x₀−Σ_{l≤i} r_l p^(−s_l),
    ∏_{i=0}^f x_i/(x_i+1) = (x₀−Σ_{i=1}^f r_i p^(−s_i))/(x₀+1).

The list factors on the right multiply to exactly 1/2 by unitary
perfection. All are positive and less than 1. Define V as the
maximum of all log x₀ and all s_i log p. By the first identity
H≤2V+Q. If V≤W we are done.

Take any W≤L<U≤V such that no log x₀ is in [L,U). Ignore lists
with log x₀≥U. On every other list discard terms of height
s_i log p≥U, and absorb the terms below L into its constant.
Thus the retained lists are positive constants less than one
minus sums of positive monomials with heights in [L,U).

The product after discarding exceeds 1/2, since a maximum at V
causes at least one strict omission. The product increases by at
most (m+1) 2^(Q−U) by telescoping changes between factors bounded
by 1. Indeed a discarded term contributes at most 2^(Q−U), and
an ignored list contributes at most (f+1)2^(Q−U) by the displayed
formula. After expanding the product and subtracting 1/2, the
empty coefficient is still positive, because dropping every
remaining negative term can only increase the product. All other
choices have the required signs.

A common multiplier clearing the coefficients, leaving the powers
p^(−s_i) at the retained positions untouched, is

    2 ∏_{retained lists} (x₀+1) p^floor(L/log p) · ∏_{all links} A_i,

where the p-power occurs once per retained list. Each term of
the expansion uses at most one coefficient per list. The multiplier
has log at most 1+k(2L+1)+Q≤4ML. Before clearing, the sum of the
absolute coefficients including the subtracted constant is at most
1+∏_{retained lists}(1+f 2^Q)≤1+2^(m+1+kQ).
The two bounds of Section 1 follow with d=16ML. For example
their combined log cost for the absolute sum is at most
4ML+1+m+1+kQ≤8ML. The same computation works at every subinterval.

Cut [W,V) at the at most k different values log x₀. On an open
piece use (3) on closed-left subintervals and take limits to its
endpoints. Summing over at most k+1 pieces gives (4) since H≤2V+Q.

For (1) form a directed edge from w to v whenever the odd part of
X_v+1 is X_w for odd v,w. Every such edge strictly increases full
power, since X_v≥2X_w−1. Each v has at most one predecessor and
each w at most one successor, the latter by the odd valuations
in the unitary perfect identity. Thus the lists start at precisely
the b exceptional rows. Include 2^a as a singleton. Now p=2, all
A_i=B_i=1 and W=2, proving (1).

## 3. Application to the return forest

Use Sections 1–2 of [ChainWidth](ChainWidth.md). Its signed relation
has exactly the bounds required by Section 1 here. Within a band
made up of mutually incomparable chains, antichains are exactly
the choices in (3). On every subinterval the same construction
supplies a new signed relation. Thus (3) applies directly.

For a general band the induced forest has at most k leaves and
at most k−1 branching vertices. Cut the interval at their heights,
meaning only the heights of the branching vertices. In each open
piece the remaining vertices are a union of at most k mutually
incomparable chains. Indeed the vertices on the path between any
comparable pair have intermediate heights, allowing equality with
the two endpoints of the path. So no intermediate branching vertex
can have been removed from such a path in that piece. Applying
(3) inside each piece and taking limits gives (2), even without
its final additive k.

## 4. Several suppliers at several odd primes

Fix an odd p with E=log X_p. For every other odd q choose one
incoming payment M_q, possibly from 2. Write

    F_p=Σ_{odd q≠p} log(X_q/M_q).

Start from p and follow the chosen edges, excluding 2 and stopping
before any return to p. This gives a forest by uniqueness of the
incoming edge. Mark all reached vertices paying p. Let k be the
maximum number of pairwise incomparable marked vertices. For k≥1,

    E ≤ (a+3+2F_p) M^(k(k²+13k+3)).                              (5)

Indeed retain every reached odd vertex distinct from p and take
every copy of p supplied there in the normalisation of ChainWidth.
The product I of extra inputs has log at most F_p. Every unused
output at p and in the forest is either a binary payment or an
unchosen payment to another odd prime. Thus log(C₀ O)≤a+1+F_p.
Every vertex of positive subtree return weight has a marked
descendant, possibly itself. Disjoint subtrees give distinct
incomparable marks. Apply (2) without its optional final k on
[W,E) if E>W, using W≤a+3+2F_p. If k=0 the same bound holds
with exponent zero, since X_p I/(C₀ O)<1 in that case.

In particular, for fixed δ>0, E≥2^(δa) and F_p≤2^(δa/2)
force k ≫_δ (a/log a)^(1/3), since m≤a+1. A large number
of payments along a few paths would not suffice. There is no
upper bound on the number of primes with several suppliers.

There is also a version charging only retained paths. Choose any
nonempty subset of marks and keep just them and their ancestors
back to p. Let B be the log weight of p left unselected, summing
over all sources, and J the log of I on the retained vertices.
Use k for the width of the selected marks. Cancellation gives

    2^(B+J) < C₀ O ≤ 2^(1+B+J),     W≤3+B+2J.

Each of the m₀ retained vertices and p contributes a factor two
to C₀ O. Hence m₀≤B+J. In (5) we may replace a+3+2F_p by
3+B+2J and M by B+J+2. The single-chain estimate improves this
to E≤(B+J+1)(11+3B+6J) when k=1. The corresponding issue for a
single path from 2 needs a different argument because the binary
payments are then selected returns. See [PathPeriod](PathPeriod.md).

## Scope of verification

[Lean](ChainReuse.lean) checks a link identity, one cancellation
move, the finite ascent bound and the algebra for removing a level
([axioms](ChainReuse.log)). The [replay](check_chain_reuse.py)
checks 571 covers of the five known examples. Only one actual signed
cutoff had a nonconstant choice, and none had two active chains.
Five synthetic rational products with the same total 1/2 supply
9,442 cutoffs with multiple active chains. A separate polynomial
identity exercises 19,899 transitions that reuse a fixed entry
([output](chain_reuse.log)). The synthetic data make no claim
about primality or occurrence in a unitary perfect number. The
asymptotic deductions and applications remain written arguments.


The [additional replay](check_return_width.py) checks all 51
parent selections for odd p in those examples, including seven
with extra inputs in the forest, and 57 choices after trimming.
None has two marked vertices. These tests check bookkeeping,
not the asymptotic conclusion ([results](return_width.log)).
