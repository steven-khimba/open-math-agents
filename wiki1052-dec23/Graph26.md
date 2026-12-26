# Larger starting primes for small recipients

Let n be unitary perfect and r a prime with exponent e→∞.
Fix 0<a<1 and B>0, and put H=log e. Start at **all simple
odd primes** dividing r^e+1 up to

    e² exp(H^a).                                                     (1)

Follow all simple odd descendants with no restriction on path
length or size. Over this forest,

    Σ_x Σ_{q prime, q≤H^B, q∤e} ν_q(x+1) log q = o(e log r).          (2)

There is no restriction on r. This includes binary payments for
every odd e, and every indicated small prime when e is prime.

**Including the primes dividing e.** If 0<a<1/3 and for some
fixed c<1−3a the divisor count satisfies

    log τ(e) = O(H^c),                                               (3)

then (2) holds for **all** q≤H^B. This includes arbitrary prime
powers e, in particular powers of two. No abc input is used.

The increase in the start size over [Graph23](Graph23.md) is
substantial for fixed r. Here we pay for it by limiting the
recipient size. This note does not extend the repeated-recipient
claims of [Graph24](Graph24.md) to the larger starts.

## Reduction to one modulus

Write 2d for the order of r at a root. Then d|e and the root
is 1 modulo d. Fix an exponent b with a<b<1. For the assertion
using (3), take it small enough that 3b+c<1. We can suppose c≥0.
Choose a<a₁<a₂<b. Discard all d<e exp(−H^a₁) at negligible
total log cost. Indeed, writing f=e/d,

    Σ_{f|e, f>exp(H^a₁)} 1/f = o(1).

To see this use Rankin's bound with exponent 1/log H. The
resulting Euler product over p|e of (1−p^(−1+1/log H))^(−1)
is bounded by a fixed power of log H. Up to H this follows
from Mertens since p^(1/log H)≤exp(1), and above H by counting
at most H/log 2 prime factors. Each d costs at most log(r^d+1)
in root logs. Tree output is bounded by the root log plus
the corrections Σ log(1+1/x), at most log 2 over all trees.
If counting payments to tiny internal vertices as well, stop
before each first tiny vertex and include the payment into it.
Tiny vertices and all their descendants are tiny by strict
descent, so their outputs altogether cost H^O_B(1) by distinctness.
These cancellation conventions also apply to later deletions.

For the remaining d put L=log d. Uniformly L∼H and the start
bound is at most

    X=d² exp(L^a₂).

We call a row high if it is at least d^(1+η), where η>0 is
an arbitrarily small fixed constant. Two high children are
impossible since their product exceeds X+1. We will show that
apart from at most

    d exp(−L^b)                                                      (4)

exceptional starts per d, the high chain pays at most O(ε L)
to the selected tiny primes, for arbitrarily small fixed ε>0.
Constants and sufficiently large lower bounds on d may depend
on ε and η. We take η small in terms of ε. For (4), below we
obtain savings stronger than exp(−L^b), absorbing fixed factors.

The sum of (4) times O(H) over d|e is o(e) by
Σ_{d|e} d≤e(1+log e). For all nonexceptional high chains
Σ L≤Σ log p₀≤log(r^e+1). Thus no bound for the number of roots
by the full progression is needed for the nonexceptional cost.

## Following a progression downwards

Write a chain as y₀,…,y_l with y_i+1=m_i y_{i+1} for 0≤i<l.
The current progression is y_i≡a_i modulo D_i, initially
a₀=1, D₀=d. Because y_{i+1}>d is prime,

    s_i=gcd(m_i,D_i)=gcd(a_i+1,D_i),
    m_i=s_i b_i,       D_{i+1}=D_i/s_i,
    gcd(b_i,D_{i+1})=1,
    a_{i+1} ≡ ((a_i+1)/s_i) / b_i modulo D_{i+1}.                    (5)

The divisor s_i is determined before choosing b_i. The formula
uses any representative of a_i and is harmless at modulus one.
For A_i=∏_{j<i}m_j, G_i=∏_{j<i}s_j, B_i=∏_{j<i}b_j we have
A_i=G_i B_i, D_i=d/G_i. Thus for each list the endpoint y_l
ranges up to 2X/A_l in its progression and the ratio of this
upper bound to the modulus is

    U=2X/(d B_l) ≥ d^η.

Indeed y₀=A_l y_l−C_l with C₀=0, C_{i+1}=C_i+A_i and
0≤C_l<A_l. Keep only lists with A_l≤2X/d^(1+η).
For l≤L^u with any fixed u<1 the number of lists is at most

    d^(1−η+o(1)),                                                    (6)

since the harmonic sum over products of the b_i is at most
(3L)^l=d^o(1). The same holds for any constant times L^u.

## A sieve with growing path length

Choose b<b₀<u<1, with 3u+c<1 if using (3). We prove that
except for fewer than d exp(−2L^b) starts every high chain
has length at most L^u. Put

    z=√(log L),    R=∏_{p≤z} p=L^o(1),    v=∏_{p≤z}(1−1/p),
    W=L⁴,          k=l+1≤2L^u.

For a fixed list let P_l be the fraction of endpoint residues
modulo R compatible with the endpoint progression that make
all k rows units at R. Equivalently, residues at p|D_l are
prescribed, and all other coordinates are uniform. The count
of prime chains on the list is at most

    2 U P_l (C k log L/(η L))^k + O(d^(η/8))                         (7)

with absolute C. We detail uniformity in k here.

Take the square upper sieve of [Graph21](Graph21.md) on primes
W<p≤Z=d^(η/(1000k)) omitting p|d. This interval is nonempty
eventually because u<1. With cutoff d^(η/100), the unrestricted
mean log divisor is at most (1+o(1)) k log Z. Thus the same
Markov argument gives the factor 2. First split the endpoint
progression according to its compatible residues modulo R,
costing at most R in the rounding errors. The square expansion
then costs O(R d^(6η/100)) in rounding. If some form vanishes
identically at a sieving prime, there is no desired path.
Otherwise the number of forbidden classes is at most k and
equals k outside the prime divisors of the product Δ of the
multipliers and pairwise determinants of the reverse forms.
These determinants are nonzero by the strictly increasing
ratios of constant terms to slopes in absolute value. They
have log size O(L) each, so log|dΔ|=O(k²L). The reciprocal
sum on its prime divisors above W is O(k²L/W)=o(1).
The product of local survival factors is therefore at most
exp(o(k)) times the product of (1−1/p)^k for W<p≤Z, using
1−k/p≤(1−1/p)^k on ordinary primes. Mertens gives (7).

### Small-prime averaging even when the modulus shrinks

For any t>0, summing over admissible next b_i gives

    Σ_{b_i≥1} b_i^(−1−t) P_{i+1}
        ≤ P_i ( v/t + O(R²) ),                                      (8)

where P_i is the analogous fraction for the current prefix.
We can use unrestricted residue-compatible extensions from
(5), without length or size constraints in this upper bound.
The starting P₀ is at most one.

To prove (8), fix a surviving current residue y modulo R.
At each p≤z, count next residues w≠0 with y=m_i w−1,
using the normalisation of P_{i+1} relative to P_i.

* If p|D_{i+1}, only b_i units modulo p are allowed. The
  next residue is prescribed by (5), is a unit and is compatible
  with y. Both normalisations here are one.
* If p|D_i but p∤D_{i+1}, then p|s_i and y=−1. Every b_i
  allows p−1 next residues with normalisation 1/p.
* If p∤D_i, then s_i is a unit. The normalisations cancel.
  Across b_i modulo p there are p−1 pairs (b_i,w), since
  every nonzero w determines exactly one b_i.

Hence for every current residue the average local factor is
1−1/p, also for p=2. Drop the restrictions on b_i at primes
above z in this upper bound. The resulting product is periodic
modulo R, bounded by R, and has mean v. In the first case
the prescribed residue may depend on higher digits, but the
**number** of choices is just the indicator that b_i is a unit.
The sum of b^(−1−t) in each progression modulo R is at most
1+1/(Rt) by integral comparison. Summing over the current
residues proves (8).

### Quantitative caps

Set M=log L/log log L, so v log L≪M. Consider j earlier
vertices and h+1 further vertices in a log band of width ρ
in units of L, with k=j+h+1. The first j multipliers have
product of b_i at most exp(2L). The final h have product at
most 2 exp(ρL) by telescoping in the band. Apply (8) successively,
tilting the first group by t=j/(2L) if j>0 and the second by
t=h/(2ρL). For ρ=c₀/M with fixed c₀>0 and k≤2L^u the error
R² is o(v/t) at both tilts. Removing the tilts costs at most
exp(j+h). Thus

    Σ P_l/B_l ≤ (C v L/j)^j (C v ρ L/h)^h,

with an empty group contributing one. Substituting into (7)
gives the following main bound in units X/(dL),

    (C_η k log L) (C_η k M/j)^j (C_η k ρ M/h)^h.                      (9)

The combined rounding is d^(1−η+η/8+o(1)) by (6).

Partition [1+η,3] into O_η(M) descending bands of width at
most ρ. Choose c₀ small so the last base in (9) is at most
exp(−4) whenever h≥j+1. With J the sum of earlier caps choose
the next cap

    h=ceil(L^b₀ + C₁ (J+1) log(2M)).

At a first violation take the prefix ending at vertex h+1
of this band. For j≤J the middle factor of (9) is at most
exp(2h) for C₁ sufficiently large. Indeed its log is bounded
by j log(C_η M)+j log(k/j), and j log(k/j)≤k/exp(1)
for j>0. All the caps together are at most

    L^b₀ exp(O_η(M log log(3M))) = L^(b₀+o(1)) < L^u.

This justifies the dimension range used throughout. Summing
over bands and j, the exponential saving in h absorbs the
initial exp(L^a₂) in X/d². This proves the claimed long-chain
exception bound.

## Small factors on bounded chains

Let the tiny primes be those specified in (2), or all primes
≤H^B in the case of (3). Write S(m) for the part of m supported
on these primes. For a fixed sufficiently small σ>0 with
u+σB<1 we have

    Σ_{m≤d³} S(m)^σ/m ≤ 4L ∏_{q≤H^B}(1−q^(−1+σ))^(−1)
                       ≤ exp(O_B(log L + L^(σB))),

where constants may also depend on σ. Split off the supported
part and bound the log product by summing over all integers.
The same product bounds Σ_Q Q^(−1+σ) over all supported Q.

Fix any small α>0. On chains of length ≤L^u, starts with
S(B_l)≥d^α number at most d^(1−σα+o(1)). Indeed sum U+1
over the lists with Rankin weight S(B_l)^σ/d^(σα), using
(6) for the unweighted rounding and the preceding harmonic
estimate for the main term. The bound also follows directly
from U+1≤2U. All depths together cost only a factor L^u.

If the primes are coprime to e then S(G_l)=1. The next section
handles the extra factors for (3). For now at the terminal high
row y_l suppose S(y_l+1)≥d^α, where α<η/4. Choose a supported
divisor Q of y_l+1 between d^α and d^α H^B by successive
multiplication. For fixed lists the count with this test is
at most

    U gcd(Q,D_l)/Q + 1.

When the primes are coprime to e the gcd is one. More generally
allow gcd(Q,D_l)≤d^(σα/2). Then summing by the supported
product estimate saves a factor d^(σα/2) in the main term,
up to d^o(1). The additive errors even over all Q≤d^(2α)
are negligible by (6).

The earlier high rows pay their small factors through the m_i
since the next high prime exceeds H^B. Consequently, outside
the exceptions, the overall payment on the high chain is at
most 3αL provided S(G_l)≤d^α and the terminal gcd condition
holds.

## When primes of e are included

Assume (3). For any fixed ω>0 we show that even

    G_l gcd(y_l+1,D_l) ≥ d^ω                                         (10)

is exceptional within (4). In particular this covers either
of the outstanding large gcd cases by taking ω≤σα/2.

Adjoin s_l=gcd(y_l+1,D_l) as a final test, so G_{l+1}=G_l s_l
divides d. All sequences of s_i have at most
τ(e)^(l+1)=exp(O(L^(c+u))) possibilities at a given depth.
For j≤l put T_j=1+C_j. Since y₀≡1 modulo d,

    G_{j+1} | T_j+A_j,       1≤T_j≤A_j,       s_j≤2B_j.

The first assertion follows from G_{j+1}|A_j(y_j+1), the
second from the recurrence, and the third by division by G_j.

Take the first j with G_{j+1}≥d^(ω/2). Some s_i for i≤j
has log at least ωL/(2(l+1)), so some b_h with h<i has

    log b_h ≥ c_ω L^(1−2u).

Indeed s_i≤2B_i, and s₀≤2 rules out i=0 for large d.
In particular G_{h+1}≤G_j<d^(ω/2). Fix all s_i and all b_i
except this b_h. The condition

    T_l+A_l ≡ 0 modulo G_{l+1}

is linear in b_h with constant T_{h+1}. Divide it by G_{h+1}.
The resulting constant is an integer and a unit modulo
D_{h+1}, since

    T_{h+1}/G_{h+1} ≡ B_{h+1} y_{h+1} modulo D_{h+1}

and both factors on the right are units by (5) and primality.
Here h<l, and the constant is independent of b_h. Thus b_h
lies in at most one class modulo G_{l+1}/G_{h+1}≥d^(ω/2).
Its harmonic sum above the displayed lower bound is at most

    O(L d^(−ω/2) + exp(−c_ω L^(1−2u))).

Sum U+1≤2U harmonically over the other b_i and the choices of
h, l and s_i. The losses beyond X/d have log
O(L^(c+u)+L^u log L), absorbed because 3u+c<1. This proves
the required saving for (10).

## Rows near and below the modulus

To finish, take ε>0 arbitrarily small, and a fixed σ as above.
Choose 0<η<σε/8 and then 0<α<min(ε,η/4). All the preceding
estimates use these fixed constants. Distinct rows below
d^(1−η) cost O(d^(1−η)L) per d, negligible upon summing
because d≥e exp(−H^a₁) and τ(e)=e^o(1).

Rows in [d^(1−η),d^(1+η)) form disjoint chains since two
children in this range are impossible. In each chain the
product of multipliers down to its last row is ≤2d^(2η).
Thus all payments to tiny primes before the last row cost
at most 2ηL+log 2. For the last row x use distinctness.
Among all x≤d^(1+η) the number with S(x+1)≥d^ε is at most

    O(d^(1+η−σε+o(1))),

by summing over supported divisors Q≥d^ε with weight
(d^(1+η)+1)/Q. These rows have negligible total cost. All
other chains cost O(εL) each. Across the forest the sum of
logs at the first entries to these chains is at most
log(r^e+1)+log 2 by cancellation, since they are disjoint
and form an antichain. Hence the total cost is O(ε e log r)
plus negligible terms. Letting ε tend to zero proves (2)
and its extension under (3).

**Finite control for (8).** For primes p≤31 and D=1,p,p²,p³
I tested each 0≤a<min(D,500) coprime to D, with s=gcd(a+1,D).
For every compatible nonzero residue y I enumerated b=1,…,p
and counted the next compatible nonzero residues w with
s b w−1≡y modulo p. When p|D/s this uses the prescribed residue
in (5) for unit b only. Multiplying the total by the old
normalisation denominator divided by the new one gave p−1
in every test. There were 6,236 cases with p|D/s, 23 with p
leaving the modulus and 149 with p∤D. The checks concern the
local transition only.
