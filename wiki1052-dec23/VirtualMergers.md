# Following the power of two in a shared exponent

## What changes

Use the notation and layer construction of [WeightedMergers](WeightedMergers.md).
Thus n is unitary perfect, X_v=v^e_v, and a split prime is an odd
prime receiving factors from two or more distinct rows X_v+1.
At the origin p put E=e_p log₂ p and h=Ω(oddpart(e_p)), with multiplicity.
For p=2 use all rows G and H=ω(n)−1. For odd p take any set G of odd
rows containing p, with H the binary log of its incoming product
from outside. Assume h→∞ and H≤Ch.

For every split v in G other than p choose a divisor d_v of e_v
with e_v/d_v odd. In particular one may take **just the power of two**
in e_v. For all other v in G take d_v=e_v. Write

    Z_v=v^d_v,      a_vq=ν_q(Z_v+1).

The payment q^a_vq divides the genuine payment, by odd divisibility.
For split q in G other than p define s_q to be the number of v in G
with a_vq>0, and j_q=max(1,max_{v∈G} a_vq). Split status always
refers to the original system, even when s_q is zero or one.
All sums over split primes below omit p.

Suppose

    ∑ s_q = O(h),      lim_{M→∞} limsup_{h→∞} #{q : d_q>M}/h = 0.      (1)

Using the [fixed-parameter rational abc input](WeightedMergers.md)
we obtain, for each fixed k≥1 and 0<δ<1, at least c h simple
paths in G starting at p, disjoint except at p, from different layers,
each visiting **k distinct split primes** after p and ending at the kth.
Here c>0 can depend on the family, k and δ. Every edge has
log₂(q^a_vq)≥E^(1−δ). At each of the k splits, log₂ q≥E^(1−δ)
and both d_q and s_q are bounded by a fixed constant. The conclusion
about two actual suppliers and strong components for odd p in
WeightedMergers holds for the original graph.

There is also an elementary proof under (1) and the additional condition

    lim_{M→∞} limsup_{h→∞} h⁻¹ ∑_{q : j_q>M} min(s_q,1+log₂ j_q) = 0.   (2)

In particular this holds if individual multiplicities in the chosen
payments to split primes are bounded. Neither version puts a bound
on the omitted odd quotients. For instance, for e_v=12 we can use
v⁴+1. If all shared exponents are odd we can use v+1 at every such
row except p. The conditions on the chosen inputs still matter.

## Keeping the layers small

Write log for log₂. In the last floor(εh) steps of the decreasing
factor construction, with 0<ε<δ/4, use the same symbols as before,

    A=gℓ log p,    F=(p^(gℓ)+1)/(p^g+1),    N=g(ℓ−1).

The odd prime ℓ is bounded, A≥E^(1−ε) grows at least threefold
between steps, and the product Y of odd prime powers assigned by
first occurrence satisfies log ht(F/Y)=O(h). Here ht multiplies
the reduced numerator and denominator. Also log p=o(A).
The [prefix estimate](BalancedLayers.md#common-setup-and-height-check)
gives |G|≤H+1 and log e_v=O_C(h) for every row in G.

Use positive edges a_vq, starting with Y at p. Exclude returns to p.
Retain the set U reachable by simple paths with fewer than k splits,
requiring t_q=max(2,s_q,d_q)≤K_j at the jth split for fixed
nondecreasing cutoffs K₁,…,K_k. Write K=K_k. Let Q be the destinations
in G outside U and distinct from p reached directly from Y or a row
of U. Each is split by extension of a witnessing path.
The reverse count gives at most K^(k−1) memberships in U for any
one vertex. For a fixed sufficiently large B we can therefore keep
all but εh/8 layers with |U|≤B. Call these good.

On good layers L_v=log Z_v=O_{B,K,C}(A) for v∈U. Indeed along a
path the first log payment is at most A+O(h), and at a retained
split the next log power is at most K times the incoming log payment.
At a nonsplit q reached from v the original payment is its whole
power. For q odd, lifting gives

    (e_q−a_vq) log q = ν_q(e_v/d_v) log q ≤ log e_v = O_C(h).         (3)

The direct payment from Y to a nonsplit has no loss. Subsequent
odd log payments are at most the preceding L_v. The path length
is bounded, so the estimate follows. In particular log q≤C₁ A
for q in Q or U.

## A lower bound on the boundary using abc

On every sufficiently large good layer we claim

    ∑_{q∈Q} log q ≫ A.                                                 (4)

Otherwise pass to a subsequence on which the sum is o(A), the size
of U is fixed and each (log q)/A in U has a limit. Keep only the
vertices V reachable from Y within U through vertices with **positive
limiting relative log base**, including the vertex itself. Every
destination in U outside V directly reached from Y or V has log
base o(A), even if its full power is large. All d_v in V are bounded
since L_v=O(A). On V put

    W_vq=a_vq/d_q,      b_q=ν_q(Y)/d_q.

Entries range over a finite set along this subsequence by the height
bound and the positive lower bounds on relative log bases. Since
W L<L by the missing factor 2 in each odd row, the inverse of I−W
is nonnegative. Let c=D b(I−W)⁻¹ with D a common positive integer
denominator. All c_v are positive by reachability and bounded by
finiteness. They can exceed D. There is no column budget for Z.

In lowest terms form

    R=u/w=(F/p^N)^D ∏_{v∈V}(1+1/Z_v)^c_v.                             (5)

Replacing F with Y cancels V exactly. The weights have been computed
on V from scratch. An omitted nonsplit q might have L_q comparable
to A, so deleting its abundance factor from a previously weighted
product could change the height by order A. Here its outgoing
factor Z_q+1 never enters (5). Any uncancelled incoming power of q
contributes just log q=o(A) to the log radical. A larger base reached
only via omitted vertices is absent unless it receives another
direct input from V or Y, which would itself give reachability.
Hence log rad(uw)=o(A) by
the supposition on Q, the omitted small bases, the O(h) correction,
log p=o(A), and the outside output bound H+1 for odd p.
Moreover log max(u,w)=O(A) and |R−1|≤2^(−b₀A) for some b₀>0.

The [exact equality argument](WeightedMergers.md#exact-equality-is-impossible-after-any-deletions)
applies verbatim to (5). For odd p use parity, and for empty V use
F≡1 modulo p. For p=2 equality forces all odd factors of every
Z_v+1 to stay in V. Thus z_v=log(Z_v+1) satisfies z=t+WL with
t_v=ν₂(Z_v+1). The same bounded rational inverse gives the fixed
grid for (I−W)⁻¹t. The strict approximation from below in that
argument needs only bounded positive integer weights and D.
Consequently equality cannot persist. Applying fixed-parameter abc
to the smaller of u,w plus their positive difference gives, for
arbitrarily small fixed η>0,

    b₀A ≤ η log max(u,w) + o(A) + O_η(1),

a contradiction. This proves (4).

## Elementary alternative

For a good layer i and split q in G other than p define

    P_iq = (ν_q(Y) + ∑_{v∈U} a_vq) log q.

Include q in U as well as Q. We first prove (4) on all but at
most another εh/8 good layers under (2), allowing the constant
in (4) to depend on this deletion allowance.

Over good layers ∑_i P_iq/A_i ≪ min(s_q,1+log j_q). Indeed a
supplier occurs at most K^(k−1) times for this q, including the
direct case where it occurs only once, and P_iq=O(A_i). For the
other bound use A_i≥(log q)/C₁ whenever P_iq>0, then the geometric
tail above A_i=j_q log q with P_iq≤(B+1)j_q log q.

If the claimed deletion statement fails, take a sequence with
at least εh/8 good layers having ∑_{q∈Q} log q=o(A_i) uniformly.
By (2) choose fixed increasing M_r→∞ so that for each r≥1,
eventually fewer than εh/2^(r+5) good layers have

    ∑_{q : j_q>M_r} P_iq/A_i > 1/r.

This follows by summing first over layers and applying Markov's
inequality. Pass to the diagonal with the first m bounds valid
at stage m. Choose one of the indicated small-boundary layers
avoiding all m exceptional sets. Along these layers we have

    ∑_{q∈Q} P_iq=o(A),    P_iq=o(A) if q∈U is split and log q=o(A).   (6)

Indeed for j_q≤M_r use (B+1)M_r log q, then let r tend to infinity.

This time keep V consisting of all vertices in U with positive
limiting L_v/A, after fixing |U| and taking limits. The height
propagation above shows that each witnessing path to V stays in V
after leaving p. Every omitted nonsplit in U receives at most
L_q=o(A) and every omitted split receives o(A) by (6).
A split in V has log q comparable to A, since d_q≤K.

### Rounding the nonsplit columns

Use W,b from above on V, except that at a nonsplit q replace its
unique positive entry in the augmented column (b_q,W_·q) by 1.
It exists by the witnessing path. This adds at most O(h) bits
per column by (3). All entries now range over a finite set even
if the nonsplit d_q are unbounded. Fix W,b on a subsequence.
Writing l=lim L/A on V, we have l>0 and Wl≤l by the row bounds
with O(h) errors.

In fact the spectral radius is strictly below one when V is
nonempty. Otherwise it is one by the weighted maximum norm.
There is then a nonzero nonnegative integer row vector f with
fW=f. Indeed Perron–Frobenius gives a nonnegative vector, and
on its positive support the rational nullspace has a rational
point with those same strict signs by density. Clear denominators.
Consider

    T=∏_{v∈V}(1+1/Z_v)^f_v.

All valuations within V cancel up to losses costing O(h) bits
by (3) and fW=f. Outside V there are only numerator factors.
Since log T=O(1), the total outside cost is also O(h). Hence
log ht(T)=O(h), whereas 0<T−1≤2^(−b₁A) for some b₁>0.
The integer gap contradicts h=o(A). This excludes singularity
without assuming a contraction for the rounded matrix in advance.

Now form (5) with c=D b(I−W)⁻¹ for this rounded system.
All valuations away from p have total absolute log cost o(A)
by (3), (6), the estimates for omitted rows, the outside output
bound and the F/Y correction. The log cost at p is likewise o(A)
since log R=O(1). The integer gap therefore forces R=1 eventually.

If rounding changed any positive entry, its nonsplit destination
q has a supplier in V, since a direct payment loses nothing.
Neither Y nor F is divisible by q, by uniqueness of the original
supplier and F dividing p^e_p+1. The q-valuation of R is then
strictly negative, equal to minus the loss times the supplier's
positive weight. If no entry changed, the exact equality argument
for (5) applies with the genuine matrix on V, whose entries are
now fixed. Both cases are impossible, proving the deletion statement.

## Extracting k visits

For clarity, the two cutoffs of WeightedMergers now operate on t_q.
Suppose the conclusion fails. Take a sequence with disjoint path
count o(h) for every fixed upper bound on t_q along the k splits,
by diagonal selection. Pass to limits b_t=lim h⁻¹∑_{t_q=t}s_q
for each t≥2. By (1), ∑ b_t is finite. Choose K₀=2 and fixed
nondecreasing K_j successively with

    K_(j−1)^(j−1) ∑_{t>K_j} b_t < ε/(16k).

Choose B and the good layers as above and use (4), with its
additional deletions in the elementary case. For any fixed M≥K_k
discard layers admitting a jth split with K_j<t_q≤M after respecting
all earlier cutoffs. The number discarded is at most

    ∑_{j=1}^k K_(j−1)^(j−1) ∑_{K_j<t_q≤M} s_q,

by following each possible supplier backwards. For each fixed M
this is eventually ≤εh/8. At least εh/2 layers remain. The constant
in (4) was chosen independently of M.

Each q contributes at most 3C₁/2 to ∑_{i:q∈Q_i}(log q)/A_i by
geometric spacing. By (1) the count of t_q>M divided by h has
arbitrarily small limsup for large fixed M, since the count with
s_q>M is O(h/M). Thus for a suitable such M the total normalised
contribution of these q is less than a quarter of the lower bound
summed over the remaining layers. Terms with log q<τ A_i similarly
cost ≤3τ|G|/2, so take τ small. The per-layer sum in (4) is O(A)
by the height bounds. Hence order h layers have a q∈Q with
t_q≤M and log q≥τ A.

Append this last edge to a witnessing path. Its position j satisfies
t_q≤K_j by the discard rule and j=k since otherwise q would have
been retained. Each chosen endpoint occurs on only boundedly many
layers by spacing. Greedy selection now gives order h disjoint
paths except at p by the reverse membership bound and bounded length.
Going backwards through at most B intermediate rows costs at worst
a fixed factor K per row and O(h) bits by (3), so all chosen payments
and split log bases exceed E^(1−δ/2) for large h. The original
component and supplier conclusion follows by the same cut argument
as in [WeightedMergers](WeightedMergers.md#extracting-paths-and-controlling-overlaps).

## Scope

The proof allows arbitrarily large odd quotients at shared primes
while bounding the chosen inputs. The hypotheses do not follow
from the product equation here. Even when they hold, the lower
coefficient can depend on k. The existence of these paths gives
no contradiction to unbounded n. The cases of bounded h or large
H/h also remain outside the result.

[Six local Lean checks](VirtualMergers.lean) cover divisibility,
lost bits, weighted residuals, strict loss, outside cost and the
integer gap ([axioms](VirtualMergers.log)). The [finite checks](check_virtual_mergers.py)
include 5,610 lifting cases with 554 strict losses, an artificial
rounded two-cycle and a weight exceeding one ([results](virtual_mergers.log)).
None of the five unitary perfect examples tested has a shared exponent
that can be shortened, so they do not exercise that part of the proof.
The asymptotic argument is a written proof only.

For the binary case, if H≤Ch and the proof gives c_k h disjoint
paths of depth k, then k c_k h≤H by counting just their split
vertices. A lower bound with k c_k>C for even one k would exclude
that family. The present selection gives no such control of c_k.
