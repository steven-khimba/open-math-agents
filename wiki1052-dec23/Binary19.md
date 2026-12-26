# A nearly polynomial threshold for small odd outputs

Continue [Binary18](Binary18.md). Write L=log₂ a and let J=log* a
count iterations of log₂ needed to reach at most one. Set

    W=L/J²,          D=2^W=a^(1/J²).

This exceeds 2^((log₂ a)^c) for every fixed c<1 eventually.
The small-output estimate of Binary18 now holds in the form

    Σ_{d_v≤D} t_v ≤ Σ_{v∈B*} log₂ d_v + O(a/J),                   (1)

where d_v is the odd part of X_v+1, B comprises the odd rows
branching or paying at least nine binary units and B* consists
of those in B with d_v>D. It uses the same base-2 density,
Dedekind zeta ERH, finite path and rational abc inputs, without
the relative geometric merger argument.

With the additional proposed inputs of Binary16, for some
absolute c₀>0 we can take the even larger threshold

    D=a^(c₀/J),          a ≪ 1 + Σ_{v∈B*} log₂ X_v.                (2)

The local incoming-payment version at the end of Binary18
also holds with this threshold. These are asymptotic research
deductions. In particular (2) requires the earlier conditional
height arguments. A fixed positive power is obtained below outside a sparse
exceptional set of exponents.

## What must be counted

Allow any √L≤W=o(L), D=2^W, and use binary logs below.
For the disjoint whole-seed paths in Binary18 we prove

    Σ log P ≪ a W J/L + o(a/J),                                     (3)

with absolute implied constant, uniformly for the two choices
of W above (the little-oh is allowed to start later for fixed
c₀). Here P is the prime-power top supplied in full by 2^a+1.
By the same argument as there, terminals X=2^t d−1 with
d≤D and t≤a^0.4 contribute at most a^(0.8+o(1)) bits. For
all other terminals a reverse word has bounded prefix and
suffix around h ones. Its total step cost s=h+O(1) satisfies

    h≤L^A,          P=2^T d−C,        T=t+s,       2^s≤C<2^(s+1),

for some absolute A≥1. Indeed the estimate of DenseDivisibility
applies since log d≤L. Also

    log P ∼ t,       T, log P ≪ √(a(h+W)),

by the order estimate of SeedPathMass. We use the shifted
prime lcm estimate [Binary18 (5)](Binary18.md#a-large-least-common-multiple).
All of these inputs are unchanged.

## Shorter runs and multiplicities at a common T

Choose a sufficiently large absolute constant C₁ to be fixed
later. First take h≤C₁ W. Fix the two bounded words, allowing
h and d to vary simultaneously. As in Binary18, discard tops
on bases dividing a at negligible cost. Given two remaining
tops with T'≥T, there is an odd integer G with

    log G ≥ (0.6−o(1))L,       G | 2^(T'−T)d'(C+1) − d(C'+1).

Here h+W=o(L). Unless the right hand side is zero the spacing
T'−T is ≫L. Consequently the points ordered by T separate
into clusters of identical value of

    2^T d/(C+1),

with distinct values separated in T by ≫L. More precisely,
successive entries with gap below the spacing constant have
equal values by the displayed divisibility. We count each
maximal such consecutive block separately.

With fixed words write C+1=α2^h−γ as in Binary18. If γ=0
two entries of equal value have the same t and d, impossible.
Suppose γ>0. All sufficiently large h have ν₂(C+1)=ν₂(γ).
Thus T is fixed among those entries of a block, and d
is then uniquely determined by h. Each bounded h likewise
occurs at most once in a block, by oddness of d.

For h<h' in a block of this type, let q≤h/2 be any odd
prime with 2 primitive. Every entry of both runs is 1 modulo
q, since two hits on q would repeat a base. The common suffix
of cost b has reverse map w↦2^b w−E, so

    P ≡ P' ≡ 2^b−E = 1+γ       (mod q).

Equality within a block gives exactly

    (P−1)(C'+1) = (P'−1)(C+1).

It follows that q−1 divides h'−h for every such q not dividing
αγ. Thus by the shifted prime lcm bound

    h'−h ≥ 2^(c h^0.49)

for all sufficiently large h and some absolute c>0. Iterating
twice at large h increases h to at least 2^h. Hence at most
O(J) entries lie in a block. This argument uses a common residue
of the **tops**, not any upper bound on the number of possible d.

There are O(1+√(aW)/L) blocks per pair of words, each top has
log O(√(aW)), and the number of pairs of words is bounded.
This proves the required contribution O(a W J/L).

## A short progression in a repeated difference set

Here is the elementary Fourier ingredient used on longer runs.
Fix 0<κ<min(0.49,1/A). Let H tend to infinity and put
M=⌊2^(H^κ)⌋. There exists an integer r depending only on κ
such that for any subset F of M consecutive integers of size
at least M/H³, and any integer 1≤K≤H, the set

    rF−rF = {t₁+…+t_r−t'₁−…−t'_r : all entries in F}

contains jv for 1≤j≤K, where v is a positive integer with

    log v = O(H^(κ/2) (log H)²).                                   (4)

Repetitions are permitted. We include the proof to specify
the quantitative uniformity. Translate F to [0,M) and work
in a cyclic group of order N=10rM with density σ=|F|/N.
Use normalised Fourier coefficients of its indicator f.
Set τ=H^(−κ/4) and choose r so that (2r−2)κ/4>4.
Take the frequencies with |f̂|≥στ. Choose a maximal dissociated
subset Λ, meaning that no nontrivial signed sum with coefficients
in {−1,0,1} is zero. Every large frequency is a signed sum of
Λ by maximality.

For clarity the dimension bound is the usual large-spectrum
argument of Chang. For each λ∈Λ rotate its character to have
mean real part at least τ on F. Denote this real part by g_λ.
Then ∏(1+u g_λ) has mean one on the entire group by dissociation.
Using natural logarithms and 0<u≤1/2, Jensen's inequality gives

    1 ≥ σ exp(|Λ|(uτ−u²)),

since ln(1+x)≥x−x² on [−1/2,1/2]. Setting u=τ/2 gives
|Λ|≤4τ^(−2) ln(1/σ).

By simultaneous pigeonholing the phases of the generators,
take 1≤v≤⌈100 K (1+|Λ|)⌉^|Λ| with every vλ/N within
1/(100 K (1+|Λ|)) of an integer. For empty Λ take v=1.
This gives (4), and all large frequencies at jv have real
character part at least 1/2 for 1≤j≤K. Fourier inversion on
the r-fold sum and difference convolution has coefficients
|f̂|^(2r). Its large-spectrum contribution to the real part
is at least σ^(2r)/2 from frequency zero. The other part
has magnitude at most

    (στ)^(2r−2) σ = o(σ^(2r))

by Parseval and σ≥1/(10rH³). Hence jv is represented.
Since Kv=o(M) and N>2rM, these are integer representations.

## Long runs even when d varies

Now take h>C₁ W, dyadically H≤h<2H starting with H=C₁ W.
Fix the two bounded words only. Let Q be the product of the
primes q≤H/2 with 2 primitive, excluding those dividing the
fixed constant C₂+1 in the run input 2^(b+t)d−C₂. Thus

    log Q ≫ H,        log ord_Q(2) ≫ H^0.49,
    2^t d ≡ c₂   (mod Q),

where c₂=(C₂+1)/2^b is a fixed unit modulo Q. These follow
from density, the shifted lcm estimate and the residue of the
run. The constants can be uniform over the finitely many
bounded words. Choose C₁ large enough that

    log Q > 4rW+2.

The integer t determines d uniquely in the group under
consideration by this congruence and d≤2^W. It then determines
the path by disjointness at the terminal.

We claim every interval of M consecutive t values contains
fewer than M/H³ such paths. Otherwise use the preceding lemma
on these t values with K=⌊rW⌋+1≤H. For each jv in its
conclusion the two r-fold sums give

    2^(jv) ≡ R_j    (mod Q),

where R_j is a ratio of two products of r possible d values.
Its positive numerator and denominator are at most 2^(rW)
and coprime to Q. For 1≤j<K the congruence R_j R_1≡R_(j+1)
is exact equality in the rationals, since the cross-products
are at most 2^(3rW)<Q. Thus R_K=R_1^K. A positive rational
other than one has numerator or denominator at least two in
lowest terms, so K>rW forces R_1=1. This would give
ord_Q(2)≤v, contradicting (4). This proves the claim without
a separate count over d.

Since H≤L^A the interval length M is 2^o(L) by Aκ<1.
Both t and log P are O(√(aH)). Partitioning the t range into
intervals of length M therefore gives total log at most

    O(a/H² + M√(aH))

in this band. Summing dyadically gives O(a/W²)+a^(1/2+o(1)),
which suffices for (3).

## Consequences

The [backward tracing proof](Binary18.md#tracing-back-from-every-small-output-row)
applies unchanged: W=o(L), h≤L^A and the preliminary small-t
height sum is a^(0.8+o(1)). Thus the error in (1) is bounded
by O(a W J/L)+o(a/J). Taking W=L/J² proves (1).

For W=c₀L/J apply the same bound to the total log height of
the omitted members of B. This is at most

    (1+o(1)) Σ_{v∈B*} log d_v + O(c₀ a) + o(a).

Inserting this into Binary16 (2) and taking c₀ sufficiently
small proves (2) by absorption. In the more local formulation,
charge log v at members v of B* receiving an odd payment from
outside B, and the log of every packet directly from 2 or
through unsplit unary rows outside B into B*. The same proof
as in Binary18 applies, with whole seed paths ending at omitted
large-t rows costing O(c₀ a)+o(a) and all small-t omissions
costing o(a). Decrease c₀ if necessary to absorb this error.

The fixed constants of the argument are not effective here.
The remaining obstacle includes the iterated-logarithm loss
from clusters as well as genuinely large odd outputs.

## A fixed power outside a sparse set of binary exponents

In fact (2) holds with D=a^η for some fixed η>0 except
on a set of exponents of density zero. On [X,2X] the number
of exceptions is at most

    X exp(−c (ln X)^(3/4))                                         (6)

for an absolute c>0. A sufficient condition for the fixed power
version at any large a is that **no odd divisor g≥√a has
ord_g(2)≤2^(L^0.2)**.
This includes powers of two and powers of any fixed odd prime,
by lifting. No restriction is needed on smaller divisors.

Here are the changes. Take W=η L and keep the preceding choices
of A,κ,r,C₁, decreasing κ to at most 0.1 before fixing r.
Constants below are independent of sufficiently small η.
Remove terminals with t≤a^0.4 at total height O(a^(0.8+η)).
Every later order and long-run estimate remains valid with
W≤L. In the short range h≤C₁ W the earlier bound for G now
loses O(C₁η L) from its two-part, so for small fixed η the
spacing is still ≫L whenever the difference in (4) of
Binary18 is nonzero. Discard paths with T<√a/L^5. There are
O(L) choices of h and boundedly many choices of the other
words. For fixed word the difference cannot vanish between
distinct paths, so the discarded log sum is

    O(L (1+√a/L^6) √a/L^5) = o(a/J).

For the remaining paths m≥a/L^12 for large a by the order
bound. If γ=0 or h is below the fixed threshold at which
ν₂(C+1)=ν₂(γ) for γ>0, the original spacing already gives
O(η a)+o(a) total: no multiplicity factor is needed for γ=0
and there are only boundedly many small h. We may thus fix
a pair of words with γ>0 and assume ν₂(m) bounded.

For each remaining T retain one path. There were at most
O(J) per T by the cluster argument. Put b_T=(C+1)/d on the
chosen path. Its rational numerator and denominator are at most
2^B where B=(C₁+3)W. For g_T the odd part of m,

    2^T d ≡ C+1  (mod g_T),      g_T | a,      g_T ≥ a/L^13.       (7)

Keep both integer sides without cancelling factors. Apply the
progression lemma with H=L, K=⌊rB⌋+1, in intervals of length
M=⌊2^(L^κ)⌋ on these T values. Fix η small enough that
4rB<L/3. If an interval contains at least M/L³ values, choose
one representation of each jv by 2r of them. Write R_j=A_j/D_j
for the corresponding quotient of b_T products, keeping the
unreduced positive numerator and denominator ≤2^(rB).
Equation (7) gives

    2^(jv) D_j ≡ A_j

modulo the gcd of the participating g_T, since two is a unit.
For the three representations of v,jv,(j+1)v the common gcd
is at least a/L^(78r), as each g_T divides a with quotient
at most L^13. Thus A_j A_1 D_(j+1) and A_(j+1) D_j D_1
are congruent modulo that gcd, and they agree exactly by
size. The same powering argument gives A_1=D_1. This implies

    g | D_1 (2^v−1),       g≥a/L^(26r),       g|a,              (8)

for the gcd on the first representation. In particular
g/gcd(g,D_1)≥√a has order at most v≤2^(L^0.2), proving
the sufficient condition. Here and below all gcds are odd.

For the average statement the factors in D_1 cannot simply
be ignored. Every prime of g dividing D_1 divides some C+1
in the first representation: if it divides d, use (7).
For a in [X,2X], put Y=log₂(2X). Hence all prime factors
of a belong to the following single list, independent of a:

* primes up to Y^(26r), to cover a/g;
* primes dividing some C+1 for any short word in this range;
* primes dividing 2^v−1 for some 1≤v≤2^(Y^0.2).

There are O(Y) short words with O(Y) bits in each C+1.
The entire list therefore has at most 2^(3Y^0.2) members
for large X. Let σ=1−Y^(−1/4). Up to 2^(5Y^0.2) the sum
of p^(−σ) is O(log Y) by Mertens since p^(1−σ) is bounded.
Above this the cardinality bound gives o(1) even on the whole
list. Thus the product of (1−p^(−σ))^(−1) is polynomial
in Y. Rankin's bound for integers supported on this list is
at most (2X)^σ times that product, giving (6).

Off the exceptional set, each interval has fewer than M/L³
distinct T values, with multiplicity O(J). Since both the
range of T and the individual log costs are O(√(aL)), the
total here is O(J a/L²)+a^(1/2+o(1))=o(a). Adding the
long bands and the γ=0 and bounded h cases gives O(η a)+o(a)
for the whole seed sum, uniformly in sufficiently small fixed η.
The same absorption as before proves both (2) and its local
version with D=a^η.

## Local check

For g=315, all 1≤u<t≤12 and odd d,e≤79 put c and f equal
to the least residues of 2^t d and 2^u e modulo g. Direct
integer calculation verified 2^(t−u) d f≡c e in 105,600
cases, including 81,774 with gcd(d f,g)>1. This checks only
the uncancelled arithmetic in (7), not the Fourier argument
or external inputs.
