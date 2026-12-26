# A large binary return forces large incoming layers at every fixed depth

**Conditional research draft.** Use [Path4](Path4.md), including
its proposed relative differential argument, and for the radical
consequences the truncated Vojta estimates of
[SaturatedPaths](SaturatedPaths.md). These inputs need independent
review. The finite layer calculation is elementary. Logs are binary.

In unitary perfect n let a=ν₂(n) tend to infinity. Write X_v for
each full prime power and t_v=ν₂(X_v+1) for odd v. Then

    log n=O(a)    implies    max_{v odd} t_v=o(a).                  (1)

This has no restriction on the number of suppliers or on the
other binary payments. In particular any fixed fraction of a
paid by a bounded list implies log n/a tends to infinity. There
is no effective rate here. This would go beyond the fixed linear
bounds in [StrictReturn](StrictReturn.md).

## Proof by incoming layers

For an odd row z let D_i consist of odd rows whose shortest directed
odd path to z has length i, so D₀={z}. Use an edge v→w precisely
when w divides X_v+1. If no member of D₀ through D_j is a seed
(a divisor of 2^a+1), then

    Σ_{v in D_(j+1)} log X_v ≥ Σ_{v in D₀∪…∪D_j} t_v.              (2)

Indeed put U=D₀∪…∪D_j and let I and O be the products of incoming
and outgoing odd-target payments across its boundary. All inputs
come from D_(j+1), since there is no binary input. Each such
supplier pays in total at most (X_v+1)/2<X_v to odd targets.
Cancellation gives

    2^(Σ_U t_v) O / I = ∏_{v∈U} (1+1/X_v) < 2.

Thus I>2^(Σ_U t_v−1), which alone loses a bit. To obtain (2)
exactly, retain the binary cost at the supplying layer. We have

    ∏_{v∈D_(j+1)} X_v ≥ I · 2^(Σ_{D_(j+1)} t_v)
                              / ∏_{v∈D_(j+1)} (1+1/X_v).

The layer must be nonempty since I>1. The combined abundance
product is less than two and the layer pays at least one bit.
This proves (2), even with merges, cycles and arbitrary exponents.

Fix ε>0 and any L. For t_z≥εa either some row in the first
L+1 layers has height >L a, or no seed occurs in D₀ through
D_(L−1), for sufficiently large a. Otherwise a shortest path
from 2 through a seed to z contradicts Path4, since t_z>1
implies ν₂(z+1)=t_z. The assertion is uniform by the fixed
finite choice of lengths. In either case

    Σ_{i=0}^L Σ_{v∈D_i} log X_v ≥ L t_z − O(L).

Here t_z≤a+1, and in the second case each of D₁ through D_L
separately supplies the bound. Taking L arbitrarily large
proves (1). In fact it suffices to cap the total height of the
odd ancestors of z. Unrelated parts of n do not matter.

## If only the radical is bounded

Suppose log rad(n)≤Ca and t_z≥εa. Then for each fixed L every
row of D₀ through D_L is a nonseed and has log prime base ≥δa
for some δ(C,ε,L)>0 and all sufficiently large a. Indeed the
line inequality at X_v gives log X_v≤2Ca+O(1) uniformly since
rad(X_v(X_v+1)) divides rad(n). Path4 rules out seeds. For the
base assertion, on a violating sequence take a path of fixed
length and pass to limits. Restart at the last zero-base-rate
row. The next prime has positive rate, hence this restarting
power has positive height rate and growing exponent. The later
exponents are fixed after extraction. SaturatedPaths with {2}
forces t_z=o(a), impossible.

Consequently [RadicalForest](RadicalForest.md#the-total-weight-of-repeated-copies-is-finite)
applies to a single such z for **every** C. No concentration
of the other returns and no threefold threshold are required.
Indeed the bounded-depth balls have bounded cardinality at each
fixed depth by the base bound, so stabilise on a diagonal limit.
Every incoming list is present in the next ball. Their union has
infinite normalised full height by (2), but the sum of base rates
is at most C. The repeated-copy budget there is at most C too
by applying the line inequality to each fixed row and summing.
Thus the same finite-height deletion proof yields disjoint
complete d-ary trees of any fixed depth, pointing towards z by
bounded-length paths, with arbitrarily large total normalised
full height and arbitrarily small total base rate. Edges can be
required to pay one copy and no individual input at a tree vertex
need reach a 1/d share. The implicit depth of the connections and
the positive base threshold depend on all requested parameters.

The open alternatives include diffuse returns even at small
log n/a, and unbounded total height on the ancestry of a large
return. The result gives no upper bound for a.

## Growing path lengths with a bounded number of expensive transitions

In [CompressedReturns](CompressedReturns.md) the binary-origin
assertion now extends from D₂ to D_m for every fixed m, conditional
on Path4. Along a simple path from 2 let d_i be the log product of
the omitted output and missing input on step i. Let D_m sum all
but the largest m such costs. Assume log X_v≤Ca along the path.
If D_m=o(a), the final binary payment is o(a).

Indeed compress between the m deleted transitions as in that note.
After extraction there are fixed many breaks with distinct odd
primes y_i immediately after them. At each break

    y_i | B_i X_previous + C_i,

where X_previous is 2^a or the power immediately after the previous
break. A positive final return gives ν₂(B X_last+C)≥εa. All displayed
coefficients are positive integers of negligible log. If there are
no breaks the final relation is impossible by the size of C. By
the odd-origin proof of CompressedReturns no y_i can have zero base
rate. Indeed the last such power must have positive full rate by
the next base or final congruence, and its exponent diverges.
Fix all exponents after extraction.

The induction in Path4 now uses B₁T+C₁ initially and
B_i h(Z)^e+C_i after a polynomial step h. These remain positive
on the nonnegative axis with nonzero constant term. At independent
steps use h(Z)=Z. All coefficients are in the small field.
The proof of exclusion of algebraic steps outside the rational
refinements needs only that the new prime divides the numerator
of such a polynomial in the newest coordinate. At the final step
the residue of B h(Z)^e+C is nonzero, either by positivity at
T=0 or by transcendence of the newest odd coordinate's residue.
This contradicts the final congruence. Multiplication by any of
the small denominators used during compression costs o(a).
