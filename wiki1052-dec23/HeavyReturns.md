# Two vertices per doubling in a forest of returns

All logarithms are binary. Let p be an odd prime with exact power p^e
in a unitary perfect number. Follow odd full powers supplied entirely
by a single parent, starting at p^e and stopping before re-entering p.
At distinct sites v choose 1 ≤ h_v ≤ ν_p(X_v+1) copies returning
to p, where X_v is the full power at v. Retain the chosen sites
and all their ancestors below p^e. Set h_v=0 at the other retained
vertices. Write

    b=e−Σ h_v,    B=b log p,    E=e log p,    D=log(e/b).

Let n count all retained vertices, excluding p itself. Then b≥1
and, uniformly as D tends to infinity,

    B > n ≥ (2−o(1)) D.                                          (1)

Consequently as E tends to infinity,

    B ≥ (2−o(1)) log E.                                          (2)

Indeed for B≤2 log E we have D=log E−O(log log E), and larger B
already suffices. For a selection of all first returns, B is the
logarithmic weight required from outside those returns. This applies
in particular when p is the only split odd prime.

The earlier [recurrence](ReturnRecurrence.md) gives coefficient
about 1.099 in (2) for simple descendants. The argument here uses
the [whole-power forest](StrictReturns.md), parity in a polynomial
expansion and the positive series method of [ReturnDensity](ReturnDensity.md).
There is no depth or branching hypothesis, and no abc input.
The count n includes unmarked ancestors. The result does not give
the same bound on the number of paying sites or imply finiteness.

## The forest and two disjoint counts

The full powers satisfy the unitary perfect identity ∏(X+1)=2∏X.
An odd child supplied in full has a unique parent, and strictly
decreases in size along the path. Write

    p^e+1=C ∏_{roots v} X_v,      X_v+1=a_v p^h_v ∏_{children w} X_w.

All multipliers C,a_v are positive even integers. Put Λ=C∏a_v.
Cancelling gives

    2^(n+1) ≤ Λ = p^b (1+p^(−e)) ∏_v (1+1/X_v) < 2 p^b.

The product of abundance factors omits the binary row. Every
unitary perfect number is even, since for an odd number the
identity allows at most one prime factor and a single row cannot
suffice. This proves b≥1 and n<B.

It is enough to work along any sequence with D→∞ and n=O(D).
No bound on B/D is required. Set

    L=log D,     r=ceil √L.

Call a vertex heavy if its retained subtree, including itself, has
at least r vertices, and light otherwise. A mark means h_v>0.
We prove that there are at least D−o(D) light marks and at least
D−o(D) heavy vertices. These counts are disjoint. No vertices
need to be contracted.

## Parity forces many light marks

Replace p by an indeterminate x on the right of the forest equations,
recursively defining

    F_v(x)=a_v x^h_v ∏_{children w} F_w(x) − 1,
    F(x)=C ∏_{roots v} F_v(x).

Then F(p)=p^e+1, the constant term is nonzero (each F_v(0) is odd),
and the degree is e−b. Every coefficient of F is even. The sum of
absolute coefficients is at most C∏(a_v+1)≤2^n Λ, by induction.

For consecutive nonzero degrees i<j, the sum of terms through i
at x=p is even and is congruent to 1 modulo p^j. Its difference
from 1 is therefore nonzero and of magnitude at least p^j. Thus

    p^j ≤ 1+2^n Λ p^i,       (j−i) log p ≤ n+B+2.

Since n<B, the number of nonzero degrees is at least a constant
times (e−b)/b, hence at least 2^(D−O(1)).

In any term obtained by expanding the recursion, the marks whose
powers of x are taken form an ancestor-closed subset of the marks.
The exponent is determined by this subset. Restricted to heavy
marks it is still ancestor-closed. Its maximal elements in the
downward direction have disjoint subtrees of size at least r, so
the restriction has at most

    Σ_{j≤n/r} binom(n,j) = 2^o(D)

possibilities, by the elementary binomial bound and n=O(D).
Even allowing every subset of the light marks now proves the
first count.

## Absorbing the heavy subtrees

Fix 0<δ<1/2. Set y_v=1/(X_v+1) and z_v=log(1/y_v). The heights z_v
decrease strictly down a path. Consider real scales T in

    B 2^(√D) ≤ T ≤ E/4,

with length measured in log T. This interval has length D−o(D).
Except on a set of length o(D), both estimates below hold uniformly:

    Σ_{z_v<T/L} z_v ≤ T/√L,        #{v : T/L≤z_v<T} ≤ L^(1/4).    (3)

Indeed, integrating the first sum divided by T against d log T
costs O(1/L) per vertex, and integrating the second count costs
at most log L per vertex. Apply Markov's inequality and n=O(D).

We claim that for every scale satisfying (3), for D sufficiently
large depending on δ and the bound on n/D,

    Σ_{heavy v, z_v<T} z_v ≥ (1−δ) T.                            (4)

Suppose this fails along a sequence. Absorb every heavy vertex
of height below T together with its entire subtree, and also
every vertex of height below T/L. This set S is closed under
descendants. Its roots are the vertices in S with no parent in S.
Multiplying the starting fraction p^b/Λ by the abundance of S
gives U/W, where cancellation yields the integers

    U=p^(b+Σ_{v∈S}h_v) ∏_{v∈S} a_v,
    W=Λ ∏_{roots of S} X_v.

Every root is either heavy of height below T or has height below
T/L. Thus, by (3) and failure of (4),

    log U ≤ log W ≤ B+1+(1−δ)T+T/√L ≤ (1−δ/2)T.                 (5)

The factor of U left after removing the displayed power of p has
log at most B+1. Counting only roots in W is what allows arbitrarily
large absorbed subtrees.

Call the remaining vertices of height below T active. Each is light
and has height at least T/L, so the union of their subtrees contains
at most r L^(1/4)=o(L) vertices. Write

    F=∏_{active v} (1−y_v)^(−1).

Here and below F denotes a number, independent of the earlier
polynomial notation. We have F<2 and

    0 < W−UF ≤ W(n+1) 2^(−T).                                   (6)

Indeed UF/W is the product of (1−y_v) over z_v≥T divided by
1+p^(−e). The latter factor gives strictness even if the omitted
set is empty. We next show (5) and (6) are incompatible.

## A positive expansion on the light subtrees

We include the details of the [positive expansion](ReturnDensity.md)
since the starting denominator here can have log comparable to T.
On the union of the active subtrees put β_v=log(T/z_v)≥0. Choose

    D^(1/4) ≤ g ≤ D^(1/3),      Σ_{β_v≤g} β_v=o(g).

For existence integrate Σ_{β_v≤g} β_v/g against dg/g. Each vertex
costs at most one, the number of vertices is o(L), and the measure
of the range is of order L. Keep the vertices with β_v≤g and call
their immediate omitted children boundary vertices. The kept set
contains every active vertex since log L<g. Each kept component
starts at an active vertex, by monotonicity of z_v.

For a kept vertex the exact substitution is

    y_v = p^(−h_v) a_v^(−1) ∏_{boundary children w} X_w^(−1)
                     · ∏_{kept children w} y_w/(1−y_w).

Process the kept vertices from parents to children. A vertex with
incoming exponent s and activity indicator i begins with the factor
y_v^s (1−y_v)^(−s−i), where s=0 at a root. Expand this as

    Σ_{j≥0} binom(s+i+j−1,j) y_v^(s+j),

using just 1 if s+i=0. Retain j≤floor(8T/z_v), make the substitution
and pass s+j to each kept child. Denote the finite result by F₀.
There are at most N terms, with

    log N ≤ Σ_{kept v} (4+β_v) = o(g).

All passed exponents are at most

    M=ceil(8(n+1) 2^(max kept β_v)) = 2^o(g),

taking the maximum as zero for the empty set. These bounds follow
from the product of the numbers of choices and the sum of the
truncation lengths along a path. At any vertex the omitted tail
relative to the full factor is at most

    2^(−4T) (1−√y_v)^(−s−i) ≤ 2^(−4T+M+1),

using y_v≤1/4 and bounding half the power of y_v in each omitted
term by 2^(−4T). All coefficients are nonnegative, so the relative
losses add over at most n expansion steps. Since F<2, this gives

    0 ≤ F−F₀ ≤ 2^(−3T)

eventually, including the case of no active vertices.

Clear denominators other than powers of p using the integer

    Q=(∏_{kept v} a_v · ∏_{boundary w} X_w)^M.

Since each boundary height is below T 2^(−g),

    log Q ≤ M(B+1+nT 2^(−g)) = o(T 2^(−g/2)).

Here T/B≥2^(√D), n=O(D) and g≤D^(1/3). The binomial coefficients
in a term cost at most n(M+1) bits by the binomial theorem.
Together with the factor of U of log at most B+1, we obtain

    Q U F₀ = Σ_{i=1}^N k_i p^(−u_i),
    k_i positive integers,     log k_i ≤ R=ceil(T 2^(−g/2)),

where the u_i are signed integers and N can be taken to be the
actual number of terms.

## An integer gap and the count of heavy vertices

Choose an integer shift 0≤j≤δT/(4 log p). For each term forbid

    0 < (u_i−j) log p ≤ R+ceil(log N)+2.

The forbidden fraction tends to zero since log p≤B and
N(R+ceil(log N)+2+log p)=o(T). At an allowed shift Q p^j U F₀ is
an integer plus a remainder in [0,1/4]. By (6) it is strictly
below the integer Q p^j W. But (5) and (6) give

    3/4 ≤ Q p^j (W−UF₀)
        ≤ Q 2^(δT/4) [W(n+1)2^(−T)+U 2^(−3T)] = o(1).

This proves (4).

Sort the heavy heights in nondecreasing order z₁,…,z_k and let
S_i=z₁+⋯+z_i. By (4), the intervals

    [z_i, S_i/(1−δ)],      1≤i≤k,

cover length D−o(D) in log T. Each adds length at most
log(1+1/(1−δ)). Indeed, for i>1 the new part starts at or above
max(z_i,S_(i−1)/(1−δ)), since both endpoints are nondecreasing.
Divide the new right endpoint by this maximum. The same bound
holds for the first interval. Hence

    k ≥ (D−o(D))/log(1+1/(1−δ)).

Let δ decrease to zero. This proves the second count and completes
(1). The argument is elementary and asymptotic. It gives no
uniform upper bound on the exponent e.
