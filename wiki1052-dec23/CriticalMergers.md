# Near equality forces large exponents within two generations

Keep the notation of [TwoGeneration](TwoGeneration.md), and assume
along a sequence that b is even, tends to infinity, 3∤b,

    ord_b(3)≥b^η for some fixed η>0,     Δ=(2+o(1))S.

Then almost all cofactor weight goes **directly** to primes with
exponents tending to infinity. Their outputs in turn go almost
entirely to simple primes of superpolynomial size. The proof
first reduces to two alternatives, then rules out one of them.

We have A≤(1+o(1))S. For all but o(N) returning height H in Q,

    d=b,      H=(1+o(1))S,      log z_q=(1+o(1))L.                (1)

Here and below concentration means that the weight outside each
fixed tolerance is negligible. Moreover for every fixed F≥2
there is total height at least (1/2−o(1))S on primes p>3 with
f_p>F, p≤b², reached within **two** residual edges from Q.
In fact the alternatives for almost all the cofactor weight are

* a copy goes immediately to a prime of growing exponent, or
* it goes to a simple p of log size (1+o(1))L. The part of p+1
  coprime to 6 has log size (1/2+o(1))L and sends almost all
  its weight to primes of growing exponent.

The conclusion excludes bounded exponents outside 2,3 at this
limit. It does not exclude larger values of Δ.

## Concentration

By [OrbitSavings](OrbitSavings.md) the joint bound has B=0.
Using any small fixed β>0 and then sending β to zero proves
the assertion on A. In the proof of TwoGeneration take J=9.
Write u=H/S, v=log(2z_q)/L. We know λ Σ u→1 with λ=L/S,
and (2) there gives λ Σ g(v)≤2+o(1), where

    g(v)=v+min(v,1) for v≤9,      g(v)=v otherwise.

All v≤1−ε carry negligible H by OrbitSavings (2).
For v≥1, g(v)/u≥g(v)/√v≥2, with a uniform strict gap
outside every neighbourhood of 1 in v. On 1−ε<v<1 the
ratio is at least 2√(1−ε). Thus the total negative part of
λ Σ(g(v)−2u) tends to zero, and so does the positive part.
This forces v→1, u→1 in returning weight by u²≤v.
As v≥(b/d)u² and b/d is integral, d=b there. Also
λ Σ v→1 and λ Σ min(v,1) over v≤9 tends to 1:
outside the concentrating set the total g-weight tends to zero.
Thus Z∼Ψ∼S. Take a slowly shrinking tolerance in (1), so
the retained labels from those q have total weight S+o(S),
and targets p≤b². Their number of source primes is ∼S/L.

## Spending the remaining S only once

Use these retained labels as generation zero. Propagate weights
to every next edge by averaging over the f_p incoming copies,
assigning zero to unused copies. The sum of weights over all
generations on each edge is ≤1, by the prefix induction of
[LongResidualPaths](LongResidualPaths.md). No later generation
uses an edge from Q. Denote by C_i the weighted log size of
generation i. Thus

    Σ_{i≥1} C_i ≤ T−Z=S+o(S).

Generation i+1 has weight equal to the sum of the generation i
weights times their successor costs R_p. The two-generation
estimate yields C₁+C₂≥S−o(S): the initial sum of min(log p,L)
is S+o(S) by (1), and the proof with a fixed cutoff uses only
a subset of generation one. Hence C₃=o(S).

For every fixed K the generation-two labels ending at t≤b^K
have total log weight o(S). Indeed (3) of TwoGeneration gives
R_t≥min(1,γ/K) log t up to summable errors for fixed 0<γ<1/2.
Likewise polynomial-size generation-one labels with bounded
target exponent have log weight o(S): their successors are
polynomial in size and (3) forces a positive fraction to survive
into generation two. In particular for each fixed K, on all
generation-one labels at p≤b^K the total difference between
their log weights and their successor costs is o(S). To see
this discard bounded exponents, then use
log Z_p≥f_p log p−log(p+1)−log f_p by lifting, and send the
exponent threshold to infinity. Positive errors from abundance
sum to O(1).

## Classification at the first edge

For each retained initial label at p put x=log p. Its contribution
to C₁+C₂, including its fractional successors, is
R_p+Σ_{t copies in Z_p} R_t/f_p. On f_p≤F this equals
2R_p in aggregate up to o(S), by the preceding paragraph
with K=2F+1. For 2≤f_p≤F we have

    2 R_p ≥ (4/3)x − summable errors.

Even powers pay only one binary copy and nothing to 3.
Odd powers have exponent at least 3 and the lifting bound
above applies. The errors sum to o(S) by the factorial bound
and the bounded multiplicities. On f_p=1, (3) gives
2R_p≥2 min(x,γL) up to summable errors. Since x≤(1+o(1))L,
this covers x up to an arbitrarily small relative loss as
γ increases to 1/2. For f_p>F one can use the same analysis
up to any larger fixed cutoff F′ and lose at most O(S/F′)
plus o(S) on the remainder by lifting. Taking limits, the
strict excess for 2≤f_p≤F must be negligible, since C₁+C₂∼S.
Likewise for simple p with x≤(1−ε)L the excess is strictly
positive relative to x for γ sufficiently near 1/2. Hence
simple recipients have x∼L and log Z_p∼L/2 in weight.
The latter follows from the same lower bound and vanishing
total excess.

All generation-one copies from these simple recipients are at
primes ≤b², and almost all their weight has exponent above F.
The first-edge large-exponent copies and these second-edge
copies are disjoint by source, even at shared destinations.
Their combined weight is at least half the initial weight up
to o(S). The available f_p copies at each destination cover
this total, as asserted.

## The simple alternative is impossible in bulk

In fact the height on p≤b² with f_p>F reached **immediately**
from Q is at least (1−o(1))S, for every fixed F. We exclude
the second alternative by an affine congruence and triangle areas.

Suppose simple recipients carry a positive fraction along a
subsequence. From (1) and the classification there are
b^(1/2−o(1)) distinct simple primes p with

    z_q=w p,   w=b^o(1),    p=M y−1,   y=Z_p≤b^(1/2+o(1)),
    M=2^i 3^j,    1≤h≤O(S),    w p 3^h ≡ 1 mod b.

Indeed d=b gives the congruence since q=2z_q 3^h−1≡1 mod 2b.
Each simple p receives at most one copy and costs O(L).
Fix a common w,M by pigeonhole at a loss of b^o(1);
the smooth part M has only O(L²) choices. The y are distinct.

Write g=gcd(b,M). This is a power of 2. Modulo g the condition
is −w 3^h≡1, so h lies in one residue class modulo ord_g(3),
which is at least g/4 by lifting (take order 1 for g=1).
For each h, y is fixed modulo D=b/g. Thus the number of
points is at most O((1+S/g)(1+b^(1/2+o(1))/D)).
This alone allows g very close to b. To remove that issue,
for each h there is just one possible q for each z_q,
and z_q is fixed modulo b, of size b^(1+o(1)).
Hence each h occurs at most b^o(1) times. It follows that
g=b^o(1). Now D=b^(1−o(1)) exceeds the entire y range,
so the h are distinct, also modulo ord_D(3) up to b^o(1)
multiplicity: ord_b(3) is at least the number of y since
equal powers modulo b force equal y modulo D, and
ord_D(3)≥ord_b(3)/g. In particular ord_D(3)≥b^(1/2−o(1)).

There are b^(1−o(1)) ordered pairs with positive difference
Δh and only b^(1/2+o(1)) possible differences. Thus
b^(1/2−o(1)) different gaps k occur each at least
b^(1/2−o(1)) times (retain those above half the average).
For a fixed such gap, each pair (y_i,y_j) satisfies

    M(y_i−3^k y_j) ≡ 1−3^k mod b.

Consequently all differences of these pairs satisfy
Δy_i≡3^k Δy_j mod D. Every nondegenerate triangle formed
by the pairs has area at least D/2 by its integer determinant.
If they are not collinear, a triangulation using all points
has at least the number of points minus two triangles.
This follows by triangulating the convex hull, then inserting
remaining points, splitting edges when necessary. The enclosing
square has area b^(1+o(1)), permitting only b^o(1) triangles,
a contradiction. Hence the pairs are collinear.

Consecutive points in line order have total Manhattan distance
at most twice the side length of the square. Some difference
(A₀,B₀) therefore has both coordinates b^o(1) in absolute
value and neither is zero by distinctness. It satisfies

    A₀ ≡ 3^k B₀ mod D.

There are only b^o(1) such signed pairs. For each, the gap k
is fixed modulo the order of 3 modulo D/gcd(B₀,D), which is
at least ord_D(3)/|B₀|=b^(1/2−o(1)). Thus each pair permits
only b^o(1) gaps in the range. This contradicts the preceding
gap count and proves the stronger assertion.

## What remains at equality

In particular there is a threshold F(b)→∞, chosen sufficiently
slowly, such that generation-zero labels entering f_p>F(b)
carry S+o(S). By lifting they produce C₁≥S−o(S). Consequently
C₂=o(S), and all but o(S) of generation one's weighted log
size is at **simple primes larger than every fixed power of b**
with log Z_t=o(log t) in weight. Indeed (3) of TwoGeneration
rules out each fixed polynomial range, and repeated t have
R_t≥(2/3−o(1))log t as t grows, by parity and lifting.
On the remaining simple t use C₂=o(S) directly. These primes
need not be few, and neither the lattice argument nor the
period bound excludes their combined payments to 2 and 3.

One further necessary restriction is that generation-zero weight
on exponents divisible by 6 is o(S). For each such p put
g=3^v₃(f_p). Among odd t dividing p^f_p+1, those for which
3 does not divide ord_t(p)/2 already divide p^(f_p/g)+1
with the same valuation by lifting (t=3 does not occur).
Their weight is at most (f_p/g) log p+O(1). The rest have
t≡1 mod 3 and t≡1 mod 4 since f_p is even. Each pays
nothing to 3 and just one copy to 2, forcing R_t≥log t−log 2.
Consequently, if these parents took a positive fraction of the
starting weight then at least two thirds of that fraction, up
to o(S) in absolute log weight, would reach such t. The
bounded loss per label is negligible since polynomial-size
generation-one targets already have negligible weight. This
contradicts C₂=o(S).
