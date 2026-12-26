# Long chains inside the common targets

Let n be unitary perfect, a=ν₂(n) and e_r=ν_r(n). Use natural
logarithms except for explicitly indicated base 2. Write

    w(S) = Σ_{r∈S} 1/r,       v(r)=ν₂(e_r),       d(r)=ν₂(r−1)

for sets of odd prime divisors and their individual members.
Between such primes r>q consider two different relations

    payment       q | r^{e_r}+1,
    order         q | ord_r(2).

The second relation alone makes no claim that r divides 2^a+1.
A payment and an order link from r to the same q are impossible
because q|r−1 implies r^{e_r}+1 ≡ 2 mod q.

## Results

Suppose a fixed positive reciprocal mass of simple primes escapes
to infinity. By [CommonSupply](CommonSupply.md) there are bands
[X,2X) with h=log log X tending to infinity containing at least
X/((log X)h²) such primes. Take κ=1/400. For any fixed 0<η<1
there is a set R of odd primes ≤X^min(κ,η/2) with

    w(R) ≥ h − O_η(log h)                                        (1)

each receiving payments from more than X^(1−η) distinct simple
primes of this band. Indeed discard all simple primes paying
any target up to the cutoff with at most X^(1−η) witnesses.
This costs O(X^(1−η/2)) primes. The two-residue upper sieve
excluding the remaining forbidden shifts bounds the survivors
by O(X exp(−W)/log X) where W is the reciprocal weight of the
targets with too few witnesses. Thus W≤2 log h+O(1). Mertens
gives (1). In particular all these r have e_r>X^(1−η).

If the escaping mass is from simple **binary seeds** p|2^a+1,
under the Dedekind zeta ERH input in [OrderSpread3](OrderSpread3.md),
we may take R to consist of the **shared** targets there. Each r
also divides a and divides ord_p(2) for more than X^(1−η) seeds
of this band. Only the conclusions using order links or shared
targets require the prime-ideal input.

Fix a positive integer B. Depth zero requires just a vertex.
Depth j requires at least B distinct smaller successors of depth
j−1 for each relation being required. Successors of different
parents may coincide. Every path descends strictly.

1. For orders alone, R has depth ≫_B h. In fact a set of roots of
   weight ≫h supports this depth. All but an exponentially small
   fraction in h of the simple primes in the band have B payment
   links and B order links into these roots.
2. If the simultaneous depth for payments and orders on R is
   less than D, for 1≤D≤h, then

       w({r∈R : v(r)<d(r)}) ≪_B D [1+log(h/D)]².                (2)

   The same conclusion holds unconditionally given the analogous
   depth bound for payments alone, on the payment targets in (1).
   In particular sublinear depth forces v(r)≥d(r) outside weight
   o(h). For every such r **all** odd output primes q of r,
   including those outside R, satisfy d(q)>d(r). Indeed
   ord_q(r) divides 2e_r and does not divide e_r, so has
   2-adic valuation v(r)+1.
3. For any fixed D≥1, depth less than D forces

       (1/h) Σ_{r∈R} min(v(r),log₂ h)/r ≫_{B,D} log^{∘D} h,     (3)

   where the superscript means D iterated natural logarithms.
   Along a subsequence a positive fraction of the reciprocal weight
   must have v(r) tending to infinity. For the mean of the largest
   power of two dividing e_r, capped at h, there is a uniform
   depth trade-off. Write M = (1/h) Σ_{r∈R} min(2^{v(r)},h)/r.
   For fixed D the bound is

       M ≫_{B,D,η} (h/log h)^{1/D}.                              (4)

   For varying depth, roots of depth ≫_B log h / log(2+M)
   exist whenever this ratio tends to infinity. These assertions
   also apply to payments alone without ERH.

Thus arbitrarily long paths are forced if the weighted distributions
of v(r) are tight. Simple seeds themselves have v=0. The issue
is the valuations of the exponents on the heavily paid targets.

## A uniform estimate for too few links

Take a dyadic band [Z,2Z) and any set Q of odd primes ≤Z^κ.
For payments fix an integer v≥0 and suppose every q∈Q is 1
modulo 2^(v+1). For each q fix one residue of multiplicative
order 2^(v+1) modulo q. Any prime r in this residue pays q
whenever v(r)=v, since e_r/2^v is odd. Avoiding all prescribed
residues has prime count

    ≪ Z/log Z · exp(−w(Q))

by the [two-residue Selberg sieve](../uniform1052/Suppliers.md#obtaining-the-medium-prime-factors).
It forbids zero as well as the chosen nonzero class. The bound is
uniform in v and in the residue choices. For order links no
dyadic condition is needed. By (13) of OrderSpread3 with base 2
and ε=1/4, the number of primes avoiding every order test is

    ≪ Z/log Z · exp(−w(Q)/2).

Keep each target independently with probability 1/2. For a prime
with fewer than B hits the probability of avoiding every kept
test is ≥2^(−B). Averaging the bounds, and using
(1+exp(−1/(2q)))/2 ≤ exp(−c/q) for an absolute c>0, gives

    weight of primes with fewer than B hits
        ≪ 2^B exp(−c w(Q))/log Z.                               (5)

For the payment application we only count r of the given v.
One may also take Q from all earlier bands and then use only
q≤Z^κ in (5), changing the implicit constant because
Σ_{Z^κ<q<Z}1/q = O_κ(1). We always retain just the small
successors when applying (5).

## Keeping many viable starting vertices

Let S be any subset of R with K=w(S) sufficiently large. For
orders alone S is arbitrary. For payments or both relations,
assume a common v(r)=v on S and d(r)>v. We prove that roots
of total weight ≫K have depth at least

    floor(c₀ K / (B+1+log(H/K))),       H=h+C                    (6)

for an absolute c₀>0 and a fixed large C ensuring H≥K.
The constants can be chosen independently of v.

Group consecutive dyadic bands in increasing order, ending a
block as soon as its S weight reaches 1. Each complete block
has S weight at most 2, by the trivial bound for one band.
Discard the last incomplete block. The sum of 1/log Z over
all the dyadic bands is O(H), so at least c₁K complete blocks
have sum of 1/log Z at most C₁ H/K, for absolute c₁,C₁>0.
Retain these blocks and number them in increasing order.
Use only vertices of S in retained blocks.

Write S_j for the vertices supporting depth j there. Let
L=ceil(C₂(B+1+log(H/K))). We claim that in the retained
blocks numbered i>jL the total weight missing from S_j,
relative to the retained vertices, is at most 1. This is
true for j=0. For a band in block i>jL, the preceding blocks
numbered above (j−1)L contain weight at least
i−1−(j−1)L−1 in S_{j−1} by induction. Use these as Q in (5).
The loss in block i is at most

    C₃ 2^B (H/K) exp(−c(i−(j−1)L)),

including both tests if necessary. The geometric sum for i>jL
is ≤1 by choosing C₂ large. This proves the claim. Taking
jL at most half the retained block count proves (6).

With S=R this proves the order assertion in part 1. For the
initial simple primes use (5) twice on the band [X,2X), with
v=0 for payments and the surviving roots as targets. The
exceptional fraction is O_B(h² exp(−c' h)).

For (2) apply (6) to S_v={r∈R : v(r)=v<d(r)} separately.
If the stipulated depth is less than D, each such set has
weight O_B(D(1+log(H/D))), by treating K≤D trivially and
using log(H/K)≤log(H/D) otherwise. Sum over
0≤v<m=ceil(log₂(H/D)). The rest are all 1 modulo 2^m and
have total weight O(1+H/2^m)=O(D). To check this upper
bound put M=2^m. Up to M² sum over integers 1+jM with j≥1.
In each higher band sieve r=1+jM for primality, excluding
one class at odd primes up to (Z/M)^(1/100). This gives
O(Z/(M log Z)) primes since Z≥M² and M is a power of 2.
Summation proves the required bound and (2).

## Bounded depth drives valuations to infinity

Fix D≥1. Choose D+1 intervals I₀,...,I_D of primes, in
decreasing size, by taking disjoint subintervals of [h/4,h/2]
on the log log scale, each of length ≫_D h, separated by
gaps ≫_D h. Thus every prime in the next interval lies below
Z^κ for every band meeting the preceding interval. For
0≤u≤(log₂ h)/2, the primes in I_i congruent to 1 modulo
2^(u+1), with u integral, have weight ≫_D h/2^u.
This follows by partial summation from
[Siegel–Walfisz](https://arxiv.org/pdf/1607.06625#page=1).
The moduli here are ≤2√h and even the smallest endpoint
has logarithm ≥exp(h/4). Removing primes outside R costs
O_η(log h) by (1), negligible uniformly in this range.

Set A=h^(−1) Σ_{r∈R} min(v(r),log₂ h)/r and U_{−1}=0. Define

    U_i = ceil(C_D (A+1) 2^{U_{i−1}}),       0≤i<D.

Suppose U_{D−1}≤(log₂ h)/2. In I_i retain members of R
congruent to 1 modulo 2^(U_{i−1}+1), and, for i<D, require
v(r)≤U_i. The latter exclusion costs ≤Ah/U_i. Choosing C_D
large leaves weight ≫_D h/2^{U_{i−1}}≥c_D√h at each level.

Start at I_D and work upwards. Given viable targets in the
next interval of weight ≥c_D√h/2, apply (5) for each possible
v of the current level and for orders if required. The total
loss in this interval is O_{B,D}(h(1+log h) exp(−c_D'√h)),
since the sum of 1/log Z is O(h). Thus the same lower bound
on viable weight holds at every step. This supplies depth D.
If depth D fails then U_{D−1}>(log₂ h)/2. For fixed D the
recursion is bounded above by D−1 successive exponentials
applied to C_D'(A+1), increasing the constant if necessary.
Taking D−1 logarithms gives (3).

For the stronger distributional statement, pass to a subsequence
where the weights w({r∈R : v(r)=j})/h converge for every fixed
j. Their limits sum to at most 1. If they sum to 1, choose
fixed U_i successively so that the limiting fraction above U_i
is smaller than half the lower bound for the fraction of
eligible targets at level i given U_{i−1}. The same interval
argument now supplies depth D for all large indices. Hence the
sum is strictly less than 1. By a diagonal choice of a slowly
growing cutoff, a positive fraction of the weight lies above
that cutoff, as claimed.

## The mean of the dyadic parts

For (4) take the same intervals and instead use

    L = ceil(log₂(C_D (1+M))),       U_i = (i+1)L.

Whenever 2^{U_i}≤h the cost of excluding v(r)>U_i is
≤Mh/2^{U_i}, at most a
small constant times h/2^{U_{i−1}}. The progression estimate
remains uniform even for 2^u≤h, since the modulus is ≤2h.
If 2^{DL}≤h/(C' log h), the available weight in each interval
before losses is at least c_D C' log h. Take C' large in terms
of D, B and η. This absorbs the O_η(log h) missing weight in
(1), and (5) then loses o(1) over all bands and all v≤U_i.
Depth D follows. Thus failure forces 2^{DL}>h/(C' log h),
which implies (4).

For varying D let L=ceil(log₂(C(1+M))) with a large absolute C
and take D=floor((log₂ h)/(2L)). Suppose D tends to infinity.
Use 2(D+1) separated intervals of lengths and gaps ≍h/(D+1)
inside [h/4,h/2] on the log log scale. At least D+1 intervals
have Σ min(2^{v(r)},h)/r over their members in R at most Mh/(D+1),
by disjointness. Use those intervals in decreasing order.
The same uniform progression estimate gives initial weight
≫h/((D+1)2^{U_{i−1}}) before the exclusions, uniformly by
partial summation. The local moment bound makes the loss from
v(r)>U_i at most a small fraction of this. The remaining
weight is ≫√h/(D+1) even after removing primes outside R.
Since D=O(log h), the exponential tail (5) remains sufficient
to connect the levels. This proves the claimed depth bound.

## Remaining gap

There is no bound here on the depth of a unitary perfect payment
graph, or on its exponent valuations. The argument forces paths
and allows branches to merge. Requiring every pair of vertices
on a path to be linked would put later candidates in a common
progression modulo each earlier target. Their available reciprocal
weight can then shrink by a factor comparable to the modulus.
The path proof does not support such a strengthening. These are
written necessary conditions, with no full formal verification.
