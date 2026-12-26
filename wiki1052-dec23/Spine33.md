# Boundedly many composite head payments

**Proposed result under the inputs below.** For every fixed U₀ there
are only finitely many unitary perfect numbers with at most U₀ odd
chain heads x such that (x+1)/2 is composite. In particular this count
u tends to infinity on any unbounded family. The argument gives no
uniform bound on n when u varies.

Use the chain decomposition of [lania980 with OpenAI Codex](https://gist.github.com/lania980/9a48976afd8a1b3933863102d2422960#file-unitary-md),
the [base-2 Artin density input](ArtinForest.md#inputs-and-provenance)
through the chain length bound of [Defect30](Defect30.md), and the
[truncated Vojta and finite-cover inputs](PrefixTorus.md) through
that note and [SpineFields](SpineFields.md). This is a written
argument conditional on those inputs and their indicated applications.
The additional geometric step below combines the boundary bookkeeping
of [SaturatedPaths](SaturatedPaths.md) with the large prime test of
SpineFields. It has not been formally verified. All logs are binary.

## Paths and their total size

Suppose n tends to infinity with u bounded. Let a=ν₂(n) and H be
the largest log of an exact prime-power block in n, so H tends to
infinity. For each maximal odd chain under x ↦ 2x−1 write x for
its head, h for the number of steps and p^e=1+2^h(x−1) for its end.
By [Payments31](Payments31.md) and Defect30,

    (2^a+1) ∏ (x+1)_odd = ∏ p^e,       log(p^e) ≪ log x.             (1)

Call the u heads in the statement paid. Each other head except 3
has the form 2p−1 with p an odd prime. By (1) p is the base of a
unique end and its exponent is at least two by maximality. Draw an
arrow from that chain to the chain headed by 2p−1. Every chain has
at most one arrow each way. There are at most u+1 paths beginning
at paid heads or 3. Other components are cycles.

On a path index the end bases by p₀,p₁,… and set k_i=h_i+1 for i≥1.
Then

    p_i^e_i = 1+2^k_i (p_{i−1}−1),       k_i ≥ 1.                    (2)

Every nonterminal end has e_i≥2. For p_i>100 with a companion
2p_i−1, [Gaps32, ordering the companions](Gaps32.md#ordering-the-companions)
gives x_i>2p_i−1. Thus the bases decrease strictly along arrows
as long as the new base is nonterminal and above 100. After a
base ≤100 the next head is bounded. The elementary h<x from
[HalfTower31](HalfTower31.md#the-elementary-length-bound) then bounds
its end. Strict decrease until the next small base bounds all later
nonterminal bases, and h<x also bounds the terminal end in this case. As bases are distinct, this bounds the entire portion after
that base in length and size. Every cycle contains such a small
base and the union of cycles has bounded size.

For three consecutive **nonterminal** bases r,p,q above 100,

    log r ≥ (3/2) log q − O(1).                                     (3)

Indeed let p^d−1=2^j(r−1), q^e−1=2^k(p−1). For e≥3, lifting at
2 gives 2^k≤e(q+1), hence p≫q² uniformly. If d≥3 the same holds
for r relative to p. It remains to take d=e=2. Choose σ=±1 with
4 dividing q−σ. Then 2^k divides q−σ as p−1 is even. Put
t=(q−σ)/2^k. We have

    p−1=t(q+σ),       p+1=2^k t²+2(σt+1).

Here t≥2. For σ=−1, t=1 gives p=q. For σ=1 it gives q=2^k+1
prime, so k even and the companion 2q−1 is a power of 3. It is
1 modulo 8, thus a square, and factoring 2^(k+1) as the difference
of that square and 1 forces k=2. Since ν₂(q+σ)=1, we have
ν₂(p−1)=1+ν₂(t). If k>log(2(t+1)), then ν₂(p+1)≤log(2(t+1)).
Thus in this case j≤2 log t+O(1) and r≫p²/t²≫q².
Otherwise q≤2t(t+1)+1, so r>p≫q^(3/2). This proves (3).

Consequently the sum of log bases of all nonterminal ends starting
with a given nonterminal base p is O(1+log p). Indeed above a
sufficiently large absolute cutoff (3) gives a geometric decrease
every two steps, and the part below the cutoff is bounded. By (1)
the sum of log **ends** strictly after this base, including a possible
terminal end, is also O(1+log p), since each next head is 2p−1
for its respective predecessor p. For repeated ends the requisite
log(p^e) ≪ log x follows already from 2^h≤e(p+1), since
log x≥(e−1)log p−log e−1 and the right side is at least a fixed
positive fraction of e log p outside finitely many pairs (e,p).

## Positive rates and the remaining task

Use one nonprincipal ultrafilter with scale H. As in PrefixTorus let
L be the field of rational sequences of height O(H), k the subfield
of height o(H), U the group of nonzero entries of L with log radical
o(H) including denominators, and K=k(U). Write ρ(f)=lim log|f|/H
for nonzero f, and h*(f)=lim h(f)/H for normalised rational height.
All comparisons and fixed finite lists of identities are understood
along this ultrafilter. Label the bounded number of paths consistently,
for instance by increasing first head. For each fixed depth either
that depth exists or the path ends sooner along the ultrafilter.

Call a path infinite at this scale if every fixed depth exists and
each base p_i has positive rate γ_i. In that case e_i is a fixed
integer ≥2 at each fixed depth, since e_i log p_i≤H. Also γ_i→0
by (3). Every other path either terminates after a fixed number of
positive-rate bases or reaches a first base of zero rate at fixed
depth. In the latter case the entire sum of log ends strictly after
that base is o(H) by the preceding estimate.

If there are no infinite paths at this scale, only a bounded list
of chains can have heads of positive rate. Include 2^a as a singleton.
The total log of the ends of **all** other chains is o(H) by (1)
and the tail estimate. There is at least one positive-rate head by
the definition of H. The product of the abundance ratios of the
positive-rate chains is strictly above 1 and at most 1+O(2^(−cH))
for some c>0, since each ratio is bounded by (x+1)/(x−1).
The complementary product is strictly below 2 and differs from 2
by O(2^(−cH)). Its denominator divides the product of the remaining
ends, of log o(H), since the ratio telescopes to 2^h(x+1)/p^e.
This contradicts rational spacing.

It remains to exclude infinite paths at this scale.

## The top of each infinite path is transcendental over K

Suppose p₀ is algebraic over K. Then every p_i is algebraic over K
by (2), since 2^k_i belongs to U. By PrefixTorus §§2–4 as applied
in [SpineFields](SpineFields.md#an-infinite-descending-path-cannot-start-in-k),
each p_i is a finite sum of U terms with nonnegative rates.
Indeed the local estimate of §4 bounds the sum of log denominators
of each collected term by o(H) for an integral value. Replace each
term b by b T^ρ(b), collecting identical rates, to get a finite
generalised polynomial P_i(T) over L with nonnegative real exponents.
Its degree is γ_i and its top coefficient is positive in the ordered
sequence field. Rate separation in §3 ensures that every identity
is respected by this scaling, since a zero sum vanishes separately
at each rate. In particular P_i(1)=p_i and

    P_i^e_i = 1 + 2^k_i T^κ_i (P_{i−1}−1),       κ_i=lim k_i/H.     (4)

There is at most one zero constant coefficient. If P_i(0)=0 then
κ_i=0 and P_{i−1}(0)=1−2^(−k_i) is strictly between 0 and 1.
The same reasoning backwards keeps all earlier constants strictly
between 0 and 1, since a positive κ would force the current constant
raised to its exponent to be 1.

On the tail with nonzero constants there cannot be a binomial
P_i=c+d T^r, r>0 and d>0. Indeed its successor in (4) has power

    1+2^k T^κ(c−1+d T^r).

If κ=0 or c=1 this is a binomial with nonzero constant, impossible
for a proper power. Otherwise it is a trinomial, forcing κ=r,
the exponent to be two and P_{i+1}=±1+D T^κ with D>0.

Here is the algebra behind these assertions. In a finite sum with
nonzero constant and all powers nonnegative, every exponent belongs
to the additive group generated by the exponents of its mth power.
Otherwise the least offending exponent survives the expansion
with coefficient m times the corresponding coefficient times the
constant to power m−1. For two independent positive exponents the
trinomial therefore becomes 1+aX+bY in a Laurent polynomial ring,
which is not a proper power. In the commensurable case write it as
1+aX^u+bX^v, 0<u<v. A multiple root is nonzero, is double by the
derivative, and has both its uth and vth powers fixed by the two
linear equations from the polynomial and its Euler derivative.
There are at most gcd(u,v) such roots over the algebraic closure.
Thus v≤2 gcd(u,v), forcing v=2u. The square root is a binomial
by completing the square. A binomial with nonzero constant has
only simple roots in the corresponding one-variable calculation.

Apply the same test to P_{i+1}. Its constant must be −1 since +1
would give a binomial power. The next step therefore gives

    P_{i+2}² = 1−2^(k'+1) T^κ + 2^k' D T^(2κ).

Its square root with positive leading coefficient must be
−1+2^k' T^κ, so D=2^k' and P_{i+2}=P_{i+1}. At T=1 this contradicts
distinct bases.

Thus throughout a tail each P_i has at least two strictly positive
exponents. The gap between its two highest exponents is preserved
by taking any positive integer power, and also by the right side
of (4) applied to P_i. Hence this gap is fixed and strictly positive
throughout the tail, contradicting γ_i→0. This proves the claim.

## Exposing the finitely many suppliers

Assume some infinite path exists. Choose a maximal independent list
of infinite top bases over K, including the chosen p₀. Write B for
the other members. The successors x+1 of paid heads on infinite
paths are algebraic over K(p₀,B), since x=1+(p₀^e₀−1)/2^h₀ on
the respective path. For a path reaching a first zero-rate base
at fixed depth, the end power at that depth belongs to U, even if
its exponent is unbounded. Working back by (2) shows its first
head lies in K. Also 2^a+1 belongs to K.

The remaining paths terminate at fixed depth and have only
positive-rate bases. Starting with the known successors above,
expose these paths in a fixed order as follows. Some end base z
in the union of the unexposed paths must divide a known successor.
Indeed the free payments to these bases come from the same paths.
If all their other incoming payments also came from this union,
the product of its abundance ratios would be integral by (1),
whereas it lies strictly between 1 and 2 since the even block is
omitted. Choose one such z, adjoin it and recover its first head
by (2), since all earlier exponents and the exponent at z are fixed.
Now its successor is known. Iterate. All choices involve finite
lists, so they can be fixed along the ultrafilter. A head 3 has
no odd successor factor and may always be included for free.

For the geometric argument keep the following order. List the
initially known successors, then adjoin each chosen z just before
listing the successor of its path. Every z divides a previously
listed successor, and is a prime. At each step retain z as a new
basis member only if transcendental over the field generated so
far over K. For any prefix of this list with retained members Z,
all entries lie in a finite extension of K(p₀,B,Z). This order
and these fields do not depend on the depth on the infinite path.

By (1) every p_i on that path divides some listed successor,
since e_i≥2 and just one copy comes from a companion. Pass to an
infinite set of indices i≥1 with the same **first** listed successor
f divisible by p_i. Stop the list immediately before f, writing
Z for the retained coordinates there. Put C=K(B,Z). Thus p₀ is
transcendental over C and f is algebraic over C(p₀).

## A large prime test after the exposures

Fix one such i. Write ν for the integer valuation on L given by
orders at p_i. It exists since γ_i>0 bounds each fixed element's
orders in absolute value along the ultrafilter. We claim

    ν(g)=0 for every g in C*.                                       (5)

Replace each independent infinite top by a descendant on its own
path at large fixed depth, using depth l>i on the chosen path.
Call these descendants Y, including p_l. Each top is a nonconstant
polynomial in the corresponding descendant over K by (2), so this
preserves independence and changes the fields only up to algebraic
extension. Take the depths large enough that

    E = 2 Σ_{y∈Y} h*(y) < γ_i.

Differentiate with D=∂/∂log p_l over K, fixing the other Y and Z
and extending uniquely through algebraic extensions. Thus Dg=0 for
g∈C. From (2),

    D p_i = p_l ∏_{j=i+1}^l (e_j p_j^(e_j−1)/2^k_j).

All factors are ν-units, since the e_j are fixed and the bases
distinct. Thus ν(D p_i/p_i)=−1.

Here are details justifying the test with these extra coordinates Z.
For each fixed i and g choose the finite K-coefficient list for the
entire exposure prefix up front, including witnesses for every
algebraic step. Use common good integral models outside a fixed
finite set of primes, resolving each function as a map to the
projective line before its zero and pole supports are added. As in SpineFields take a basis s
of the required small coefficient field over the rationals and a
transcendence basis w from the required U entries over k, including
the small coefficients witnessing the dependences. Work on smooth
projective models with normal crossings boundary, resolving maps
before using their divisors. Start with the product of projective
lines on s,w,Y with coordinate zeros and poles as boundary and
volume form the wedge of their logarithmic differentials. Its
log canonical bundle is trivial and its truncated count is at most
(E+o(1))H. The prime p_i avoids that boundary. Include the required
algebraic elements by finite extensions and resolutions.

Run the prefix of exposures, adding the remaining zeros and poles
of each listed successor as boundary. When adjoining a retained z,
take the product with the projective line on z with boundary 0,∞
and append dlog z to the form. This adds only O(1) to the truncated
count since the sole prime of z already meets the boundary of the
listed successor it divides. The log canonical divisor pulls back.
An algebraic z needs just a finite extension. At every stage p_i
avoids the boundary, since all earlier successors are ν-units and
each z is a different prime. Resolve also p_i and g as functions,
including any remaining finite extensions needed. Add their new
zero and pole components together as the **last** boundary increment.

For precision, in a finite extension or resolution with reduced
inverse boundary, the count is unchanged up to O(1) and the form
acquires an effective log discrepancy R. In a boundary enlargement
by G the form gains the divisor G and the count increases by Δ_G.
Consequently the truncated Vojta inequality on the final model gives

    Σ h(R) + Σ (h(G)−Δ_G) ≤ (E+o(1))H.

Here each height can be evaluated on the model where the divisor
appeared, by pullback. Each summand is bounded below up to O(1),
as in [SaturatedPaths](SaturatedPaths.md#enlarging-the-boundary).
At good primes the local contributions for G are intersection
multiplicity times log prime less at most one copy for a new hit.
Thus p_i avoids all the discrepancy divisors, and at the last
increment meets just one component with multiplicity one. Indeed
it must meet that increment because ν(p_i)=1, and any excess
would exceed the budget. The old volume form immediately before
that increment is therefore a unit at the reduction point, since
its zeros are the accumulated discrepancies and earlier boundary
increments. All fixed bad primes are avoided since p_i tends to
infinity.

If ν(g)≠0, both p_i and g have nonzero orders m,n along this same
component. Then dlog p_i−(m/n)dlog g is regular at the reduction
point by taking the logarithmic differential of a local unit.
Replacing dlog p_l by this difference in the old volume form gives
a regular form whose ratio to the old one is D p_i/p_i, since
Dg=0. This ratio must be p_i-integral, a contradiction. This is
the local argument of [SpineFields](SpineFields.md#detection-at-a-large-prime).
It proves (5) for each fixed g, which suffices for triviality on C.

## Distinct zeros finish the argument

Write F_j(X)=1+(X^e_j−1)/2^k_j and c_i=F₁∘⋯∘F_i(0)∈K.
These c_i are strictly increasing in the ordered sequence field,
since all F_j are strictly increasing on [0,1] and F_j(0)>0.
By (2), p₀−c_i has positive order at p_i. By (5) a polynomial
A∈C[X] has ν(A(p₀))≥0 and can have positive order only if
A(c_i)=0, by subtracting its value at c_i.

Choose once and for all a polynomial relation for f over C(p₀)
with denominators cleared and nonzero constant coefficient
A₀(p₀), A₀∈C[X]. As ν(f)>0 for each of the selected i, the
relation forces ν(A₀(p₀))>0, hence A₀(c_i)=0. This is impossible
for infinitely many distinct c_i. No infinite path exists, proving
the proposed result by the rational spacing argument.

## Scope

The infinite-path exclusion uses no distribution of primes. The
length bound from density is used above to control the ends of
zero-rate heads, especially simple terminal ends. The estimate
of [Height33](Height33.md) controls total height for bounded u.
Its bound log y ≪ √(a log x) suffices for simple ends y dividing
2^a+1, since there are at most u+1 terminal ends. It leaves open
a simple end of positive rate paid by another paid head and starting
at a head of zero rate. The present spacing
argument retains the density input. The geometric inputs and the
passage through successive models remain written dependencies.
There is no exclusion here of arbitrarily many paid heads.
