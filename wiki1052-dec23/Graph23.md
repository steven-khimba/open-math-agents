# Simple subtrees for arbitrary source exponents

Let n be unitary perfect, and let r be a prime with exponent e→∞
and log r=e^o(1). For each simple odd prime p₀ dividing r^e+1,
write 2d for the order of r modulo p₀. Keep starts with

    p₀ ≤ C φ(d)² log r,                                               (1)

for any fixed C. Include the starts and all their simple odd
descendants reached along simple odd rows. Then, unconditionally,

    Σ_{included p} Σ_{q prime, q≤e^o(1)} ν_q(p+1) log q = o(e log r).   (2)

The exponent e can have arbitrarily many prime factors with
arbitrary multiplicities, including powers of two. This includes
all starts up to C d² log r when e/φ(e) is bounded, after changing C.
For general e the totient in (1) matters. Larger starts and paths
continuing through repeated rows remain open.

The new analytic input is the bilinear bound for **general moduli**
in [Bourgain and Garaev, Kloosterman sums in residue rings,
Theorem 3 and Corollary 1](https://arxiv.org/pdf/1309.1124#page=3).
It replaces the prime-field estimate of [Graph22](Graph22.md).
Two further issues are noninvertible multipliers and the cumulative
sieve cost of primes dividing d. We handle the first by keeping
all constant Fourier modes and the second by an exact small-prime
sieve before averaging over the first multiplier.

## The progression estimate

Let d→∞ through arbitrary integers, X=d^(2+o(1)), L=log d.
Take any disjoint forest of distinct odd primes with starts
p₀≤X congruent to 1 modulo d and children dividing their parent's
successor p+1. For a threshold d^o(1), the left side in (2) over
this forest is

    o(X/φ(d)).                                                       (3)

Here disjointness includes all vertices, and each child occurs
once. To bound all payments from one tree to tiny targets, stop
at the first tiny child on each path. The payments up to that
point cost at most log p₀ plus Σ log(1+1/p) on the retained rows
by cancellation, counting the incoming payment to each stopped
child. If a child occurs with multiplicity in its parent's output,
cancel just one copy. Across the forest the corrections are O(L)
by distinctness, and all payments from tiny rows cost d^o(1).
Thus exceptions of o(X/(φ(d)L)) starts are harmless. Below
d^(1−ε) all rows together cost O(d^(1−ε)L) for fixed ε>0.

For (2), we have d|e with e/d odd, and p₀|r^d+1. For d<√e
the total root log is O(τ(e)√e log r)=o(e log r), where τ(e)
counts divisors. Use cancellation as above, with total corrections
at most log 2 by unitary perfection. For d≥√e take X as in (1),
so X=d^(2+o(1)) and e^o(1)=d^o(1) uniformly. Each simple odd
prime has a unique supplier, and r is outside the forest, so
the trees really are disjoint. Sum (3) using Σ_{d|e}φ(d)=e.

## Selecting two variables

Fix a small β>0. As in Graph22 take two disjoint bands for
log u/L in [β,1/100], with common endpoint ratio
T=(1/(100β))^(1/2). From both remove open neighbourhoods of
all 1/(2j), j≥1, of a common radius small enough in terms of β
to remove at most one unit of the integral of dy/y per band.
Only finitely many neighbourhoods meet the range. Require a
prime divisor of p₀+1 in each surviving band. These primes are
automatically coprime to d since p₀+1≡2 modulo d.

Starts missing a band number O(X/(Tφ(d)L)). Indeed apply the
one-variable sieve of Graph22 to p₀=ad+1, omitting primes
dividing d, and remove also the class p₀≡−1 in the missed band.
The baseline product costs O(d/(φ(d)L)), and the extra product
is O(1/T) by Mertens' estimate. Primes dividing d in the bands
have reciprocal sum o(1). The same cutoff d^(1/10) works.

For a remaining path of l≥1 edges ending at x≥d^(1−ε) write

    F₀(x)=x,   F_i(x)=m_i F_{i−1}(x)−1,   p₀=F_l(x),
    F=F_{l−1}=A'x−C',   m_l=buv,   A=A'm_l≤2X/x,

where u,v are selected primes in the two bands, left over by
the first child. Each list has at most (2/β)² representations.
Take dyadic intervals [U,2U), [V,2V) for u,v, fixing all the
other variables except x. Enlarge any box containing a desired
tuple to all allowed prime choices and 1≤x≤H=2X/(A'bUV).
Thus H≥d^(1−ε), H≤8X/A. Let

    g=gcd(b,d)∈{1,2},   M=d/g,   a=(2/g)(b/g)^(−1) modulo M.

Other values of g are impossible. The root condition is

    F(x) ≡ a/(uv) modulo M.                                        (4)

There are κ,σ>0 depending only on β and the deleted intervals
such that for every h with M/gcd(h,M)>d^(1−κ),

    |Σ_{u,v} exp(2πi h a/(Muv))| ≪ UV d^(−σ),                       (5)

where the fractions in the phase use modular inverses of u,v.
Arbitrary independent restrictions on each variable are allowed.
Indeed after reducing the frequency, its denominator is at least
d^(1−κ)/2 since gcd(a,M)≤2. Relative to that denominator both
lengths 2U,2V stay a fixed positive exponent distance from every
1/(2j) if κ is small enough. Apply the cited Corollary 1 with
indicator coefficients, or directly Theorem 3 with the integers
k_i chosen as just after that theorem. The latter are bounded
in terms of β and both parenthesised factors there save a fixed
power.

## Constant Fourier modes with a nonunit step

Choose a fixed λ>0 smaller than min(κ,σ,β)/100 and 1/1000.
Take 0<ε<λ. Optionally require Q|x+1 for any prime power Q≤d^λ,
or Q=1. Put k=l+1 and

    z=L/(log L)^(10k),     R=∏_{p≤z, p∤Q} p = d^o(1),
    D=d^λ,                 Z=d^(λ/(10k)).

Require all forms nonzero at primes of R. At z<p≤Z not dividing
dQ use the common square sieve of Graph22 with cutoff D, model
k/p and forbidden roots of nonconstant forms only. For each
pair of divisor indices let B be their lcm, coprime to dQR.
Fix x modulo R and B, and u,v individually modulo RB.
Write x₀ for a representative also satisfying x₀≡−1 modulo Q.
Then x varies in a progression of step QRB, and

    t=gcd(A'QR,M)

does not depend on B. In counting (4) by additive Fourier
inversion, the modes constant along this progression give exactly

    (H/(QRB)+O(1)) (t/M)
         Σ_{u,v} 1_{m_l F(x₀)≡2 mod gt}.                            (6)

Indeed the constant frequencies are the multiples of M/t.
The condition does not depend on the representative modulo B,
since changing x₀ by QR changes m_l F by a multiple of gt.

All other modes together cost O(UV d^(−min(κ,σ)+o(1))) per
choice of residues. To see this, group h by q=M/gcd(h,M).
For each q the sum of absolute progression sums over its
nonconstant frequencies is O(q log(2q)). Multiplication by
A'QRB modulo q repeats each residue in its image gcd(A'QRB,q)
times, and the geometric series bound over the nonzero image
gives this estimate even if all numerators are allowed. Divide
by M and use (5) for q>d^(1−κ), the trivial UV otherwise,
and the divisor bound for M.

The accumulated errors remain negligible. Here are details,
including the potentially large t in (6). Over the boxes,

    Σ UV ≪ (X/d^(1−ε)) d^o(1),
    Σ UV t ≪ (X/d^(1−ε)) QR d^o(1).                                (7)

For the first bound use A'bUV≤2X/d^(1−ε) and harmonic summation
over b and the earlier multipliers, with O(L²) dyadic pairs.
For the second use t≤QR gcd(A',d) and expand gcd(A',d)≤
Σ_{s|d,s|A'} s. The harmonic mass with s|A' is ≤d^o(1)/s
by distributing the prime powers of s among the fixed number
of factors, then summing multiples. For A'=1 only s=1 occurs.

For t>d^(β/2) discard the entire main term of (6) into the
error. The congruence restricts u to at most two classes modulo
t, since any common divisor of its coefficient and the modulus
must divide 2. Thus at most O(UV d^(−β/2)) pairs remain even
without the residue restrictions. To sum the main part here use
HUV=2X/(A'b) and the harmonic proof of (7), giving at most
(X/d) d^(−β/2+o(1)) before summing over sieve choices, since
QR cancels. The O(1) rounding in (6) for all t costs at most
O(X d^(−2+ε+λ+o(1))) by (7). Allow (RB)³ choices of residues
and D⁴ for the sum of absolute coefficient products, altogether
d^(10λ+o(1)). The nonconstant modes by (7), the discarded terms
and the rounding therefore cost o((X/d)d^(−3λ)) together for
each fixed l, uniformly in Q.

## Restoring the local densities

For t≤d^(β/2), the surviving main term in (6) has x uniform
modulo B independently of the condition modulo gt. The common
square sieve thus gives, as in Graph22 by comparing probabilities
of each pattern with the model,

    ≤ 2 ∏_{z<p≤Z, p∤dQ} (1−ν'(p)/p)
    ≤ (2+o(1)) ∏_{z<p≤Z} (1−1/p)^k,                                 (8)

where ν' counts the forbidden roots. For the second inequality
the only exceptional primes divide dQ or the product Δ of the
multipliers and pairwise determinants of the forms. Its log
absolute value is O_k(L), as in Graph21. The reciprocal sum of
these primes above z is o(1) uniformly, by Mertens between z
and L and the bound O_k(1/log L) above L. This choice of z
avoids any need for a mean-value estimate on that tail.

It remains to average the small primes and the weight

    gt 1_{m_l F(x₀)≡2 mod gt}                                      (9)

over multiplier lists with harmonic weight 1/A and x₀ uniform
modulo R, subject to x₀≡−1 modulo Q. We may sum separately
over g=1,2 dividing d and drop the restriction gcd(m_l,d)=g,
keeping t as defined for each g. We have already accounted for
representation multiplicity. For a fixed polytope Ω in [0,2]^l
containing the enlarged log coordinates, the weighted sum with
all forms nonzero modulo every prime of R, divided by L^l,
is at most

    (4 vol(Ω)+o(1)) ∏_{p|R}(1−1/p)^k ∏_{p|R,p|d}(1−1/p)^(−1).       (10)

To verify this, first fix all earlier multipliers and x₀. The
condition in (9) picks at most two classes of m_l modulo gt.
For every p|R dividing d, p|gt, so F_l≡1 there. At p|R not
dividing d the last multiplier must avoid one class if F is a
unit. The moduli for these latter primes are coprime to gt.
Since m_l≥d^(2β) and gtR≤2d^(β/2+o(1)), ordinary harmonic
summation in progressions gives a factor at most

    2 ∏_{p|R,p∤d}(1−1/p)

per g, times the unrestricted log length, with an absolute
power-saving error in the normalised mass. This bound allows
us to forget t and the lower restriction on m_l in the main
integral. It is valid on every fixed box of log coordinates
by truncating the last interval at d^(2β).

For each of the other multipliers discard values below
exp(L/(log L)^(5k)) at a normalised cost O_k((log L)^(−5k)),
using the preceding bound even without the small-prime sieve.
This is negligible relative to the product in (10). On the
remaining ranges residues modulo R are uniformly distributed
under harmonic weights up to an error smaller than any inverse
power of log L, since log R=O(z). Indeed the sum of 1/m in a
single residue class on [Y,Y'] is log(Y'/Y)/R+O(1/Y).
Averaging x₀ and the first l−1 multipliers now gives exactly
∏_{p|R}(1−1/p)^l in the uniform model. Each surviving previous
form is a unit, so multiplication by the next uniform residue
and subtraction of one gives a uniform result. This proves
(10) on boxes, then on polytopes by finite outer approximation,
with the o(1) understood as a limiting upper bound. The factor
4 allows two classes and two choices of g.

Combining (6), (8), (10), H≤8X/A and Mertens, the count of
prefixes with Q|x+1 is at most

    C_β (C₀ k/λ)^k (vol(Ω)+o(1)) X/(φ(d) Q L)
         + o((X/d)d^(−3λ)),                                         (11)

for absolute C₀ and fixed l. Dropping one prime of Q costs at
most 2^k. Crucially, the product over p|d in (10) loses just
one factor d/φ(d) over the whole path. For l=0 the same bound
with volume one follows by the one-variable upper sieve in
p₀≡1 modulo d, p₀≡−1 modulo Q. Compatibility forces
gcd(d,Q)≤2, and the progression length is at least
d^(1−λ+o(1)) when compatible.

## Removing the length and power cutoffs

Use (11) with Q=1. The band argument at the end of Graph22
applies down to d^(1−ε) with τ there replaced by λ here.
For clarity, after j vertices in earlier bands, h+1 vertices
in a band of width ρ force the first h reverse multipliers
to have product ≤2d^ρ before enlargement, ≤8d^ρ afterwards.
The log volume is at most 2^j(2ρ)^h/h!. Choose
2 exp(1) C₀ρ/λ<1/2. For bounded j the resulting bound in
units X/(φ(d)L) vanishes with h. Choose caps successively
over finitely many bands so that the fraction of starts
exceeding any cap is arbitrarily small. Cancel the corresponding
trees at their roots as at the start of the proof.

At each remaining fixed depth take Ω=[0,2]^l. Sum (11) for
Q=q^v≤d^λ with weight log q over q≤d^o(1). The main terms are
o(X/φ(d)) since Σ (log q)/(q−1)=o(L) over those primes. For
higher powers test only the largest power Q≤d^λ of each q,
now charging log(X+1) in case of success. These Q are at least
d^(λ−o(1)), so their total is negligible as well. All errors
in (11) remain negligible after the sums. Finally let the cap
exception tend to zero and β tend to zero to remove missed
bands. This proves (3) and hence (2).

**Finite control of the constant modes.** I enumerated d=2,…,80,
b=1,…,6 with gcd(b,d)≤2, u=83, v=89, F(x)=x or mx−1 for
m=2,3,6,12, steps S=1,2,5,6,10,12 and offsets x₀=0,1,2,3.
For t=gcd(A'S,M) the number of 0≤i<M with
buv F(x₀+Si)≡2 modulo d was exactly
t times the indicator of buv F(x₀)≡2 modulo gt in all 46,320
tests. These included 21,308 with t>1 and 10,440 with g=2.
This checks the complete-period identity in (6) only.
