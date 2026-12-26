# The first missing power in a tight limit

Use the [tight-limit setup](OpenBoundary.md). Thus L is the set of
fixed odd full powers along a sequence, with ∏_{X∈L}(1+1/X)=2.
Let O be the set of open target primes of those rows. Each closed
target has one fixed parent, whose successor contains exactly its
entire fixed power. No condition is imposed on the number of inputs
at an open target.

For an actual member n of the sequence let T be the smallest element
of L absent as a full power of n. A different exponent counts as an
absence. Let Y range over the full powers of n outside L, **including**
the binary power. Then

    1/(T+1) ≤ Σ_Y 1/Y ≤ 2 Σ_{X∈L, X≥T} 1/X.                            (1)

If O has k elements, the right side is O_k((1+log T)^(k+1)/T).
More generally, if Σ_{q∈O} q^(−σ)<∞ for some 0<σ<1, it is
o(T^(σ−1)). Consequently in the finite case every new power Y
satisfies

    T/(1+log T)^(k+1) ≪_k Y,      min Y ≤ (a+2)(T+1),   a=ν₂(n).

For instance, an open prime q whose exponent tends to infinity
must eventually satisfy ν_q(n) log q ≥ log T−(k+1)log(1+log T)−O_k(1).
These are constraints on how fast the fixed prefix can grow.

## Proof

L must be infinite. A finite collection of odd powers with abundance
two would have exactly one term by the binary valuation, and that
term would have to be 1. Thus T exists and tends to infinity by
stabilisation of every finite prefix. Cancelling common abundance
factors gives

    ∏_Y (1+1/Y) = ∏_{X∈L missing from n} (1+1/X).

The right side is at least 1+1/T. Taking logs gives the
lower bound log(1+1/T) ≥ 1/(T+1). The upper bound
follows from v/2≤log(1+v)≤v for 0≤v≤1. There are at most a+2
powers including 2 by the binary valuation.

From each fixed row having a closed child choose one such child.
These edges partition L into disjoint chains since the indegree is
at most one and every downward step strictly decreases. A chain
ends below at a power Z with

    Z+1=2^t ∏_{q∈O} q^h_q.

If O is finite there are O_k((1+log U)^(k+1)) such minima up to U,
by counting the possible exponents. Each upward step from X to X'
has X'≥2X−1, so X'−1≥2(X−1). There are at most two terms of any
chain in [U,2U) for U≥3. Summing the resulting reciprocal bounds
over U=2^j T proves the first assertion.

In the general case, the sum of (Z+1)^(−σ) over all possible
minima is bounded by

    (1−2^(−σ))^(−1) ∏_{q∈O}(1−q^(−σ))^(−1) < ∞.

Each chain contributes O_σ((Z+1)^(−σ)) to Σ_{X∈L} X^(−σ) by
geometric growth. Hence the latter sum converges, giving the
little-oh tail bound on multiplying its tail by T^(σ−1).
This does not exclude a tight family with dispersed open targets.
