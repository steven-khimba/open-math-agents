# Crossing the modulus in a simple subtree

Let d tend to infinity through primes and X=d^(2+o(1)).
Take all prime starts p₀≤X with p₀≡1 modulo d, following arbitrary
paths of odd primes p_{i+1}|p_i+1. Write L=log d.

**Crossing estimate.** The number of starts having any descendant
in [d^(1−ε),d^(1+ε)] satisfies

    lim_{ε↓0} limsup_{d→∞} (dL/X) #starts with such a descendant = 0.   (1)

This includes arbitrarily long paths. The estimate uses a multilinear
exponential sum theorem of Bourgain. It requires no abc conjecture.

**Application.** Let n be unitary perfect, r a prime with exponent
d, log r=d^o(1), and C>0 fixed. Start at the simple odd primes
p₀≤X=Cd² log r dividing r^d+1. Include every simple odd descendant
reached through simple odd rows, with no lower cutoff. Then

    Σ_{included p} Σ_{q prime, q≤d^o(1)} ν_q(p+1) log q = o(d log r).   (2)

Here the inner bound denotes any prescribed subpower threshold.
Indeed each simple odd prime has exactly one supplier in the unitary
perfect equation. Thus these are disjoint trees, with no merging
or repetitions, since the supplier r is outside the trees. The sum
of log payments to any external targets from a subtree is at most
the log of its root plus Σ log(1+1/p) over the subtree, by cancellation.
The latter corrections sum to at most log 2 by unitary perfection.
For tiny targets that are themselves internal, stop at the first tiny
child and count its incoming payment. All payments from tiny rows
themselves cost at most d^o(1) by distinctness.

Roots of order two cost at most log(r+1) plus corrections by the
same argument. All remaining starts have order 2d and satisfy the
progression condition. For fixed ε, rows above d^(1+ε) contribute
o(X/d) by [Graph21](Graph21.md). Rows below d^(1−ε) cost altogether
O(d^(1−ε)L) by distinctness. For trees meeting the intervening strip
bound all external payments by the root cost as above and use (1).
This proves (2). The bound does not cover starts beyond X or paths
continuing through a repeated row.

## Three primes left by the first step

Fix a small β>0. Partition the exponent interval [β,1/100] into
three disjoint bands with common endpoint ratio
T=(1/(100β))^(1/3), assigning boundary points just once.
Call a start good if p₀+1 has a prime factor in each band, where
the exponent of a prime u means log u/L. The number of other starts
is O(X/(TdL)) with an absolute constant for fixed β and large d.

Indeed sieve the integers p₀=ad+1, 1≤a≤X/d, removing p₀≡0 at primes
up to d^(1/100) and also p₀≡−1 in the missed band. The two classes
there are distinct. The square-divisor-sum argument of Graph21 with
cutoff D=d^(1/10) applies, since the unrestricted mean log divisor
is ≤(2+o(1))L/100 and the rounding error O(D⁶) is negligible.
Mertens' product gives O(1/L) and the extra product of
1−1/(p−1) in the band gives O(1/T). Sum over the three choices.

Take ε<β/4. Follow a good start down to any x≥d^(1−ε) at depth
l≥1. Use the reverse forms of Graph21,

    F₀(x)=x,   F_i(x)=m_i F_{i−1}(x)−1,   p₀=F_l(x),
    A=∏m_i ≤ 2X/x,     m_l=buvw,

where u,v,w are primes from the three bands. They all divide m_l
since the first child exceeds them. Every representation has
b∏_{i<l}m_i<d, so no multiplier is divisible by d. There are at most
(2/β)³ choices of the three primes for any list. The residue of x
modulo d now has the shape

    x ≡ c + a/(uvw),      a ≠ 0 modulo d,                            (3)

with c,a fixed by b and the earlier reverse multipliers. This follows
by solving buvw F_{l−1}(x)≡2. The factors also imply uniqueness
of the large child at the first step since two such children would
give p₀+1≥d^(2−2ε+3β). Later parents are ≤(X+1)/d^(3β), so the
same uniqueness holds. Only upper bounds for prefixes are needed.

## Power saving in the three variables

For each prime variable use a dyadic interval [N,2N) intersected
with its band, and allow any further subset, independently in each
variable. Write U,V,W for the three lower endpoints. Uniformly for
h nonzero modulo d, with e_d(t)=exp(2πit/d), we have for some
σ=σ(β)>0

    |Σ_{u,v,w} e_d(h/(uvw))| ≪ UVW d^(−σ).                           (4)

Here is a derivation using [Bourgain's theorem as stated by
Bourgain and Garaev, Lemma 1](https://arxiv.org/pdf/1211.4184#page=13).
For each variable let θ=log N/L and choose an even integer t with
0.40≤tθ≤0.44, possible since β/2≤θ≤0.01 for large d. Give its
allowed inverses mass 1/N each. Let γ be the distribution of the
sum of t/2 independent copies minus t/2 further copies with these
subprobability weights. Then

    ||γ||₁≤1,     ||γ||₂² ≪_β N^(−t).

Indeed a collision equates two sums of t reciprocal primes after
moving negative terms across. Clearing denominators bounds the
absolute numerator by 2t(2N)^(2t−1)<d. Equality is therefore rational.
Multiplying by the product of the distinct primes and reducing
at each prime forces both multiplicities equal, as each prime
exceeds t. This gives at most t! N^t ordered collisions.

Normalise the left sum in (4) by UVW. Raise its absolute value to
the first t, using Jensen over the other two variables, then expand
the even power in the first variable. This replaces its inverse by
the signed sum with measure γ. Repeat with the other variables,
using Jensen over all coordinates except the one being replaced.
The absolute normalised sum raised to the product of the three
t's is thus bounded by the trilinear sum with these three γ's.
Absorb h by rescaling one coordinate. Each 2-norm is O_β(d^(−0.20))
and their product is O_β(d^(−0.60)), so the cited lemma applies
with δ=1/20. The t's are bounded in terms of β, proving (4).

## A common upper sieve

Fix l, put k=l+1 and choose 0<τ<min(σ/30,1/100), independently
of l. Henceforth ε<min(β/4,τ). For fixed b,m₁,…,m_{l−1} and the
three dyadic intervals put

    A₀=bUVW∏_{i<l}m_i,   H=2X/A₀.

Keep boxes containing a desired tuple and enlarge to all their
prime choices. Then H≥d^(1−ε), A₀≤2X/d^(1−ε), and A<8A₀.
For given residues of u,v,w,x modulo any R coprime to d, the
number with 1≤x≤H satisfying (3) is

    H/(Rd) times the number of allowed triples in those residues
        + O_β(UVW d^(−σ) log d + UVW/d).                            (5)

Indeed the x progression modulo R has H/R+O(1) terms. Remove
complete d-periods and use finite Fourier inversion on the remaining
progression. Its normalised absolute Fourier sum is O(log d) by
the geometric series bound, and (4) allows the three residue
restrictions. We can decrease σ below 1/2.

We give details to ensure the sieve coefficients do not depend
on the free prime variables. Fix P>2k, D=d^τ, Z=d^(τ/(10k)).
At primes p≤P require all forms nonzero modulo p. For P<p≤Z
forbid the roots of all nonconstant forms modulo p, ignoring
constant forms even if zero. Let ν'(p) count the forbidden classes,
using the exact rule up to P. This relaxation retains every
desired tuple. For p>P use the square weights of Graph21 with
the common model g₀(p)=k/p, cutoff D and primes through Z.
They have |λ_b'|≤b' for each divisor index b' and model mean
at most 2∏_{P<p≤Z}(1−k/p), since k log Z=(log D)/10.

Expand the square and apply (5) with R the product of primes
through P times the lcm of the two divisor indices. The conditions
are determined by the four residues modulo R. The total error
per box is O_{P,β}(UVW D^12 d^(−σ) log d), allowing R⁴ choices
and D⁴ for the sum of absolute coefficient products. Summing
UVW over boxes costs O_l((X/d^(1−ε)) L^(l+3)) by the product
bound on A₀ and harmonic summation over the individual factors.
Thus the total error is o(X/(dL)) for every fixed l.

For the main term, fix each triple again. Under uniform x residues
the forbidden events are independent with probabilities ν'(p)/p.
For p>P these are at most g₀(p). For every pattern of events its
probability divided by the model probability is at most
∏_{P<p≤Z}(1−ν'(p)/p)/(1−k/p), comparing successes and failures
separately. The square weight is nonnegative, so the same bound
holds for the ratio of expectations. Including the small primes
and using H≤16X/A gives a main bound per representation of

    32 X/(Ad) (C₀ k/(τL))^k S',
    S'=∏_{p≤Z}(1−ν'(p)/p)/(1−1/p)^k,                               (6)

with C₀ absolute by Mertens' estimate.

For any fixed polytope Ω in [0,2]^l the harmonic average satisfies

    limsup_{P→∞} limsup_{d→∞} L^(−l)
        Σ_{(log m_i/L)∈Ω} S'/A ≤ vol(Ω).                            (7)

This uses exactly the tail argument of Graph21. Above P the
relaxation affects only primes dividing the product of multipliers,
already in its determinant product Δ. The same upper bound
exp(O_k(1/p²+1_{p|Δ}/p)) holds, so the tail excess tends to zero
in second mean. For the finite primes through P the exact factors
have mean one and uniformly bounded second moments as there.
The harmonic ranges now end at d², changing only the normalisation
of the probability measures. Thus Cauchy–Schwarz gives (7).

Consequently if every represented tuple in the enlarged boxes
lies in Ω in log coordinates, the limsup count of prefixes in
units X/(dL) is at most

    32 (2/β)³ (C₀ k/τ)^k vol(Ω).                                    (8)

Indeed the main terms use (7) after removing the representation
multiplicity. Each triple belongs to one dyadic box. The count
being bounded is independent of P, so P may tend to infinity.

## Arbitrary lengths and the narrow strip

Partition [1−β/4,3] into descending bands of width at most ρ.
At a first cap violation in a band, take the prefix with j earlier
vertices and h+1 in the band. The first h reverse multipliers
have product ≤2d^ρ by telescoping. Enlargement of the three prime
intervals increases this by at most 8, so the corresponding
simplex has volume at most (2ρ)^h/h! for large d. Allow the
other j coordinates in [0,2]. By (8) the bound in units X/(dL)
is at most

    32 (2/β)³ (C₀(h+j+1)/τ)^(h+j+1) 2^j (2ρ)^h/h!.

Choose ρ so that 2e C₀ρ/τ<1/2. For bounded j this vanishes as
h increases. As in Graph21 choose fixed caps successively down
the bands, so the combined exceptional fraction is arbitrarily
small, uniformly in the limiting bound for all sufficiently
small fixed ε. All remaining prefixes have bounded depth.

Discard starts below d^(2−ε) at cost O(d^(1−ε)) by the progression.
For any remaining prefix ending in the strip, A≥p₀/x≥d^(1−2ε)
and A≤2X/d^(1−ε). Even after dyadic enlargement its log coordinates
satisfy

    1−3ε ≤ Σ log m_i/L ≤ 1+3ε

for large d. For each fixed l≥1 this slab in [0,2]^l has volume
at most 6ε·2^(l−1). Depth zero is impossible here. Summing (8)
through the fixed caps and sending ε to zero removes this term.
Send the cap exception to zero and finally β to zero to eliminate
the missed-band bound. This proves (1).

**Finite control of (3).** For primes 100<d≤3000 and prime starts
p₀≡1 modulo d up to d², I enumerated all prefixes staying at or
above floor(d/2), taking every unordered triple of distinct prime
divisors of the first multiplier, without the asymptotic band
restrictions. For each triple, if p₁=A' x−C', the test checked
A'b<d and x≡(C'+2/(buvw))/A' modulo d. All 13,728 cases of
depth one, 1,606 of depth two, 101 of depth three and 9 of
depth at least four passed. This tests the residue formula only.
