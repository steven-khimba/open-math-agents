# A collective bound for paths of arbitrary length back to one prime

Let n be unitary perfect. Write Q_r=r^v_r(n) and draw an edge r→s
of value s^v_s(Q_r+1) whenever s divides Q_r+1. Choose any starting
prime p including 2, put Q_p=p^e, N=e log p and use natural logs.
Choose paths

    p → q₁ → ⋯ → q_t → p,      t≥1,

with all interior vertices odd, different from p and distinct across
and within paths. They may occur to arbitrary powers and have other
suppliers. The last edge has value p^h. For each interior vertex q,
let I_q be Q_q divided by its incoming path edge. Put C=∏ I_q
on each path. Then for N sufficiently large, uniformly,

    N − ∑ h log p + 2∑ log C ≫ √(N log log N).                    (1)

Thus with no extra inputs, even choosing the largest return in each
separate branch leaves this much to be supplied elsewhere. For p=2
the actual total received is N+log 2, which only strengthens the
conclusion about the omitted amount. There is no depth bound, and
the implicit constant does not depend on p. The loss from log N in
[SelfSpacing](SelfSpacing.md) to log log N accounts for paths with
the same normalised congruence. This proof uses no abc input.

## Compressing a path

Let X be the first edge value, an odd prime power dividing p^e+1,
and let O_q be (Q_q+1) divided by the outgoing path edge. Put
A=∏ O_q, H=h log p and V=log(4AC). Then

    C X = A p^h − B,       1≤B≤2AC,       log X ≥ H−V.             (2)

Indeed the final full power is O_last p^h−1. When a tail has
C' Q_child=A' p^h−B', the parent satisfies
I_child (Q_parent+1)=O_parent Q_child. The new numerator coefficient
is O_parent A', the denominator is I_child C', and the subtracted
integer is O_parent B'+I_child C'. Finally multiply the denominator
by I_first to use X. In B/(AC), the successive constant terms are
bounded by 1, 1/2, 1/4, … since every nonterminal O is even.
Alternatively expand B as a sum over stopping vertices, bounding
each term after division by AC by the reciprocal of the product of
the O's from that vertex to the end. The exact product identity

    A p^h = C X ∏_{interior q}(1+1/Q_q)

gives the log estimate since the full abundance is 2. Across paths
the first edges multiply to a divisor of p^e+1. Hence

    ∑ log(AC) ≤ N−∑ H+2∑ log C+O(1).                            (3)

All paths except possibly one have AC≥2. Indeed AC=1 forces one
interior vertex and X=p^h−1 odd, hence p=2. Then X divides 2^e+1,
and the order of 2 modulo 2^h−1 is h. Since −1 must be a power
of 2 modulo X, h is even and X divides 2^(h/2)+1, forcing h=2.
So ∑V≤3∑log(AC)+O(1).

## Collision and spacing

Take any D with X dividing p^D+1, and write Z=D log p. If H>4V
then H≤2Z by (2) and log X≤Z+log 2. Take k nearest to D/h.
Modulo X, A p^h≡B and p^D≡−1, so X divides the positive integer

    p^(D−kh) B^k+A^k    if D≥kh,
    B^k+p^(kh−D) A^k    otherwise.

By (2) its log is at most log 2+H/2+kV. Thus
H≤H/2+(Z/H+3)V and H²≤14 Z V.

Fix K=100, put R=K√(N/log log N) and call a path exceptional
if H>RV. Taking D=e gives

    H < 14N/R,        V < 14N/R² = (14/K²) log log N.

First bases q₁ dividing e give only O(log N) paths and hence o(N)
exceptional weight. Otherwise take 2d=ord_{q₁}(p), c=e/d.
Then c is odd, X divides p^d+1 by lifting, and X≡1 modulo d.
The collision with D=d implies

    H < 14N/(cR),       d log p > R² V/14.

In particular d≥N^(1/3) eventually since log p≤H<14N/R.

Write T=B+C. For two exceptional paths at the same c, H₁≥H₂,
we have

    A₁ T₂ p^(h₁−h₂) ≡ A₂ T₁ modulo d,

by (2), cancelling only a power of p. Both A and T are at most
exp(V). If the two integers differ, the first is at least d since
the second is smaller than d. Thus H₁−H₂≥(log N)/4 eventually.
Equality of the integers means precisely equal rational values
A p^h/T. Choose one representative per value. As in SelfSpacing,
the sum of representative H is at most

    ∑_{c≤e} (14N/(cR)) (1+56N/(cR log N))
      ≪ (N/R) log(2N) + N²/(R² log N).

Unlike the one-step case, several paths may give the same value.
But each triple (A,T,C) then determines X by (2), and first bases
are distinct. There are at most exp(42N/R²)=(log N)^(42/K²)
triples per value. Within one value H differs by at most 28N/R²,
so all weights are at most twice their representative's eventually.
Multiplying the displayed bound by twice the multiplicity gives
o(N). This proves ∑_{exceptional} H=o(N), including the omitted
first bases dividing e.

If ∑H<N/2 then (1) is immediate. Otherwise ∑V≥N/(3R) eventually.
Apply (3) and the conversion to ∑log(AC) to finish.

## What this requires of a branching return

Use the stopping rule of [ReturnLayers](ReturnLayers.md), or start
at 2 and stop at 2 or any split odd prime. Group returns by first
unsplit child and in each group retain just the largest payment
back to p. Unique parents give disjoint paths and C=1. Thus the
log weight arriving from outside these groups plus the sum of all
payments other than the largest in each group is ≫√(N log log N).
In particular this bounds outside supply alone if every group
returns at most once. When several returns share an initial child,
the omitted payments may still cover the whole shortfall.

[Lean](PathSpacing.lean) checks the recurrence, cross multiplication
and collision inequality ([axioms](PathSpacing.log)). [Finite checks](check_path_spacing.py)
enumerate individual paths on five examples, testing the compression
and modular collision ([counts](path_spacing.log)). They do not
certify the asymptotic proof or test its large-height threshold.

## Whole-number version without a restriction on split primes

Every vertex is reachable from 2. Otherwise the nonempty set U of
unreachable odd vertices has all its incoming payments from U, so
∏_{q in U} Q_q divides ∏_{q in U}(Q_q+1)/2^|U| where the division
by 2^|U| applies to the whole product. This is impossible by size.
Choose any spanning tree directed from 2, for example by shortest
paths. Choosing a largest supplier independently at each vertex
is unnecessary and could introduce cycles.

For each child r of 2 in this tree let B_r be its entire branch,
including r. Write t_q=v₂(Q_q+1), a=v₂(n), and set

    F = ∑_r (∑_{q in B_r} t_q − max_{q in B_r} t_q),
    J = ∑_{q odd} log₂(Q_q / value of its incoming tree edge).

Choose the maximising endpoint in each branch. The resulting paths
back to 2 are internally disjoint and their extra input logs sum
to at most J in bits. Since ∑ t_q=a+1, (1) gives, for every tree,

    F + 2J ≫ √(a log log a).

One can replace J by the sum just on the chosen paths. Also J is
at most log₂ of the odd part of n/rad(n), since each edge supplies
at least one copy. Thus either repeated odd factors contribute that
order of extra bits or even the best single endpoint per branch
misses at least that order of the dyadic payments. The inequality
does not exclude either possibility.
