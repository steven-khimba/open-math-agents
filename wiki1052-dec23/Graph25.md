# Large recipients shared by different simple trees

Use the arbitrary exponent e, prime r and simple trees of
[Graph23](Graph23.md), with log r=e^o(1) and fixed start constant C.
Each root p₀ has order 2d for r, where d|e and
p₀≤C φ(d)² log r. As in [Graph24](Graph24.md), B_T is the
output of the entire tree after cancelling the simple edges.
Put

    N(q) = Σ_T ν_q(B_T).

**Large repeated recipients.** For any prescribed ξ(e)→0,

    Σ_{q≥e^(3/2−ξ(e)), N(q)≥2} N(q) log q = o(e log r).                (1)

Here q runs through primes. In particular all these copies may
come singly from different trees. The distinct orders of those
trees need not agree. The proof uses the unconditional analytic
inputs of Graph23.

**Bound by supplier size.** More generally, fix δ>0. After deleting
payments of total log weight o(e log r), simultaneously for all
q≥e^(1+δ) and Y≥1, the number of copies to q from simple suppliers
x≥Y is at most

    1 + O_C( φ(e)^4 (log r)² / (e q Y) ).                             (2)

The count is over all trees together. After a further negligible
deletion, for each q in this range at most one of the retained
copies can come from an x with

    q x ≥ e^(3−ξ(e)).                                                 (3)

In particular even below the threshold of (1), multiple surviving
payments require smaller suppliers. The claims concern one source
r at a time. They do not exclude a second source paying the same
q, or large multiplicities to small q.

## The path labels

It suffices to prove the assertions with an arbitrarily small
fixed allowance in units e log r, for all sufficiently large e.
Then use successively smaller allowances. We may assume δ<1/4.
Read any payment to q≥e^(1+δ) backwards from F₀(q)=q through

    F_i(q)=m_i F_{i−1}(q)−1,     F₁(q)=x,    F_l(q)=p₀=Aq−C_l,
    A=∏_{i=1}^l m_i,             C₀=0,      C_i=m_i C_{i−1}+1.

All m_i≥2 and 0<C_l<A. A root has at most one path of such
large primes, since two such children, even equal, would have
product exceeding e^(2+o(1)). Only the final payment need leave
the tree. For a fixed q the same supplier x cannot occur on two
different paths, by the unique parent property of simple rows.
There is just one copy at each such x.

We first restrict to orders d≥e^(1−ζ) for any sufficiently small
fixed ζ>0. The cost of smaller orders is o(e log r) from
Σ_{d|e,d<e^(1−ζ)} log(r^d+1), the divisor bound and cancellation
in the trees. Write X=C φ(d)² log r, L=log d. Uniformly on the
remaining orders X=d^(2+o(1)). Costs hereafter for exceptional
paths will be charged at most O(L) each, or the tree's log output
when discarding a whole root. It suffices to save an arbitrarily
small fraction of X/(φ(d)L) in path count by Σ_{d|e}φ(d)=e.

The path sieve and caps of Graph23 apply to these prefixes with
the recipient q as last vertex. They count all prime prefixes
with the root progression and do not require a simple endpoint
or distinctness across starts. Discard missed-band roots and
long prefixes, leaving fixed depth l≤K. We can require

    m_i ≥ d^η   for all i                                            (4)

for sufficiently small fixed η>0. Indeed the log coordinates
with one small multiplier lie after dyadic enlargement in the
union of l slabs of width 2η in [0,2]^l. Graph23 (11) with Q=1
bounds their normalised limsup by O_{K,β}(η), with β the selected
band parameter there. In this application and below K,β and η
can be chosen independently of ζ≤1/4. The retained lists satisfy

    A ≤ 2X/q ≤ d^(1−δ/2).                                            (5)

For each path define a positive rational label

    R=(C_l+1)/A,       A q ≡ C_l+1 modulo d.

In particular R≤2/m₁≤2q/x. The crucial point is that equal
rational labels of different paths can be eliminated, including
when the two orders are different.

## Two gcd estimates

For fixed lists the number of possible q is at most

    2X gcd(A,d)/(Ad) + 1.                                            (6)

The additive errors over all lists at fixed depth are negligible
by (5) and harmonic summation. We use repeatedly

    Σ_{A≤d²} gcd(A,d)/A ≤ d^o(1)                                    (7)

where the sum is over multiplier lists of fixed length, including
the empty list when needed. This is [Graph24 (3)](Graph24.md),
by distributing each s|d among the factors.

For any fixed γ>0 remove gcd(A,d)>d^γ. Write A'=A/m_l and
t=gcd(A',d). Since m_l F_{l−1}(q)≡2 modulo d, gcd(m_l,d)≤2,
so t>d^γ/2 and

    −m_l C_{l−1} ≡ 2 modulo t.

With earlier multipliers fixed this gives at most two classes.
By (4) their harmonic sum is O(L/t+d^(−η)). Thus (6) and
(7) on A' save a fixed power in the main term. This includes
the case l=1 where t=1 makes the exception empty for large d.

For a small fixed ρ>0 we can also remove

    g=gcd(A,C_l+1)>d^ρ.

Indeed some m_i then has gcd(m_i,C_l+1)>d^(ρ/K). Modulo m_i,
the numerator C_l+1 reduces to a positive integer independent
of m_i, obtained by setting C_i=1 and continuing the recurrence.
Its size is O(d²) by the product bound on the other multipliers.
Thus m_i is divisible by one of d^o(1) divisors exceeding
d^(ρ/K). Their multiples have harmonic sum ≤d^(−ρ/K+o(1)).
Summing the other multipliers harmonically and using (6) with
gcd(A,d)≤d^γ proves the saving for γ<ρ/(2K). We choose
ρ<η/20 and then γ this small.

## Equal labels force a rare first multiplier

Fix one path's tail m₂,…,m_l. Write

    B=A/m₁,   U=C_l+1,   W=U/B,   R=W/m₁.

The tail alone determines U because C₁=1. For l=1 one has
U=W=2. For l≥2 expansion gives

    1 < W ≤ 1+2/m₂.

Indeed W is the sum of 1, the reciprocal initial products from
m₂ through m_{l−1}, and 2/B, with only 1 and 2/B for l=2.
The bound follows by the geometric series or induction.

Suppose a different path paying the same q has the same label,
using primes on the notation for its parameters. Equality in
lowest terms gives

    U' = U g'/g,       g,g' ≤ e^ρ.

Thus there are at most e^(2ρ) possible numerators U'. For fixed
U' and depth l'≤K the number of possible tails is e^o(1).
For l'≥2 the last multiplier divides U'−2=m_{l'}' C_{l'−1}'.
Choosing this divisor fixes C_{l'−1}'. Work backwards in the
same way, each time choosing a divisor of C_j'−1 until C₁'=1.
All integers being factored are positive and ≤e^O(1). For depth
one the tail is empty. This count even allows arbitrary orders
d'|e without an extra factor.

Distinct paths have m₁'≠m₁, since m₁q−1 is the actual simple
supplier. If both lengths are one this contradicts equality.
Otherwise

    m₁'/m₁ = W'/W

differs from one of 1, 2, 1/2 by a nonzero amount O(e^(−3η/4)),
by (4) and d,d'≥e^(3/4). For two longer paths the difference
from 1 is nonzero by distinctness. For mixed lengths strict
inequality W>1 on the longer path gives the claim. The reduced
denominator of W'/W must therefore exceed e^(η/2) for large e,
by the elementary spacing from a rational of denominator ≤2.

Each candidate second tail forces m₁ to be a multiple of that
denominator. Hence for the fixed first tail the harmonic sum
of exceptional m₁ is ≤e^(2ρ−η/2+o(1)). Sum the remaining
multipliers harmonically and apply (6) with gcd(A,d)≤d^γ.
The power saving survives with the chosen ρ,γ. This removes
all equal-label collisions among retained paths. No lower bound
on q beyond that used in (5) entered this step.

## Spacing across different orders

For two remaining labels at the same q, their nonzero determinant

    (C_l+1) A' − (C_{l'}'+1) A

is divisible by gcd(d,d')≥dd'/e, where A' here denotes the
second path's full product. Using A≤2C φ(d)² log r/q and the
analogous bound for A' yields

    |R−R'| ≥ e q² / (16 C² φ(e)^4 (log r)²).                        (8)

Indeed φ(d)²/d≤2φ(e)²/e for d|e. Adjoining a prime factor p
to an integer multiplies φ² divided by the integer by p if
already present, otherwise by (p−1)²/p. Only the first factor
of two can decrease this quantity.

All the labels from x≥Y lie in (0,2q/Y], proving (2).
For q≥e^(3/2−ξ(e)) the lower bound (8) is ≥e^(−o(1)), while
(4) puts every label in (0,2e^(−3η/4)]. Thus at most one copy
remains. If N(q)≥2 then at least half the copies have been
deleted, proving (1) on letting the allowance tend to zero.

For (3) fix another small constant u>0. We can discard orders
d<e^(1−u) and starts p₀<d^(2−u) at negligible cost, the latter
by spacing in the root progression. Now

    log(qx)/L = 4 − (log m₁ + 2 log B)/L + O(u) + o(1)

since p₀=Aq−C_l and x=m₁q−1. When e^(3−ξ(e))≤qx≤e^(3+u)
this confines the log coordinates to a slab of width O(u)
around (log m₁+2 log B)/L=1, also after dyadic enlargement.
Graph23 (11) costs O_{K,β}(u) in normalised limsup. Take u
small within the allowance. For the remaining qx>e^(3+u),
(8) and R≤2q/x give uniqueness directly. This proves (3).

**Finite control.** I enumerated all 22,620 lists of lengths
one through four with multipliers in {2,4,…,24}. These produced
13,543 distinct rational labels. For all 9,177 unordered pairs
with the same label and different first multipliers, the reduced
numerator identity U g'=U' g and the ratio m₁'/m₁=W'/W held.
The difference from the appropriate reference 1, 2 or 1/2 was
nonzero and at least the reciprocal of twice the reduced ratio
denominator in every case. These are checks on the rational
identities only, without imposing primality on the chains.
