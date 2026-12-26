# Following payments through a prescribed number of mergers

Let n be unitary perfect. Write X_q=q^e_q for its full powers, so
∏(X_q+1)=2n. A payment v→q has value q^ν_q(X_v+1)>1. Call an odd
prime split if it is paid by at least two distinct rows. Logs are
binary. Use the fixed-parameter [rational abc input](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L19-L26)
in the form

    (1−η) log z ≤ log rad(xyz) + O_η(1)      for coprime x+y=z

for each fixed 0<η<1/2 and positive integers. The linked OpenAI
statement was checked. Its proof has not been independently rebuilt
here. Everything through the exact equality lemma below is elementary.

**Elementary consequence.** With the size assumptions below, if the
sum of the exponents at the split destinations other than p is O(h), there
are linearly many paths through any fixed number of splits.
[The two-cutoff argument](#bounded-total-exponent-suffices-for-arbitrary-depth-without-abc)
proves this without any external arithmetic input.

## Result with the rational abc input

Fix an origin p and put e=e_p, E=e log p and h=Ω(oddpart(e)),
counting multiplicity. For p=2 let G be all rows and H the number
of odd prime factors of n without multiplicity. For p odd let G
be any set of odd rows containing p and H the log of the product
of inputs to G from outside, including 2.

Assume h→∞ and H≤Ch for fixed C. For **every** fixed k≥1, K≥2
and 0<δ<1, there are ≫_{C,k,K,δ} h directed simple paths in G
starting at p, pairwise disjoint except at p. They start in
different quotient layers of p^e+1. On every path

* Each edge has log payment at least E^(1−δ).
* The last vertex is split. Every split vertex after p has
  log prime base at least E^(1−δ), hence at least two incoming
  payments of this size in G.
* Either the path visits k split vertices after p, or it ends
  earlier at a split prime of exponent greater than K. Every
  split vertex strictly inside the path has exponent at most K.

For odd p these paths stay in the strongly connected component of p
even after deleting all edges of log size below E^(1−δ). Both
suppliers of every indicated split can be taken inside this component.

Consequently, if all but o(h) split primes have exponents ≤K for
some fixed K, there are linearly many disjoint paths through k
successive splits for each fixed k. If the number of distinct split vertices on
such simple paths stays bounded, then for **every** fixed K
there must be order h different large split primes of exponent
greater than K. The constant may depend on K. In the binary case
the first alternative with k=2 gives distinct odd suppliers paired
with distinct large split destinations.

This strengthens the path statement of [BalancedLayers](BalancedLayers.md)
in the sparse regime under the extra abc input. The first large
split need not be the last one reached. The proof extends the
one-stage fractional weights of [LayerRadicals](LayerRadicals.md)
to arbitrary overlaps and cycles among retained rows. No bound on
the exponents at single-supplier rows is needed.

## Retaining rows by reachability

By the cut and prefix calculation of [BalancedLayers](BalancedLayers.md#common-setup-and-height-check),
|G|≤H+1 and log E=O_C(h). For odd p all payments from G to its
complement together have log <H+1. Also log E≥h log 3.

Start with the exact power of two in e. Multiply by the h remaining
prime factors in decreasing order, with repetitions. Use the last
floor(εh) steps, with 0<ε<δ/4 fixed. At each step let g be the
previous exponent, ℓ the next odd prime and put

    A=gℓ log p,    F=(p^(gℓ)+1)/(p^g+1),    N=g(ℓ−1).

The A values increase at least threefold. Here A≥E^(1−ε),
ℓ=O_C(1) from the ordering and log e=O_C(h), and
log p=o(A) since g grows exponentially in h. Assign every odd
q-part of p^e+1 to the step when q first occurs, counting the
initial exponent separately. The factor 2 belongs to the initial
exponent. Write Y for the assigned product in the layer. By
lifting, each step moves at most one copy of ℓ to an earlier
index, so ∑ log ht(F/Y)≤2 log e over the chain. Here ht multiplies
reduced numerator and denominator.

In a layer start at p using only payments in Y, then follow all
payments in G except those to p. Retain the vertices reachable
on paths with **fewer than k** split vertices after p and no
split exponent greater than K, including the endpoint in both
tests. Denote the retained set by U. Cycles can be erased from
a path. Use all edges within U when cancelling, even if an edge
was not necessary for reachability.

Any one vertex occurs in at most K^(k−1) such sets U. Follow
a witnessing path backwards. A nonsplit vertex has just one
possible supplier, and at each split there are at most K choices.
Stop on reaching p, which determines the layer by the first
edge. A decision tree with at most k−1 branching choices on each
path has at most K^(k−1) leaves, even when some choices stop
early. Restrict to simple paths to ensure finiteness. Thus there
are ≫ h layers with |U|≤B for a constant B depending only on
the fixed parameters. Call these good.

## Fractional cancellation with cycles

For a good layer use on U the matrix and row vector

    W_vq=ν_q(X_v+1)/e_q,       b_q=ν_q(Y)/e_q.

All entries belong to a fixed finite set. At a nonsplit destination
they are zero or one, and at a split destination the denominator
is at most K. The column budgets are b+1ᵀW≤1ᵀ. With L_v=log X_v,

    (W L)_v ≤ log(X_v+1)−1 < L_v.

The factor 2 is always outside U. Thus W contracts in the maximum
norm weighted by L, and (I−W)⁻¹=∑_{j≥0} W^j exists and is
nonnegative. Put λ=b(I−W)⁻¹. Reachability gives λ_v>0, and
the column budgets give λ≤1ᵀ by iteration. Since only finitely
many matrices and vectors occur up to relabelling, all weights
have a common bounded positive integer denominator D. Set
c_v=Dλ_v. Then

    R=(F/p^N)^D ∏_{v∈U} (1+1/X_v)^c_v,
    c_q e_q = D ν_q(Y) + ∑_{v∈U} c_v ν_q(X_v+1).                (1)

Replacing F by Y in R thus cancels all primes in U exactly.

The log heights L_v are O_{B,K}(A). Along a simple witnessing
path the first payment has log ≤A+O(h), and each subsequent
payment is at most the preceding full power. A nonsplit vertex
receives its whole power and at a split vertex the ratio of
log full power to log incoming payment is at most K.

## Exact equality is impossible after any deletions

Keep any subset V of U in (1), leaving the weights and F/p^N
unchanged. For odd p this ratio cannot be one. If V is nonempty
it has positive binary valuation since F is odd. For either
origin an empty subset fails since F≡1 modulo p.

Suppose p=2 and equality holds infinitely often. All odd
payments from V must stay in V. Indeed any odd prime outside
V is absent from the denominator, and all the c_v are positive.
Use W' restricted to V, t_v=ν₂(X_v+1), z_v=log(X_v+1) and
y_v=2^(−z_v). Write x=2^(−g). Then

    ∏_{v∈V}(1−y_v)^(−c_v) = ((1+x)/(1+x^ℓ))^D.

Taking natural logs and using −ln(1−y)≥y gives

    ∑ c_v y_v < D x,      ∑ c_v y_v = D x + O_D(x²).            (2)

Each c_v is at least one, so y_v≤Dx. The second conclusion
follows by expansion using this bound and ℓ≥3. By closure z=t+W'L. Put β=(I−W')⁻¹ t. The inverse
exists by the same contraction and has uniformly bounded entries
and denominators by finiteness of the list of matrices. Thus
β_v∈Q⁻¹ℤ for one fixed integer Q≥1 since t is integral. Hence

    β−z = (I−W')⁻¹ W'(z−L) ≥ 0,       ‖β−z‖∞=O(x)

by z_v−L_v=−log(1−y_v). Thus

    ∑ c_v 2^(g−β_v) < D,       ∑ c_v 2^(g−β_v) → D.             (3)

This is impossible. After a subsequence fix the number of terms,
coefficients and common denominator of the exponents. Each
exponent is bounded above by (3), so after further subsequences
it is constant or tends to minus infinity. The constant terms
alone must already sum to D. All remaining terms are positive,
contradicting strict inequality. This argument also covers
cycles, where direct substitution along a tree would fail.

## The radical on leaving a layer

Let Q consist of the destinations in G outside U and different
from p of payments from Y or the retained rows. Every such
destination is split. If it were not, a witnessing path would
extend by that edge without increasing the split count. For a
direct edge from p the same argument starts the path. Write
l_q=log q. Then on every sufficiently large good layer

    ∑_{q∈Q} l_q ≫ A,        l_q ≤ C₁ A for every q∈Q.            (4)

The upper bound follows from the path height bound. Suppose
the lower bound fails along a sequence. After passage to a
subsequence, fix the number of retained vertices and take
limits of L_v/A. Delete vertices with zero limit from R, leaving
R'=u/v in lowest terms. This changes log height by at most o(A)
in the sense that log ht(R'/R)=o(A). By (1), the log radical
of R is bounded by the sum in (4), log p, the log cost of the
corrections and the log of outputs leaving G, allowing bounded
multipliers. All are o(A), so log rad(uv)=o(A). Moreover

    log max(u,v)=O(A),      0<|R'−1|≤2^(−b A)

for some fixed b>0 along the subsequence. Indeed the remaining
rows have positive limiting relative heights, g log p=A/ℓ
is comparable to A, and the previous section excludes equality.

This is the only use of abc. Put M=max(u,v). Apply the stated
input to the smaller integer plus |u−v| equalling M. It gives

    (1−η) log M ≤ o(A) + log M − b A + O_η(1),

impossible for sufficiently small fixed η, proving (4).

## Extracting paths and controlling overlaps

For a fixed q the sum of l_q/A over layers with l_q<τA is at
most 3τ/2 by geometric spacing. Since |G|=O(h), choose a small
fixed τ>0 in terms of (4). Then ≫ h good layers admit q∈Q
with τA≤l_q≤C₁A. Any q can be chosen only a bounded number
of times. Retain ≫h layers with distinct chosen endpoints.

For each use an edge witnessing membership in Q, preceded by
a simple witnessing path to its supplier if needed. Since q
is outside U it has not yet been visited. The path has at most
B+1 vertices after p. It must either reach its kth split at q
or hit an exponent greater than K there, since otherwise q
would have been retained. Following the edge sizes backwards,
each preceding log payment is at least the following one
divided by K. At an unsplit vertex there is no division loss.
Hence every log payment is at least τA/K^B, and the internal
split bases have log at least τA/K^(B+1). For sufficiently
large h all these exceed E^(1−δ/2). At odd p the outside
input bound H excludes any outside supplier at these primes.
For binary p the whole system was included from the start.

Each vertex other than p is internal to at most K^(k−1) of
the paths and is terminal at most once. Greedy selection loses
a factor at most 1+(B+1)K^(k−1). This proves the claimed
disjointness, allowing the unselected paths to overlap and
allowing a terminal prime to be internal elsewhere.

For odd p, delete edges of log size below E^(1−δ) in G.
The total log external input plus deleted weight is at most

    H+|G|² E^(1−δ) = o(E^(1−δ/2)).

By the component argument of [Feedback](Feedback.md#inventory-and-deletion),
this bounds every payment from one remaining strongly connected
component to another. Indeed each odd row sends strictly less
log weight to odd targets than it receives. Processing components
in topological order cannot increase the available budget.
Thus all selected edges and both large incoming edges at each
split stay in the same component as p. This does not require
the paths back to p to be disjoint.

## An elementary version for limited reuse

The same path conclusion holds **without abc** if every individual
payment from G to a split q∈G other than p has bounded multiplicity.
The number of suppliers and the total exponent at q may grow.
Bounded individual multiplicity makes (5) below immediate.

Here is a more general sufficient condition. For each such q let
j_q be the largest multiplicity from G, taken as 1 if there is
no input from G, and s_q the number of its suppliers in G. Suppose

    lim_{M→∞} limsup_{h→∞}
        (1/h) ∑_{q : j_q>M} min(s_q, 1+log j_q) = 0.             (5)

All limits are along the given family and the sum is restricted
to these split destinations. For instance (5) holds if the sum
of their exponents is O(h), since log t/t tends to zero.

For a good layer let P_iq be the sum of log payments from Y and
rows of U to q∈Q, without weights. Instead of the radical claim
in (4) we have the elementary bound

    ∑_{q∈Q} P_iq ≫ A.                                            (6)

Indeed suppose the left side is o(A). In (1) all log valuations
away from p have total absolute value o(A), since the weights are
bounded, the remaining outputs leave G and the corrections cost
O(h). Here the binary output is paid to p itself for p=2.
As |log R|=O(1) from the bounded number of abundance factors,
the signed log valuation at p also has absolute value o(A).
Delete the rows with limiting relative height zero as before.
The resulting ratio of log height o(A) cannot differ from one
by a positive amount at most 2^(−bA), by the integer gap.
This contradicts the exact equality lemma.

For q∈Q we have P_iq≤(B+1)j_q l_q and P_iq≤C₂ A for a
fixed C₂. Each supplier can contribute at most K^(k−1) times
to one destination across layers, including the direct case
where it contributes only once. Consequently

    ∑_{i:q∈Q} P_iq/A ≪ min(s_q, 1+log j_q).

For the second bound use l_q≤C₁ A and geometric spacing to count
the O(1+log j_q) indices up to A=j_q l_q, then sum the geometric
tail above that point. By (5) large j_q can account for an
arbitrarily small fixed fraction of the normalised total in (6).
For the remaining j_q≤M the portion with l_q<τA is O(Mτ h)
in total by the same geometric summation as before. First fix M,
then a sufficiently small τ. This again leaves ≫ h layers with
a target of log base at least τA, proving the path assertion.

In particular the conclusion for k successive splits when
**all** split exponents other than the origin are bounded
is elementary. More generally, if there are no linearly many
paths through k successive large splits, then for every fixed K
the abc argument forces linearly many large split exponents >K.
The elementary argument gives the same conclusion under (5).

## Bounded total exponent suffices for arbitrary depth, without abc

Here and below sums over q are over the split destinations in G
other than p. Keep h→∞ and H≤Ch. Suppose

    ∑ e_q ≤ C' h.                                                 (7)

Then for every fixed k and δ as before, **without abc**, there
are ≫ h paths disjoint except at p, each visiting k distinct
split primes after p. They satisfy all the size and component
conclusions above. Moreover all k split primes on each path,
including the last, can be required to have exponents bounded
by a constant depending only on C,C',k,δ.

In particular under these assumptions with p=2, for k=2 the
odd-supplier matching has size ≫h. The extra assumption (7)
does not constrain any nonsplit exponent. It allows individual
split exponents as large as order h, with no bound on which
ones grow. One cannot deduce this by just fixing a large K in
the first result, since the path-count constant there depends on K.

### Two separate truncations

Fix C,C',k,δ and consider the entire class of systems satisfying
the assumptions. At cutoff M count only paths satisfying all
the conclusions with all k split exponents ≤M. Suppose there
is no universal cutoff and positive lower coefficient. Then by
diagonal selection across this class one can take h→∞ with
the maximum disjoint path count divided by h tending to zero
for **every fixed final exponent cutoff**.
Indeed at stage j take the cutoff j and request a ratio below
1/j with h larger than before. Pass to a subsequence so that
for every integer t≥2 the following limit exists,

    b_t = lim (1/h) ∑_{e_q=t} s_q.

Since s_q≤e_q, every finite partial sum is ≤C', hence ∑ b_t≤C'.
We make no assumption that the tail of the original sums of s_q
is uniformly small. A single prime might receive order h inputs.

Use the same last floor(εh) layers. Choose fixed nondecreasing
integers K₁,…,K_k successively, starting with K₀=2, such that

    K_(j−1)^(j−1) ∑_{t>K_j} b_t < ε/(16k)      for 1≤j≤k.

Permit the jth split on a retained path to have exponent at most
K_j, still retaining only paths with fewer than k splits.
All previous overlap and size bounds hold with K=K_k.
Choose B so that at most εh/8 layers have more than B retained
rows. Obtain the uniform positive constant c in (6) for the
remaining layers, using exactly its elementary proof.

Now take **any fixed M≥K_k**. Discard a layer if for any j≤k
one can reach a jth split of exponent in (K_j,M] respecting
all earlier cutoffs. The number discarded is at most

    ∑_{j=1}^k K_(j−1)^(j−1) ∑_{K_j<e_q≤M} s_q.

Indeed the last edge to q has at most s_q choices, then follow
the path backwards through at most j−1 earlier splits. When
the last edge is direct from p it determines one layer. Divide
by h and pass to the limit for this fixed M. The limsup is at
most ε/16, so eventually at most εh/8 layers are lost. Crucially
neither B nor c depends on M.

For q with e_q>M the normalised mass in (6) across good layers
is at most a constant times 1+log e_q, by the geometric estimate
above. Thus the total for these destinations is at most

    O_{B,K,C,k,δ}(C' h log(2M)/M).

Fix M large enough to put this below c εh/8. Having fixed M,
use the preceding discard bound. At least εh/2 layers are still
present for large h. Among the remaining targets with e_q≤M,
the portion with l_q<τ A costs O_{B,K,C,k,δ}(M τ h), so choose
τ to make this less than c εh/8 as well. The per-layer upper
bound ∑ P_iq=O_{B,K}(A) follows by adding the B row heights
and the assigned product. Therefore order h layers have a
frontier target with e_q≤M and l_q≥τ A.

Follow a witnessing path to such a target. If its split position
is j, its exponent is ≤K_j by the discard rule. It cannot be
earlier than k, since it would have been retained. This proves
exactly k split visits, all of exponent ≤K_k. The earlier greedy
selection and size argument give the required disjoint paths,
contradicting the subsequence. The intermediate K_j can depend
on the diagonal limit. A contradiction at any one fixed K_k
on that subsequence establishes the uniform existence claim,
without giving numerical constants. In applying the position cutoffs
one always uses a witnessing path respecting all earlier bounds.
Define reachability with the position cutoffs using only simple
paths from the outset. Extending to a vertex outside U never
repeats a vertex. The full internal matrix is still used in (1).

### A version allowing very large exponents

With the stated abc input the same arbitrary-depth conclusion
follows from the two weaker requirements

    ∑ s_q = O(h),     lim_{M→∞} limsup_{h→∞} #{q : e_q>M}/h = 0.

The first gives the summable b_t. Use (4) in place of (6)
and sum the distinct log base contributions l_q/A across layers
for each large-exponent q, bounded by 3C₁/2 independently of e_q.
The second condition therefore makes the last discarded mass
arbitrarily small. The remaining selection is identical. In
particular, under this input a bounded number of suppliers per
split prime and any bounded positive moment of its exponent
averaged over h suffice.

## Verification and limits

[Lean](WeightedMergers.lean) checks nine local identities and
inequalities including fractional cancellation, the unit interval
bound, the strict approximation, the integer gap and the residual
mass calculation ([axioms](WeightedMergers.log)).
[Exact tests](check_weighted_mergers.py) include initial and later
layers of the five known examples, rational inverses on cyclic
graphs, all nonempty closed odd subsets and overlap checks.
The separate abstract graphs test the position cutoffs and reverse
counts only. They are not proposed unitary perfect numbers.
The [results](weighted_mergers.log) do not certify the asymptotic
proof, which remains a written argument.

The bound H=O(h) is restrictive. Even in this range the number
of paths is linear for each fixed depth, with a constant that
may shrink with the depth. Their paths of return in the odd
case may share vertices. Nothing here rules out a system with
unbounded depth, a large outside budget or bounded h.
