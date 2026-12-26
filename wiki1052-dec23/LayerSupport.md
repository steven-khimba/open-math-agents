# Large shared primes at any origin

This is a conditional written deduction from the multi-term abc
bound in [Granville with Claude, 24 December 2026](https://hexagonmath.org/pdf/2612.06917v1#page=1).
The abstract gives the version without polynomial exceptions
for sums with no vanishing proper subsum. It credits the
[OpenAI Vojta manuscript](https://github.com/openai/math/blob/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex).
I have used the stated bound without independently checking its
proof or Lean formalisation. All logarithms are binary.

Let n be unitary perfect. Write X_v=v^ν_v(n) for a row and
call the q-part of X_v+1 a payment to q. Fix any odd prime p
in a set G of odd rows and let H be the log product of payments
entering G from outside, including those from 2. Alternatively
take p=2, G all rows and H the number of odd rows. Put

    e=ν_p(n),    E=e log p,    h=Ω(oddpart(e)).

**Result.** Suppose h grows and H≤Ch for fixed C. For every
fixed 0<δ<1, there are ≫_{C,δ} h distinct odd primes q in G
other than p with

    log q ≥ E^(1−δ)

each receiving payments of log size at least E^(1−δ) from
two distinct rows of G. In fact there is a matching of this
size between first-occurrence layers at p and such primes,
using payments made within the corresponding layer. A direct
payment from p counts in its own layer. This does not claim
distinct physical suppliers for all the matched primes.

Compare [BalancedLayers](BalancedLayers.md), which gives a
square-root count without the multi-term input, and
[LayerRadicals](LayerRadicals.md), which gives a linear count
at 2 with log a=O(h) and rational abc. The present argument
does not require a bound on log E in terms of h.

## A local estimate for a forest with partial inputs

Take a prime power P=p^a with A=log P, and a positive integer
g with a/g an odd integer ≥3. Write L=(P+1)/(p^g+1).
Select a forest of at most k odd rows, where k is fixed,
with edges carrying actual payments. The product of its
selected root inputs divides L. For every row let I_v be
the full power divided by its selected input, including at
roots. Write W=∏ I_v, U=L/(product of root inputs). The
exact equations are

    X_v+1 = b_v ∏_{w child of v} (X_w/I_w).

Here b_v is the remaining product of outputs, including
the binary payment. Let D be the product of the b_v, and
R=log rad(U D). Then for A sufficiently large in terms of k,

    log W + R + log p ≫_k A.                                (1)

This estimate allows arbitrary bases, multiplicities and
numbers of outgoing primes. The selected root inputs can
be portions of prime powers rather than whole powers.

To prove it suppose the left side is o(A) on a sequence.
Cancellation gives

    D = (W L/U) ∏_v (1+1/X_v).

In particular log(U D)=(a−g) log p+o(A). Expand the root
product by substituting the successor equations, and
multiply by the product of I_v
at nonroots. Call the resulting integer polynomial value
Z. The identity is

    W(P+1) = U(p^g+1) Z.

There are at most 2^k signed terms in Z. Each term is a
product of a subset of the b_v and of a subset of nonroot
I_v, with sign determined by the number of places where
the expansion stops. Each denominator is used at most
once and is cleared by the prefactor. The full product
term is D. Every term in the resulting zero sum has
prime support inside p U W D, of log radical o(A).

For any bounded number of nonzero integer terms summing
to zero with log radical o(A), partition into minimal zero
subsums. Within each, the ratios of absolute sizes have
logarithms o(A). Indeed divide by the common gcd and
apply the cited multi-term inequality with fixed error,
or use equality of sizes for two terms. In particular any
term of log size A+o(A) can only be cancelled by terms of
that same limiting size.

Pass to a subsequence so each log b_v/A has a limit.
Let B be the set of rows where the limit is positive.
Group the terms of Z retaining every b_v for v in B.
Their sum Z* is positive. To see this, expand the product
term at every vertex on a path to a member of B, and
evaluate all subtrees off these paths exactly. Thus Z*
is a product of the marked b_v and positive rational
factors, with any denominator cleared by the prefactor.
More precisely it is an integer multiple of ∏_{v∈B} b_v,
since each individual term is. The product U Z* has log size
(a−g) log p+o(A), by this lower bound and the bound
2^k WD on the sum of absolute values.

Use the original ungrouped terms so the radical bound applies.
All terms with log size A+o(A) consist of −WP and the terms
of U p^g Z*.
The rest are smaller by a fixed positive fraction of A
on the log scale. Hence the minimal zero subsums force
the exact identity WP=U p^g Z*.

If B is empty then Z*=Z, and comparing with the original
identity gives P=p^g, impossible. Otherwise for odd p the
identity is impossible because W is odd and every b_v is
even. For p=2 it implies that the odd part of U∏_{v∈B} b_v
divides W. Here U is odd since L is odd, so log U=o(A)
and the total odd output has log size o(A). Now apply
[TwoReturns (2)](TwoReturns.md)
to each of the at most k trees, with N=A and all binary
payments marked. The missing input and remaining output
costs are o(A), so the total binary output is o(A),
contrary to log D≥(2/3−o(1))A. This proves (1).

## Applying the estimate to a cut

For odd p the log of the outgoing product from G is less
than H+1 by cancellation and abundance. It includes a
binary payment from every row, so |G|≤H+1. For p=2
there are no outgoing payments and |G|=H+1.

Put T=E^(1−δ/2). Let S be the odd destinations in G other
than p receiving two distinct payments within G of log
size at least T. At every odd destination in G outside
S and different from p choose a largest incoming payment
from G if one exists. The total log of the missing input
at these destinations is at most H+|G|²T. No selections
are made at p or S.

Starting at a₀ equal to the binary part of e, multiply
the odd factors of e in nonincreasing order to form a_i.
Assign each entire prime part of X_p+1 at its first
occurrence, as in [MultiplicityLayers](MultiplicityLayers.md).
The assigned product for i≥1 is

    L_i/δ_i,    L_i=(p^a_i+1)/(p^a_(i−1)+1),

with δ_i either 1 or the factor a_i/a_(i−1). In particular
log δ_i≤log e. In each layer take as roots the chosen
children of p and follow the chosen edges. The forests
are disjoint because each chosen vertex has one parent
and p has none. Let A_i=a_i log p.

In the last floor(δh/8) layers we have A_i≥E^(1−δ/8)
by the ordering of the factors. Since h≤log E, the
quantity H+|G|²T+log e is o(A_i) uniformly here.
At least half these layers have at most k=ceil(32(C+1)/δ)
rows, by disjointness. Call them good.

For a good layer the cost log W of (1) is o(A_i).
The product U contains the correction, the unchosen
direct payments and direct payments outside G. The
non-S part of this cost is o(A_i) by the missing input
and outgoing estimates. Direct payments to S are charged
only through their radical.

All odd payments from the forest outside S and p are
either outgoing from G or unchosen at their destination,
since chosen children are included. Their combined log
size is o(A_i). The prime p itself costs log p=o(A_i)
in radical. It follows that for each good layer

    ∑_{q∈S paid in this layer} log q ≫_{C,δ} A_i.            (2)

Here direct payments from p and payments by forest rows
are both counted. A q appearing in (2) has log q≤2A_i
for large h, by the root and missing input bounds and
the fact that a child can grow by at most its missing
input in logarithmic units.

## Counting distinct recipients

For a fixed q the sum of log q/A_i over layers where
it appears is at most 3, since A_i grows by factors
at least three. Summing (2) thus gives ≫h distinct q.
Those with log q<E^(1−δ) contribute o(1) per layer
after normalisation since |S|≤H+1 and A_i≥E^(1−δ/8).
For a matching, take a maximal collection of disjoint
layer and recipient pairs after deleting those small q.
Every remaining edge meets one of its endpoints.
Each matched layer accounts for at most one unit if
we cap the sum of its normalised contributions at one,
scaling down its entries proportionally. Each matched
recipient still accounts for at most three units. The
total capped weight is ≫h by (2), proving the claim.

At odd p the large payments therefore occur in a cut
with many genuinely large shared primes. The estimate
does not exclude the growth of H or the case of few odd
factors in e.
