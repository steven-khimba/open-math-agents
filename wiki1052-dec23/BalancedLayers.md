# A quadratic bound for groups of odd primes, uniform in their sizes

Let n be unitary perfect. Write X_v=v^e_v for each full power and
P(v,q)=q^ν_q(X_v+1) for the payment on an edge, counting only values
greater than one. Logs are binary. Put h_v=Ω(oddpart(e_v)), counting
prime factors with multiplicity.

## Collective result

Use 2 and the odd primes having multiple suppliers as stops. Extra odd
stops may be added. From each stop follow every payment until the next
stop, allowing a return to the start. All intermediate primes have
a unique supplier. These groups partition the rows because full odd
powers decrease strictly on whole edges from odd parents.

Let S be **any** nonempty subset of odd stops, r=|S|. Let H be the log
of the product of payments into S from stops outside S, following
the paths just specified. Then with an absolute constant,

    ∑_{p∈S} h_p² / [r (log(2+h_p) + r)] ≪ H + 1.                 (1)

All transfers between members of S have cancelled, even on cycles.
For a bounded number of stops, h factors in one odd exponent require
order at least h²/log(2+h) bits from outside. The primes and the
factors in their exponents can vary arbitrarily. This complements
[CollectiveReturns](CollectiveReturns.md), which can be stronger
when the exponents have very many divisors. No estimate for linear
forms in logarithms or abc is used here.

For the binary row put a=e₂, h=h₂, m=ω(n)−1 and let r be one plus
the number of odd primes with multiple suppliers. Then

    m ≫ h² / [r (log(2+h) + r)].                                 (2)

This removes the dependence on (log a)/h in [LayerRank](LayerRank.md)
and [LayerPatterns](LayerPatterns.md) for this count. The two
changes are balancing the logarithmic sizes of the steps in the
exponent and using a different approximation tolerance in each block.

## Large payments inside an arbitrary cut

There is a stronger version of (2) which works at any prime.
For odd p take **any set G of odd rows containing p**. Let H be the
log of the incoming product of all payments from outside G including
those from 2. For p=2 take G to contain all rows and H=m.
Write e=e_p, E=e log p, h=h_p. Fix 0<δ<1. Count destinations
q∈G other than p receiving payments from two different rows of G,
each payment having log size ≥E^(1−δ). Set r to one plus this count.
Then

    H+1 ≫_δ h² / [r (log(2+h) + r)].                            (3)

For example, if H=O(h^(2−η)) for fixed 0<η≤1 as h grows, at least
order h^(η/2) different destinations receive two such payments.
No bound on the number of smaller shared payments is required.
For p=2 this implies (2). The bound still allows many destinations,
large H and exponents with very few odd factors.

## Common setup and height check

For odd G write I and O for its incoming and outgoing products
including every binary payment. Then

    O/I = ∏_{v∈G} (1+1/X_v) < 2,    O≥2^|G|,    log I=H.

Thus |G|<H+1. In (1) take G to be the union of the groups rooted
at S. The only possible recipients inside G of a payment from
outside G are the members of S. This gives exactly the H in (1).

In either version log E=O(H+1). Indeed sort the rows of G by
increasing X and put s_i=∑_{j≤i} log X_j. Every proper prefix
abundance differs from the total by at least 1/(I·2^s_i) and at
most 2|G|/X_(i+1), by clearing denominators and telescoping.
For the binary version the ordering includes every row, including
X₂=2^a. The total is 2 and we use I=1.
Hence s_(i+1)≤2s_i+log(2I|G|), proving the claim by iteration.
In particular h≪H+1.

Set θ=δ/8 for (3) and θ=1/16 for (1). The main argument assumes

    H ≤ h²,       r² ≤ θh/100000,       h sufficiently large.         (4)

For (3) the omitted ranges follow immediately from h≪H+1.
For (1) we will sum the estimates at the end.

Put D=E^(1−4θ), Z=E^(1−2θ). Use as coordinates
the r primes just counted, including p. For each other q in G
choose a largest incoming payment from G if one exists. If p
is odd, the total log of payments from outside G is H, so under
(4) each q with no such choice has log X_q≤H. At each q with
a choice, the log of the missing input X_q/P(parent,q) is at
most H+|G| E^(1−δ)≤D for large h. This also holds in the binary
case since there is no outside input. Choices are not made at
the coordinate primes. For (1) instead take the members
of S as coordinates, and the unique incoming payments elsewhere.
In both versions only follow the chosen edges reachable from p.
No directed cycle is reachable because the parent is unique
and p has none.

## Balancing the last factors

Put the largest h−floor(θh) odd factors of e, with multiplicity,
and its whole binary part into b. Let L be the sum of logs of
the remaining factors. While the largest remaining log exceeds
L/(1000r), move that factor to b and recompute L. There are only
O(r log h) such moves. In fact L starts at most log e=O(h²)
by (4), decreases by a fraction greater than 1/(1000r) at every
move and is at least one whenever a factor remains. Exhaustion
is impossible since r log h=o(h). This is where the upper bound
on log e is essential, including for very unequal factors.

Write A₀=b log p. With the final L,

    θh/2 ≤ L ≤ θ log E,       A₀=E 2^(−L) ≥ E^(1−θ).

Distribute the remaining logs in decreasing order, round robin
into 32r lists. Each list has ≥θh/(70r) entries eventually.
Two list sums differ by at most the largest entry, by interlacing
and telescoping, padding with zeros at the end. Hence each sum
lies between L/(40r) and L/(24r). Pair consecutive lists into
16r blocks. Within each block use the first list followed by the
second. In this order multiply the successive prime factors ℓ_i
into a₀=b, giving a_i=ℓ_i a_(i−1) and A_i=a_i log p. A block
starting at height B has A_i≤B 2^(L/(8r)) throughout, and every
second-list index there has A_(i−1)≥B 2^(L/(40r)).

## Actual payments and approximate relations

Use the quotients

    F_i=(p^a_i+1)/(p^a_(i−1)+1),       N_i=a_i−a_(i−1).

Assign the entire q-part of p^e+1 at the first occurrence of q,
including the initial product p^b+1. The factor 2, if present,
is assigned initially. The assigned product Y_i at step i differs
from F_i only by moves of old copies. Indeed an old odd q gains
one copy just when ℓ_i=q by lifting the exponent. Each move costs
log ℓ_i at both ends, so ∑ log ht(Y_i/F_i)≤2 log e, where ht is
reduced numerator times denominator. This works for **any order**
of the factors.

Let G_i consist of reached vertices below chosen roots first
occurring at i, including those roots. These forests are disjoint.
Put z_v=log(X_v+1) and

    R_i(T) = (F_i/p^N_i) ∏_{v∈G_i, z_v≥T} (1+1/X_v),
    V_i=R_i(Z),     w_i=min({A_(i−1)}∪{z_v≥Z in G_i}).

Let ν(R) have coordinates ν_q(R) log q at all primes, with sum
norm ‖ν(R)‖₁=log ht(R). The following bounds hold with absolute
implied constants,

    ‖ν(R_i(0))‖₁ ≤ 4 A_i,
    ‖ν(R_i(0)) outside the r coordinates‖₁ ≪ h^4 D,
    ‖ν(R_i(T))−ν(R_i(0))‖₁ ≤ 2 ∑_{v∈G_i, z_v<T} z_v,
    |log R_i(T)| ≪ h² 2^(−min(T,A_(i−1))),
    |log V_i| ≪ h² 2^(−w_i).                                    (5)

Indeed replace F_i by Y_i temporarily and cancel chosen inputs
against X_v. All remaining positive contributions come from unused
payments and all negative ones, except at p, from missing inputs.
Over noncoordinate destinations inside G the total log of unused
payments is ≤|G|(D+H), by the same accounting as missing inputs.
For odd p outgoing payments from G have total log <H+1, and for
binary p there are none. Restoring F_i costs ≤2 log e. The total
negative log is at most N_i log p plus the errors just counted.
The positive log is at most two more by the formula for R_i(0).
Since h^4 D=o(A₀) this proves the first two claims. The third
follows by multiplying back the omitted rows. The last two
follow from the quotient formula and z_v≥2.

We have V_i≠1. For odd p a nonempty retained product has positive
binary valuation and F_i is odd. The empty case follows from F_i
being 1 modulo p. For p=2, equality would give the retained subset
abundance 2^N_i/F_i. Its numerator is a power of two. At any odd destination outside
the subset the denominator contributes no copies of that prime,
so equality forces zero output there. Thus no odd payment leaves
the subset.
In particular it is closed under chosen children. At each retained
vertex write X_v+1 as 2^t times its chosen child powers times
a rational coefficient. The coefficient uses unused odd outputs
and the missing parts of the child inputs. The unused outputs
all go to the retained subset, disjoint from the coordinate primes.
Thus total log coefficient height is O(h^4 D). The exact-product
exclusion of [LayerForest](LayerForest.md#exact-products-cannot-occur-cheaply)
applies with g=a_(i−1) and the quotient here, since
2^N_i/F_i=1+2^(−g)+O(2^(−3g)). Explicitly its inequality (5)
and prefix argument require at least order g/(h^4 D+log(2+h))
rows, more than h² for large h. This use only needs the unary
coefficient bound there. By (5) and the gap for a nonunit rational,

    |log V_i| ≥ 2^(−6 A_i).                                      (6)

## Short combinations at two different precisions

For K≤h layers with A_i≤B 2^W write v_i for the projection
of ν(R_i(0)) onto the r coordinates. For a positive integer U,
if

    K log(U+1) > r ( W + log U + log h + 12 ),                   (7)

there exist integers c_i, not all zero, with |c_i|≤U and
‖∑ c_i v_i‖₁≤B/32. Indeed the combinations with coefficients
0 through U lie in a ball of radius 4hUB 2^W. A maximal set of
points at pairwise distance greater than B/32 has size at most
(1+256 h U 2^W)^r by disjoint balls of radius B/64. Thus two
of the combinations have distance at most B/32, counting any
repetition as a collision.

Call a block starting at B fast if it contains an index i with
w_i>10B. There are fewer than 8r fast blocks. Otherwise take a
witness from each of 8r of them and apply (7) **globally** with
B=A₀, W=L, U=floor(2^(L/4)). The left side is at least 2rL and
the right is at most (5/4+o(1))rL. By (5) the product of V_i^c_i
has log height at most

    A₀/32 + O(h^5 U Z) < A₀/8,

since U≤E^(θ/4) and A₀≥E^(1−θ). Its absolute log is
O(h³ U 2^(−10A₀)), so it must equal one. This is impossible.
Take the earliest nonzero coefficient at i. By (6) its log term
has magnitude at least 2^(−6 A_i). All subsequent witnesses have
w_j>10 A_i since their blocks start after i. Their combined
absolute log is O(h³ U 2^(−10 A_i)), too small for cancellation.

Now take a nonfast block with starting height B. Throughout its
second list there is a vertex with Z≤z_v≤10B, and
A_(i−1)≥B 2^(L/(40r)). For every real T in the interval

    20B ≤ T ≤ B 2^(L/(50r))

set U=ceil(2^(1000 r L/(θh))), J=1000 h^4 U. By (4), log U≤L/(100r)+1, so U≤E^(θ/4) for large h.
At least half the second-list indices have a row with

    T/J ≤ z_v < T.                                               (8)

Indeed otherwise take the K≥θh/(140r) indices lacking such a row
and apply (7) **locally**, with W=L/(8r) and the present B,U.
The left side is at least (1000/140)L. The right side is at
most L/8+L/100+O(r log h)<L. Using the full height E in place
of the block height here would lose a factor r.

The resulting product of R_i(T)^c_i has log height at most

    B/32 + O(h^5 U D) + 2 U (h²+1) T/J < T/4

because all omitted vertices have z_v<T/J and the forests are
disjoint. Its absolute log is O(h³ U 2^(−T)), forcing equality
to one.

Take an index with nonzero coefficient. Among the rows removed
at T there is one with z_v≥Z. Ascend its chosen parents while
they are also removed, stopping at v in this forest. On each
odd parent edge log X_parent≥log X_child−D, since the incoming
payment lacks at most D bits. Hence log X_v≥Z−1−(h²+1)D.
At the coordinate v in R_i(T) the selected payment to v is
present, either from the retained parent or from the initial
Y_i, and the denominator X_v has been removed. In all other
layers the selected payment is absent, as is that denominator.
Thus in the signed product the contribution c_i log P(parent,v)
has magnitude ≥Z/2 for large h. All unused inputs at v and
all corrections together have total magnitude at most
U(D+2 log e)=o(Z). This contradicts equality and proves (8).

Integrating in log T over an interval of length ≫L/r, each row
covers length at most log J. There are at least 8r nonfast
blocks, with disjoint rows. Writing m_p for the number of
selected rows reached strictly below p, including all intermediate
rows in the group of p when proving (1), we obtain

    m_p (log h + rL/h) ≫_θ hL/r,
    m_p ≫_θ h² / [r (log h + r)]                                (9)

by L≥θh/2. Since m_p≤H+1 this proves (3) in the main range.

## Adding the costs without reuse

For (1) the m_p count only intermediate rows and are disjoint
over p∈S. Let B_p be the log product paid from p's group to
destinations outside S at the stopping points, including 2.
Then ∑ B_p=log O<H+1 and B_p≥1+m_p. Also

    h_p ≤ r + m_p + B_p + 1.                                    (10)

To see this take a chain starting at the binary part of e_p,
multiplying by each odd prime factor ℓ in turn. At exponent
g before a step, the quotient (p^(gℓ)+1)/(p^g+1) is odd and
exceeds ℓ, since p^g≥3 and ℓ≥3. Old prime factors account
for at most ℓ by lifting. Each step therefore introduces a
distinct odd prime. It is in S, is an intermediate child of p,
or is a direct output counted by B_p. This proves (10).

Write h=h_p. The terms with h²≤H sum to at most H because
each is ≤H/r. For any remaining term outside (4) whose r²
exceeds θh/100000, the term is O(h). If h≤2r it is in fact
at most 4. Otherwise (10) gives h=O(B_p). Bounded h also costs
O(B_p). All other terms are O(m_p) by (9). This proves (1).

## Scope

The argument leaves open large groups with many independent
payments, large outside supply, and exponents with bounded h.
It places no uniform upper bound on a. The proof uses the
valuation and short-relation ideas of LayerRank and LayerPatterns
and the positive expansion in LayerForest for the binary case.

## Independent large payments

In (3) the count can be replaced by a rank. Keep the original set
Q of destinations receiving two large payments and the same parent
choices. Put k=2^ν₂(e). Assign every odd q dividing p^e+1 the index
d=ord_q(p^k)/2, an odd divisor of e/k. Give each reached row the
index of its first chosen root. Form a matrix indexed by d and q∈Q.
In entry (d,q) sum the log weights of the following payments to q
having **individual** log size at least E^(1−δ) each.

* Include the direct payment from p at the index of its target.
* Include the payments from reached rows at their own index.

Take r=1+rank of this matrix over the reals. Then (3) still holds.
Indeed each quotient step merges precisely the indices d dividing
a_i/k and not a_(i−1)/k, since the quotient of exponents is odd.
The Q part of ν(R_i(0)) differs from the sum of those matrix rows
by at most 2 log e + O((h²+1)² E^(1−δ)) in sum norm under (4).
The first term covers moves and the second covers discarded
individual payments. This is O(h^4 D). Keep the coordinate p
itself and use these sums in place of the other coordinates in
(7). They lie in a space of dimension at most r with the inherited
sum norm, so the same volume argument works, with 5 in place of
4 in the norm bound. The total additional error is O(h^5 U D),
already allowed in both comparisons. The private coordinate remains
outside Q and p. The parent choices are made before the factors
are ordered and do not depend on the rank.

A nonzero minor yields a matching. Thus for H=O(h^(2−η)) we can
require order h^(η/2) different first indices and equally many
different destinations paired by actual large payments. Every
destination has a second large supplier by construction. The
second supplier need not lie in a different index.

## Where the matched paths must go

In the small-H regime above we can require the matched payments
to come at the ends of paths from p that are disjoint except at p.
Every edge on those paths, including the first one from p, has log
size at least E^(1−δ) for large h. For the matched entry follow
the chosen parents back to p. A supplier of an odd output has
log X at least the log size of that output if the supplier is
odd, since its successor is even. To absorb losses from missing
inputs along the path, construct the coordinate
set with threshold E^(1−δ/2) and the matrix with the larger threshold
E^(1−δ/4). The rank proof is unchanged on taking θ=δ/32, since
both the missing input bound and the discarded matrix entries
still fit in D. Thus the loss over the whole path is at most
|G|(H+|G| E^(1−δ/2))=o(E^(1−δ/4)). The matched destinations are
outside the chosen forests, and different indices have disjoint
forests. Each destination has a second input of size ≥E^(1−δ/2).

For odd p these paths are all contained in the strongly connected
component of p after keeping only edges within G of log size
at least E^(1−δ). Both incoming edges at each matched destination
lie in that component. Indeed after deletion the total log of
external input plus deleted edges is at most

    H + |G|² E^(1−δ) = o(E^(1−δ/2)).

For any component the input across its boundary from earlier
components is at most this budget. Process the components in
topological order as in [Feedback](Feedback.md). Each vertex
spends less on odd outputs than it receives, so the total weight
available cannot increase. Hence every surviving edge larger
than the budget stays within one component. This applies to
both inputs and all edges on the matched paths. Return paths
to p may overlap. This last assertion uses odd p because the
binary row need not lose odd weight.

## Checks

[Lean](BalancedLayers.lean) checks interlacing, removal of an
oversized factor, the private valuation inequality, first-term
dominance and the final algebra ([axiom report](BalancedLayers.log)).
[Finite controls](check_balanced_layers.py) verify cut cancellation
on the five known examples, quotient shifts and boundary valuations
on actual and synthetic forests, plus round-robin sums on artificial
log weights and both volume inequalities ([output](balanced_layers.log)). Synthetic stars impose
only local incoming constraints. The exceptional quotient
(2³+1)/(2+1)=3 introduces no new prime and is excluded explicitly
from the new-prime test, which (10) uses only at odd origins.
Neither the large-scale proof nor the rank consequence has been
fully formalised.

