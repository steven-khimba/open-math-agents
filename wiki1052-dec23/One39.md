# A single active head cannot supply arbitrarily many paid primes

Call a maximal odd chain head x active if (x+1)/2 is composite
and has an odd prime factor. Under the inputs below only finitely
many unitary perfect numbers have at most one active head. There
is no bound assumed on how many primes this one head can pay.

Consequently **a matching of size at least two** exists for all
sufficiently large solutions under the combined inputs here and
in [Dynamic38](Dynamic38.md). Indeed a nonempty bipartite graph
with no two disjoint edges is a star. If the centre is a prime
use Dynamic38, and if a head use this result.

Use the [maximal chain decomposition](Dynamic38.md) following
[lania980 and OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md).
Assume the Artin density and rational abc inputs of [ArtinForest](ArtinForest.md),
the truncated Vojta and finite-cover inputs of [PrefixTorus](PrefixTorus.md)
and their written applications in [Spine33](Spine33.md) and
[SpineFields](SpineFields.md). The geometric arguments are provisional.
Logs are binary except for log abundance, which uses natural logs.

## The scale is forced by the binary payment

Suppose n tends to infinity. Then a=ν₂(n) tends to infinity
since bounded a bounds the number of blocks and hence all blocks
by successive abundance gaps. By [Core39](Core39.md) we have
exactly one active head x₀. Its size must tend to infinity by
[Unconditional36](Unconditional36.md), since it alone supplies
the odd primes paid by paid heads.

Follow its companion path, writing p_i^{e_i} for the ends,
h_i for the lengths in steps and x_i for the heads. For i≥1,

    x_i=2p_{i−1}−1,    p_i^{e_i}=1+2^{k_i}(p_{i−1}−1),
    k_i=h_i+1.                                                    (1)

Let H=log(p₀^{e₀}). The sum of log ends on this path is O(H)
by the two-step decrease and length bound of
[Spine33](Spine33.md#paths-and-their-total-size). Outside this path,
cycles and companions on paths from Mersenne heads cost O(1)
by Core39. All remaining ends together take o(a) of the log
of Y=2^a+1 by [Mass39](Mass39.md). As Y divides the product of
all ends, a=O(H).

A bounded number of paths is not by itself enough for the next
step. Here Core39 gives a fixed positive log abundance on the
chosen path. A path with no companion contributes o(1), so
e₀≥2 and the companion is present eventually.

## The first base is large and divides Y

The copies of p₀ can come only from Y, its companion and x₀+1.
The latter contribution divides C=2^(h₀+1)−1 by the chain equation.
Lifting gives 2^h₀≤e₀(p₀+1). Rational abc gives
log Y−log rad Y=o(a). Hence if log p₀=o(H), all three sources
contribute o(H) in total, a contradiction. Thus log p₀≫H and
e₀ is bounded.

In fact p₀ divides Y. Otherwise p₀^(e₀−1) divides C, impossible
for e₀≥3 and large p₀. For a square, oddness of x₀ gives
2^h₀≤p₀+1 by lifting. The only possible odd multiple is then
C=p₀, forcing x₀=2p₀−1, a free head. This proves the assertion.

## No drop to a negligible base at fixed depth

Take a nonprincipal ultrafilter and the fields L,k,U,K of
[SpineFields](SpineFields.md) at scale H. A visible base has
positive limiting log divided by H. Suppose the first invisible
base is p_j at a fixed depth j≥1. Then W=p_j^{e_j} has log
comparable to H by (1), and W belongs to U as its base is
invisible. In particular W is an odd integer with a single prime divisor.

Use the field generated over k by the finitely many powers of
two in (1) through depth j and by 2^a. The element W is
transcendental over this field. Indeed its class is independent
of these dyadic monomials modulo k*: the p_j-part of any fixed
nonzero power of W alone has log absolute valuation weight
comparable to H. Apply [rate separation and monomial independence](PrefixTorus.md#3-separating-rates).
Consequently we may use the logarithmic derivation D in W
fixing the dyadic entries. Reading (1) backwards, all intermediate
exponents before j are fixed after ultrafilter extraction and

    D p₀ = (W/2^{k_j}) ∏_{i=1}^{j−1} (e_i p_i^{e_i−1}/2^{k_i}).

This is a unit at p₀ by distinctness and visibility. Thus
D p₀/p₀ has order −1 there, whereas DY=0 and p₀ divides Y.
This contradicts the [large prime test](SpineFields.md#detection-at-a-large-prime)
with zero initial cost. Specifically use only the independent
torus coordinates W and a multiplicative basis of the finite
dyadic list modulo small coefficients, plus the small coefficient
parameters. All have log radical o(H), so the initial boundary
count is o(H). The proof of that test applies to a torus
coordinate in exactly the same way as to a newly added coordinate:
the original volume form contains dlog W, and replacing it by
dlog p₀ minus a rational multiple of dlog Y gives a regular form
at the common simple boundary component. This makes D p₀/p₀
integral there, the required contradiction.

## No infinite path and no residual abundance

If path lengths tend to infinity on the ultrafilter, every fixed
position is visible by the preceding step. The exponents there
are fixed and at least two. The base rates tend to zero by
[Spine33 (3)](Spine33.md#paths-and-their-total-size). Therefore
[the algebraic path test](Spine33.md#the-top-of-each-infinite-path-is-transcendental-over-k)
makes p₀ transcendental over K. At a sufficiently large fixed
depth l, p_l is likewise transcendental by (1), but twice its
rate is below the rate of p₀. Differentiate in log p_l over K.
The resulting derivative of p₀ is again a unit at p₀, being
p_l times the product of e_i p_i^{e_i−1}/2^{k_i} for 1≤i≤l.
Now the large prime test applies directly with new coordinate
p_l and fixed function Y∈K. This contradicts p₀ dividing Y.

Thus the path has bounded length. All its heads tend to infinity
by visibility and (1), so its entire log abundance tends to zero.
This contradicts Core39 and proves the conditional result.
