# Removing every cycle among the factors of one terminal cofactor

Use the binary return paths of [ExitMass](ExitMass.md) in a unitary
perfect n. All logs are binary. Write a=ν₂(n), t=log log a, v the
odd part of a and G=Σ_{d|v}(φ(d)/d)√(d/v). The selected paths go
from 2 back to 2 with nonempty odd interiors, distinct throughout
and across interiors. Edges carry the entire part of the successor
on the child. Put J equal to the sum of logs of full interior powers
divided by their incoming payments. At each last vertex write
X_last+1=2^h u with u odd, and set B=a+1−Σh+2J.

## A pointwise inequality

Use the product F_q from ExitMass for every repeated odd prime q.
In brief k is the largest power of two dividing ν_q(n). Start with
q^k+1 and, if k<2^ceil(log log t), expand the simple odd children
by replacing x with x+1 until only 2 and repeated primes remain.
Otherwise use q^k+1 directly. Draw arrows q→r for odd primes r≠q
dividing F_q. These products and arrows are fixed before choosing u.

For u supported on repeated primes let A be its prime support. Look
at the directed graph induced on A. Let D be the set of vertices
with no incoming arrow from A, and E the set of distinct targets
outside A of arrows from A. For any set S of at most
L=floor(log t/(2 log log t)) odd primes put

    W_q(S) = min(q, part of F_q away from 2, q and S),
    P_S(u) = Σ_{q in D} log W_q(S),
    R_S(u) = Σ_{r in E outside S} log r,
    w_S(u) = min(t, max(P_S(u), R_S(u))).

For other u put w_S(u)=0. One can further put w_S(u)=0 if the
path contains a repeated interior prime. Each of the two sums
counts only payments on arrows that cannot be in a directed cycle
inside A. The maximum avoids double counting. R counts just one
copy of each external prime. P counts only capped payments by
vertices with **no** incoming arrow, ignoring even the arrows
between successive nontrivial strongly connected components.

**Written result.** Uniformly for every selection of paths,

    B + (5/8) Σ_paths w_S(u) ≥ (3/2−o(1)) G √(at).                (1)

There is no upper hypothesis on B. One fixed S may have elements of
arbitrary size. In addition w_S can be minimised separately on each
path over this fixed list and all lists of size ≤L drawn from primes
≤2^(t/log t). Different paths can use the same q. The sum in (1)
is a sum of scores per path, not disjoint outgoing payments across
all paths. A cycle visiting a prime outside A is still possible.
There is no upper bound here on the left of (1).

In particular for 0<ε<3/2, if B≤(3/2−ε)G√(at), then
≫_ε G√(a/t) paths have w_S(u)≫_ε t, even with separate minimisation.
This follows from the proof below using only paths with
D_cost<(3/2)h√(t/Z) in (1). There are O(G√(a/t)) such surviving
paths when B is in this range, as explained below.

## Encoding an induced graph without listing its edges

Fix n throughout. Consider labels u with log u≤Mt for fixed M.
For each source strongly connected component of the graph on A
having at least two vertices take its least prime. Let b multiply
these primes. The singleton source components are precisely D,
since self-arrows are absent. Let c multiply D. Then

    2 log b + log c ≤ log u.                                      (2)

The roots given by the prime factors of bc reach all of A by the
acyclic graph of components. Knowing b,c, process the roots and then
each newly accepted vertex in a fixed order. At each out-neighbour
not yet classified, read one bit saying whether it belongs to A.
Record rejected vertices too, so no question is asked twice.
The prime factors of bc are known to be accepted at the start.

This decodes A. The total number of bits is ≤|A|+|E| regardless
of the number of arrows, repeated targets or overlaps between
different searches. If R_S(u)≤t, this is O_M(t/log t), since
|E∩S|≤L and m distinct primes have product at least m!.
The exponents in u on a known A can also be encoded in o(t) bits:
their sum is at most Mt, so there are at most
binom(floor(Mt)+|A|,|A|) choices, of log O_M(t log log t/log t).
These bounds are uniform in the ambient graph. Large exterior
support is already charged by R and needs no decoding.

## Exceptional label count

Let δ=1/log log t. For fixed S, [ExitMass, equation (3)](ExitMass.md)
and its summation give

    Σ_{q repeated odd} q^(−δ)/W_q(S) ≤ t^(1/2+o(1)).

Use squarefree c. Since W_q≤q, the sum over possible c of

    c^(−1/2−δ) ∏_{q|c} W_q(S)^(−1/2)

is at most exp(t^(1/2+o(1))) by multiplying Euler factors.
Include all positive integers b with weight b^(−1−δ), at cost
O(1/δ). By (2) the negative binary log of the joint weight is at most

    (log u + P_S(u))/2 + δMt.

For a fixed pair b,c the decoding and exponent choices above cost
o(tδ) bits if R_S(u)≤t. The total log number of allowed lists S
is at most (1/2+o(1))δt. Consequently except for at most
2^((1−δ)t) labels, simultaneously for these lists,

    log u + P_S(u) ≥ (2−o(1))t    whenever R_S(u)≤t.               (3)

For instance take the error coefficient (2M+6)δ. There are also
at most 2^((1−δ)t) labels with log u<(1−δ)t. Thus on retaining
the other labels and writing w for the minimum of w_S,

    log u + w ≥ (2−o(1))t.                                       (4)

Indeed the cap t suffices when P or R reaches t. This argument
charges no weight to a source component of size two or more.
In particular it allows arbitrarily many cycles in the same label.

## From labels to the path inequality

Use the shortened divisor groups of [DoubleLabels](DoubleLabels.md),
retaining d/v≥a^(−1/20), Z=ad/v and η=φ(d)/d. Let X denote the
shortened first payment and D_cost the log of the product of extra
inputs and unused output factors after shortening. Let U_d be
the unused first bits. The two accounting inequalities are

    U_d+Σ log X ≥ ηZ−2−log v,    Σ_d(U_d+Σ D_cost) ≤ B+log v+2.

Set κ=(3/2)√(t/Z). Only paths with D_cost<κh need further work.
As in [SeparatedSupply](SeparatedSupply.md), these have
h asymptotically between positive constant multiples of √(Z/t)
and √(Zt), D_cost≤10t. Delete paths with small bases and repeated
powers using square spacing, losing o(ηZ) first bits per group.
On the rest write X=Q₁ and Q_i+1=o_i Q_(i+1) before the final
row. Put x=log(∏o_i)/t, y=log u/t, s=h/√(Zt). Then

    D_cost=(x+y)t,     s² ≤ 2x+y+o(1)

by the two roundings there. A nonrepeated factor of u occurs on at
most one path, so at most 2^(10t) paths are deleted for that reason
in each group. Use M=10 in (4). There are O(√(Zt)/log a) classes
per group and u identifies a path in each class. Hence exceptional
labels lose O(Zt 2^(−δt))=o(ηZ) first bits. Also discard x<1−δ
using the second label of DoubleLabels, bounded by 2·2^(xt)
and injective in each class.

On the remaining paths x≥1−δ and y+w/t≥2−o(1). The tangent
inequality at s=2 gives

    (3/2)s ≤ 3/2+(3/8)s²
            ≤ 3/2+(3/4)x+(3/8)y+o(1)
            ≤ x+y+(5/8)w/t+o(1).

The last gap before errors is (x−1)/4+5(y+w/t−2)/8.
Since x+y≥1−o(1), the additive error can be taken relatively.
Thus D_cost+(5/8)w≥(1−o(1))κh. On the other paths that were
already expensive use D_cost alone. Since log X≤h+D_cost
and κ=o(1), the same bounds hold with log X in place of h after
a uniform relative o(1) adjustment. Unused bits pay full cost.
Summing, using Ση√Z=G√a up to negligible omitted terms, proves
(1) with the scores restricted to the surviving cheap paths.
Each of these costs at least (1−o(1))t in D_cost, so their count
is at most (B+O(log a))/((1−o(1))t). This proves the consequence.

[Lean](CycleCoding.lean) checks the tangent, representative and
numerical inequalities ([axioms](CycleCoding.log)).
[Exhaustive controls](check_cycle_coding.py) test all 4,096 loopless
directed graphs on four primes and all 16 supports in each graph
([counts](cycle_coding.log)). The asymptotic proof is handwritten.

## Cycles through arbitrary odd intermediates

Here is a stronger alternative. Keep F_q and W_q(S) unchanged,
but use any fixed loopless directed graph on the odd primes of n
for discovery, including the arrows above. In particular use
**all odd reachability**. Join q to every different odd prime
reachable by an actual payment path that does not visit 2. Thus
the graph includes paths of unbounded length through repeated
primes, as well as direct payments. It contains the earlier arrows
because each expansion of a simple child follows an actual payment.

Compute D and E using the chosen graph. With δ=1/log log t set

    w* = t                                         if |E|>t^(1+δ²),
         min(t, min_S Σ_{q in D} log W_q(S))       otherwise.

Then (1) holds with w* in place of w. In fact one may take the
minimum over any fixed finite collection of these scores and the
original w. For the original graph w*≤w for sufficiently large t,
because deleting L primes from more than t^(1+δ²) distinct primes
still leaves more than t bits. For the enlarged graph the exterior
count refers to reachable vertices, with no assertion that all
are direct payments from A.

To prove this only modify the decoding estimate. When
|E|≤t^(1+δ²) the bit string has length at most 2t^(1+δ²),
but has at most |A|=O_M(t/log t) ones. Enumerating its length
and the positions of the ones costs

    O_M(log t + (t/log t)(δ² log t + log log t)) = o(tδ)

bits by the binomial bound. This proves (3) whenever the count
is below the threshold, without imposing any bound on R_S.
All other estimates are unchanged, including the weights of c,
since the Euler product upper bound already includes every subset
of repeated odd primes. A finite union preserves the negligible
exceptional weight.

Consequently, if B≤(3/2−ε)G√(at), many paths as above have
one of the following properties in the full odd graph.

* More than t^(1+δ²) odd primes outside A are reachable from A.
* The primes q in A unreachable from **any other** member of A
  along odd paths have total capped onward payment ≫_ε t after
  removing self-returns and the allowed list S.

In the second branch, a cycle through two different members of A
cannot pass through a counted q, even if it goes outside A in
between. A cycle visiting just q from A can still pass through
other repeated primes. In the first branch even one large connected
region may account for the reachable vertices of many different
terminal labels. The estimate does not give a contradiction there.
