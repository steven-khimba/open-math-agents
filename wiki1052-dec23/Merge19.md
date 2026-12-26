# A branching cost for the full height of high exponents

Use the conditional field and height inputs of [Mixed9](Mixed9.md)
and [ReturnCut18](ReturnCut18.md). Write a=ν₂(n)→∞, H_u=log₂ X_u
for X_u=u^e_u exactly dividing the unitary perfect n, and assume
H=Σ_{odd u} H_u=O(a). Set M_uv=ν_v(X_u+1) log₂ v for odd u,v.
Write D_K for the weight of all odd payments after deleting each
supplier's K largest odd payments, with K fixed.

I obtain the proposed bound

    lim_{J→∞} limsup_{a→∞} (Σ_{odd u: e_u≥J} H_u − D_K)/a ≤ 0.      (1)

This counts **the whole input of every high exponent**, including
arbitrarily many payments of just one copy apiece. It replaces
the high-multiplicity charge in ReturnCut18 when used alone.
One cannot directly add the eligible binary seed weight to (1).

## Two independent paths cannot meet at positive rate

Fix a depth bound L, height ratio bound B and exponent bound E.
Consider two paths of odd prime bases leading to the same prime
v→∞. Each path has length from one to L, with at most B log₂ v
full height at every vertex before v. The two starting exponents
tend to infinity. Every strictly intermediate exponent is at
most E. Then the starting bases must coincide eventually.

Indeed suppose they differ on a violating sequence. Use scale
log₂ v. Each intermediate base has positive rate by working
backwards, since each payment includes at least one copy and
the intermediate exponents are bounded. Both starting powers
have positive rate but negligible base rate, hence are disjoint
sources in the initial field F₀=k(U). They are algebraically
independent over k by the torus input. Use Mixed9 on the finite
union of the paths. The endpoint need not send a payment and
can be omitted from the list of rows if not already present.
The total internal and external radical rates are bounded by
the size bounds and fixed length.

Every shift on a path still in F₀ is a polynomial on a
subdivision of its starting power with small coefficients and
nonzero constant term, by [Sources17](Sources17.md). Marks of
the two source lines cannot share positive-rate primes by the
marked product on independent lines. After an exit, every shift
is a polynomial with nonzero constant on the current fresh
line Y∈P_j of Mixed9. The next step either stays on that line
or starts a fresh line one level higher, by (3) there. Marks
on different fresh lines cannot share a positive-rate prime,
and neither can a fresh mark and an initial-field shift,
by the old-support and distinct-line conclusions in Mixed9.
Here one factors polynomials and uses each reduced factor.
If both paths use the same fresh line before the endpoint,
they both passed through its initial prime Y earlier. Shorten
both paths to that common prime. Repeating this finite descent
gives the contradiction.

**Uniform count with no intermediate exponent bound.** Retain
at most K edges at each vertex. For a terminal prime v, consider
all last suppliers on retained paths to v of lengths 1 through L
starting at vertices of exponent at least J, with each full
height before v at most B log₂ v. For J sufficiently large
their number is at most

    N = 1+K+⋯+K^(L−1).

Otherwise take N+1 paths with distinct last suppliers along
J→∞. Necessarily log₂ v→∞ by the first height test. Use the
common scale log₂ v, extract fixed lengths and limits for the
finitely many heights and base logs. On each path restart at
its last base before v of zero log rate, which exists by the
starting exponent. Its power has positive rate by the next
edge. Every intervening exponent on these finitely many
suffixes is bounded. The two-path result forces all restarts
to be the same vertex. From there at most N suppliers are
reachable in at most L−1 retained steps, a contradiction.

## Localising the whole charge at one cut

The vertex expansion idea is shared with the independent
[return audit](Audit19.md). Fix K,L and a number 0<ε<1.
Call an edge heavy when M_uv≥εH_u. Set W={u:e_u≥J} and
let U_t consist of the vertices reachable from W by at most
t heavy odd edges, including W. These paths have at most
floor(1/ε) choices per step, and H_v≥εH_u on every step.

Two losses vanish as J→∞, uniformly for t<L:

* The total payment to two from U_t is o(H) in the sense
  that its ratio to H tends to zero. At an endpoint z of
  such a path, all previous heights are ≤ε^(−L) H_z and
  H_z→∞ uniformly. Use the local observation of ReturnCut18
  at scale H_z with the prime 2. There is a last zero-rate
  base because the starting exponent tends to infinity.
  No binary origin is needed. This bounds the supremum of
  the ratio ν₂(X_z+1)/H_z by o(1).
* The total of heavy edges from U_t into W is o(H). For
  such u→v one has H_u≤B₀ log₂ v with B₀ depending only on
  ε,L once J is sufficiently large. Otherwise H_u→∞ and
  log₂ v=o(H_u) along a violating sequence. Use the same
  local observation at u with moving prime v, contradicting
  heaviness. Consequently all preceding full heights are
  bounded by ε^(−L)B₀ log₂ v. The uniform count with outdegree
  floor(1/ε) and length L now bounds the number of these
  suppliers at each v by N. Their payments sum to at most
  NB₀ Σ_{v∈W} log₂ v ≤ NB₀ H/J.

Choose t<L for which the layer U_{t+1} minus U_t has total
height at most H/L by disjointness. Write U=U_t and τ_u for
ν₂(X_u+1)−log₂(1+1/X_u). Conservation gives

    H(W) ≤ input from 2 and from outside U into U
             + payments from U into W
         = Σ_{u∈U} τ_u + payments from U to outside U
             + payments from U into W.

Here H(S)=Σ_{u∈S} H_u. Heavy edges leaving U land in the
chosen next layer and cost at most H/L. Heavy edges back
into W and the τ term are negligible by the two observations.
The two remaining sets of light edges are disjoint. Removing
up to K of them per supplier costs at most KεH. Hence

    H(W) ≤ Σ_{u∈U, v∈W or v∉U, light, not removed} M_uv
                + (1/L + Kε + o_{J→∞}(1)) H.                     (2)

This proves (1) by taking J large, then ε small and L large.
In fact the only use of H=O(a) was to express the error on
the scale a. **Without any size or radical bound** we obtain

    lim_{J→∞} limsup_{a→∞} (H(W) − D_K)/H ≤ 0.                    (3)

The argument requires geometric estimates only on finite paths
at their own scale, which is what makes this normalisation possible.
It does not bound the contribution of the light edges themselves.

## The largest binary factors are additive

In (3) one may add to H(W) the total input from 2 at seeds
with log₂ p ≥ δH for any fixed δ>0. Indeed include those seeds
as additional starting vertices. They are outside W once J>1/δ.
Their own order parameters are ≤a≤H, the latter by the odd
column sums. At any endpoint of a heavy path from such a seed
the log height is at least ε^L δH. The binary return is o(1)
relative to this height, by the stopping argument of ReturnCut18.
A heavy edge into W at the end of such a path is impossible
for sufficiently large J and a: the final recipient v has
log₂ v≤H/J, so the local observation of ReturnCut18 contradicts
the positive fraction paid. In the cut argument the binary
injections at the added vertices were previously unused on
the left, proving the improvement.

For H=O(a) one can equivalently use log₂ p≥δa. Thus, writing
H/a→h finite, with S the sum of positive log rates of seed
bases and T the limiting odd full height at exponents escaping
to infinity in units of a (take the cutoff after the sequence
limit),

    S + T ≤ lim_{K→∞} liminf D_K/a ≤ h−1.

Pass to common subsequences for the finite cutoffs in defining
S and T. The binary repetition is negligible by abc. Retaining
K arbitrary odd edges per supplier leaves at least this much
weight in the remainder. For the first inequality, first apply
the fixed δ version to the liminf, then decrease δ through
continuity cutoffs. The upper bound follows from total odd
edge weight H−log₂(2^a+1).

## The local merger bound does not require bounded branching

In the uniform count above one can even retain **all** edges,
replacing N by an unspecified constant depending only on B,L.
Suppose the number of distinct last suppliers tends to infinity
as J→∞. Keep paths of one fixed length still giving a diverging
number of distinct last suppliers. Again v→∞.

For the last suppliers u, log₂ v ≤ H_u ≤ B log₂ v. Except for
at most one, their exponents must be uniformly bounded: if
the second largest diverges on a subsequence, apply the
two-path lemma to the two final single edges. Discard that
one and work backwards. In detail, suppose we have a diverging
number of distinct vertices y at one position, each with a
chosen suffix to v on which the exponents before v are bounded
by E. Each log₂ y is at least c log₂ v for a fixed c>0 by
iterating the height bound backwards along that suffix.
The chosen preceding vertices x are still unbounded in
number since each has H_x≤B log₂ v and can supply at most
(B+1)/c distinct such y. Keep one suffix per x. Again at
most one x can have unbounded exponent, by applying the
two-path lemma to the two largest exponents with these
bounded-interior suffixes. Discard the largest and repeat
with an enlarged fixed E. Reaching the starting position
contradicts the diverging starting exponent threshold.
All comparisons can equivalently be made along one ultrafilter.

## Where the branching has to occur

Fix C≥1 and η>0. For sufficiently large J and a there is
a set U containing W such that, up to ηH, all of H(W) is
paid by the sum of the following two disjoint edge sets:

* u∈U, v outside U, H_u>C H_v;
* u∈U, v∈W, H_u>C log₂ v.

One may additionally insist on excluding the K largest
payments per supplier and imposing an upper bound on edge
multiplicities depending on the tolerance. The second set
allows many suppliers individually much larger in log than
the target base, even when the target full power is large.

To prove this choose L large and A≥C large, and form the same
layers but now along **every** edge with H_u≤A H_v. Again
choose a layer costing at most H/L. The sink argument only
used this height comparison and still works. For returns from
U into W with H_u≤A log₂ v, every preceding height is at most
A^L log₂ v. The unrestricted uniform count bounds the number
of such suppliers by a fixed constant. Their combined payment
over v∈W is O_{A,L}(H/J). Conservation gives the asserted two
sets, initially with A in place of C.

The aggregate small-support estimate of [Audit19](Audit19.md),
equation (3), applies at every u in U by the last zero-rate
restart. Hence for sufficiently large fixed M and J, payments
of multiplicity ≥M use at most ηH/4 in total: otherwise take
a sequence of individual violating suppliers as M,J→∞. The
recipient primes in that row have combined log ≤(H_u+1)/M
and H_u→∞ for fixed A,L. This contradicts the small-support
estimate. To exclude the K largest payments without a circular
choice of A and M, first delete edges of weight at least εH_u
with εK<η/4. None leave U across the selected frontier except
those already paid by H/L when A≥1/ε. Into W these edges have
H_u≤B₀ log₂ v by the local observation, for fixed A,L,ε.
Apply the unrestricted count once more with bound A^L B₀.
The remaining selected K cost at most εKH. This proves the
claim after allocating the remaining error to H/L and taking
J and a sufficiently large.

[Finite tests](check_merge19.py) and [output](merge19.log)
verify the cut bookkeeping for 7,000 cases on the five known
examples. They retain the actual heavy internal payments as
an error term. They do not test the asymptotic merger proof
or the conjectural geometric inputs.

## If full height dominates the radical, almost all edges survive pruning at both ends

Suppose N=log₂ n and R=log₂ rad(n) satisfy N/R→∞. For every
fixed K, ε>0, discard K arbitrary outgoing edges at each odd
supplier **and** K arbitrary incoming edges at each odd target.
Even after these deletions, odd edges u→v satisfying all of

    m_uv=1,   e_u,e_v>K,   v>e_u^(2−ε),   ord_v(u)/2 ≥ e_u^(1−ε)

carry (1−o(1))N weight.

Indeed a=O(R) by abc on 2^a+1, so H∼N. For fixed J the
complement of W costs ≤JR=o(N). Equation (3) thus gives
D_K∼N, bounding the outgoing deletions. The rational abc
argument of [Entropy5](Entropy5.md) makes the weight of all
multiple payments o(N), and the K incoming deletions in the
remaining graph cost at most KR. Endpoints of bounded exponent
cost o(N) by both row and column sums. Finally the uniform
[order estimate](OrderTail.md) applies outside every sufficiently
large fixed exponent cutoff, and its error can be taken
arbitrarily small. This gives the claim.

Thus even after these deletions one can require both exponents
and both ratios H_u/log₂ v and H_v/log₂ v to tend to infinity
by a slow diagonal choice of K and retaining the largest edges
for deletion. This does not forbid a graph with many individually
small edges at both ends.
