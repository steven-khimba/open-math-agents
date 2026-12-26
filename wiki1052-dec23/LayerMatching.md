# Distinct suppliers across layers with partial inputs

Use the hypotheses and notation of [LayerSupport](LayerSupport.md).
In particular h=Ω(oddpart(ν_p(n))) grows, E=log X_p,
H≤Ch, and 0<δ<1 is fixed. The same conditional input is the
[multi-term abc inequality of Granville with Claude](https://hexagonmath.org/pdf/2612.06917v1#page=1).
The stated inequality is used here without independent
verification of its proof or formalisation.

For each fixed K≥1, at least one of the following holds, with
constants depending on C,δ,K.

* There are ≫h disjoint pairs (v,q) of odd primes in G,
  with neither equal to p, and v paying q. The multiplicity
  of this payment is bounded. Each q has log q≥E^(1−δ) and
  receives two payments within G of log size ≥E^(1−δ).
* There are ≫h distinct odd primes q in G with the same
  size and two-supplier properties, each paid directly by
  p and occurring in n to exponent >K.

Here disjointness means that no prime appears twice, even
in different roles. In particular there is a linear matching
when the exponents on the direct recipients of p are bounded.
This extends the alternative of [LayerRadicals](LayerRadicals.md)
to arbitrary odd origins and removes the condition log E=O(h).

## Selection including large direct recipients

Retain the threshold T=E^(1−δ/2), set S and last
floor(δh/8) layers from LayerSupport. In each such layer
start an additional tree at each direct recipient r in S
with exponent d_r≤K. A direct payment r^f_r in this layer
has 1≤f_r≤d_r. The trees remain disjoint because these
roots previously had no selected parents. Keep the original
selection at every other vertex. The total number of rows
still fits the same budget |G|, so at least half the layers
have at most k=ceil(32(C+1)/δ) rows after this change.

Fix one of these layers, abbreviating A=A_i, a=a_i,
g=a_(i−1) and L=L_i. For each original root use weight
m_j=B, for each added root use m_j=B f_r/d_r, where
B=K!. Use the same weight on the entire tree. For an
original tree let W_j be its product of missing inputs
including the root, and for an added tree omit the root
from W_j. Put W=∏ W_j^m_j. Thus log W=o(A) uniformly.
Let U be L divided by the product of all selected root
payments, including the added ones. In each tree use the
expansion of LayerSupport, clearing nonroot denominators
to obtain Z_j. The exact equation is

    W(p^a+1)^B = U^B (p^g+1)^B ∏ Z_j^m_j.                  (1)

In fact Z_j is W_j times the root input for an original
tree and W_j r^d_r for an added tree. Its full product
term D_j is the product of the unselected outputs b_v
of the rows in that tree, including their binary payments.

## The weighted radical estimate

We claim

    log rad(U ∏ D_j) ≫_{C,δ,K} A.                           (2)

Suppose the left side is o(A) on a sequence. Put
D=∏D_j^m_j. Cancellation at the rows gives

    log(U^B D) = B(a−g) log p + o(A).

The expansion of (1) has a bounded number of terms,
with log radical of their product o(A) since log W and
log p are o(A). Pass to limits for the log sizes of
the b_v divided by A. In each Z_j retain the terms
containing all b_v with positive limit, and sum these
terms to obtain Z_j*. As in LayerSupport this sum is a
positive integer divisible by the product of those b_v.

Pass to a limit for g/a. The left has just one
term of log size BA+o(A). On the right every
such term must retain all positive-limit b_v
in every copy of its tree. If g/a has positive
limit it must also retain the highest power of p^g.
Otherwise all powers of p^g have the same log
size up to o(A).

If g/a has positive limit, the minimal zero-subsum
argument of LayerSupport gives

    W p^(aB) = U^B p^(gB) ∏ (Z_j*)^m_j.                    (3)

If g/a tends to zero, retain the whole factor
(p^g+1)^B on the right, and use the exact identity

    W p^(aB) = U^B (p^g+1)^B ∏ (Z_j*)^m_j.               (4)

Here the prime support of p^g+1 costs o(A) as well.
In both cases the leading terms cannot cancel against
smaller terms by the cited inequality.

If there are no positive-limit b_v, then Z_j*=Z_j
throughout, contradicting (1) in either case. Otherwise
for odd p the left side is odd and the right side is even.
For p=2, in either case the odd part of
U^B ∏ (Z_j*)^m_j divides W. Hence log U=o(A) and all
odd outputs counted by the D_j have log size o(A).
At original roots [TwoReturns (2)](TwoReturns.md)
gives log D_j=o(A). At added roots with log r=o(A)
this follows by cancellation and d_r≤K. At any other
added root pass to a subsequence with log r≥cA.
Apply [SeedSuppliers (1)](SeedSuppliers.md) at the
exponent a, since r divides 2^a+1, the global binary
exponent is at most a^(3/2) for the late layers, and
the nonroot missing inputs and unused odd outputs
have log size o(A). This gives a contradiction.
Since there are only boundedly many trees, these
possibilities contradict log(U^B D)≥(2B/3−o(1))A.
This proves (2).

## Extracting the matching

The small costs outside S and p are still o(A) as in
LayerSupport. Thus (2) forces a sum of prime logs ≫A
on the union of two sets. The first consists of S
recipients paid by odd rows of the forest. The second
consists of the unselected direct recipients in S,
whose exponents exceed K. All appearing primes have
log size ≤(K+2)A since each added root power has
log size at most K(A+1) and the missing inputs below
it have log size o(A).

For fixed τ>0, the contribution of any one prime from
layers with log q<τ A, summed after dividing by A,
is at most 3τ/2 by geometric growth. Since |S|≤H+1,
choosing τ sufficiently small leaves ≫h layers with
some q satisfying τ A≤log q≤(K+2)A. A given prime
can occur this way only a bounded number of times.
Retain ≫h distinct primes, choosing one per layer.
They have log q≥E^(1−δ) for large h. If the second
type predominates we have the second conclusion.
Otherwise the first type gives distinct physical
suppliers, since the trees are disjoint. The payment
multiplicity is at most (K+3)/τ. A prime may be a
supplier in one pair and a target in another, but
the resulting graph has maximum degree two. Greedy
selection of disjoint edges retains at least a third
of the pairs, proving the first conclusion.

## What the high-exponent roots must supply

Suppose the maximum matching of the first type has
size o(h) for each fixed multiplicity bound. For
each fixed K the good layers number at least c h
with c independent of K. On all but o(h) of them
there is an unselected direct recipient r in S
with d_r>K and log r≥E^(1−δ/4). Indeed (2)
requires a sum ≫_K A on the two sets in the
extraction argument. Primes below E^(1−δ/4)
contribute o(A) uniformly. If a positive proportion
of layers still had no such direct recipient, the
same geometric summation and matching proof on
that subfamily would give a linear matching with
a fixed multiplicity bound. Thus the assertion
follows. Direct recipients in different layers are
distinct. Letting K grow sufficiently slowly gives
at least c h/2 such roots with d_r tending uniformly
to infinity.

Start a tree at each such r and follow the selected
edges outside S. The trees are again disjoint. They
have bounded size on a subfamily of order h, with
the bound depending only on C and δ.
For a tree of size at most k' with root r, write
Y=log X_r, let W' be the product of nonroot missing
inputs, and D' the product of unused outputs. The
same multi-term argument gives

    log r + log W' + log rad D' ≫_{k'} Y.                   (5)

Indeed if the left side is o(Y), expand the tree
with root value W' X_r. The product term D' has
log size Y+o(Y). Keeping every b_v with positive
limiting weight, the minimal zero-subsum argument
forces W' X_r=Z*, impossible since the left side
is odd and Z* is even. This proof uses neither
the root payment nor a bound on d_r.

In particular the unused outputs to S must have
combined log radical ≫Y, since log W' and the
non-S costs are O(H+|G|²T+log p)=o(Y), and
log r=Y/d_r=o(Y). Among these payments there is
one to some q in S with log q≥E^(1−δ), since
|S|≤H+1 and Y≥E^(1−δ/4). Its supplier is odd
and distinct across these trees. Thus even in
the high-exponent alternative there are order h
distinct odd suppliers of such payments. Their
targets may recur, which is the outstanding
obstacle to a general linear matching under
the stated multi-term input.
