# A descending tree or very large dyadic parts, at individual simple primes

Let n be unitary perfect, e_r=ν_r(n), v(r)=ν₂(e_r) at each prime
divisor, and h(p)=log log p with natural logs. A simple prime is
an odd p with e_p=1. A descending edge r→q means that q is an odd
prime smaller than r and q divides r^{e_r}+1. It automatically
divides n by the defining identity for unitary perfection.

The results here are unconditional written deductions. They apply
to the additive abundance at **individual** simple primes. There is
no size bound on n. Compared with [Order4](Order4.md), we use all
roots of a power congruence and rule out mergers inside a tree.

## The estimates

Fix an integer D≥2 and 0<β<1/D. Outside a set E of primes with

    Σ_{p∈E, p≥T} 1/p ≪_{D,β} (log T)^(−c),                       (1)

for some c>0, every simple prime p of every unitary perfect n
admits the following tree.

* It starts at p, has D available steps, and all edges descend.
  All its vertices are distinct, including those on different branches.
* At every vertex r at depth less than D either v(r)>(log p)^β
  and the branch may stop, or the tree has at least c h(p)
  distinct children there. The root always branches.

Thus if there is no descending path of D edges from p, there are
at least c h(p) distinct descendants r within D−1 steps satisfying

    2^floor((log p)^β) | e_r,       q ≡ 1 mod 2^(v(r)+1)         (2)

for **every** odd prime q dividing r^{e_r}+1, including outputs
larger than r. Indeed take the children of a deepest branching
vertex. The congruence follows from ν₂(ord_q(r))=v(r)+1.
More generally, if early stopping is impossible before level j
and no path reaches D, there are at least floor(c h(p))^j
distinct such descendants.

There are two growing-depth variants with (1), changing c.

* For any fixed A>0 the threshold for v(r) may be h(p)^A, with
  depth at least c_A h(p)/log h(p) and branching at least
  c_A log h(p).
* For any fixed nonnegative integer V and fixed integer B≥2
  the threshold may be V, with depth at least c_{V,B} h(p)
  and branching at least B.

In particular any part of the abundance from simple primes p≥T
failing the respective tree condition is O((log T)^(−c)), since
log(1+1/p)≤1/p. The exceptional set can be chosen independently
of n. For the tail over all full powers ≥T, the further cost of
exponents ≥2 is O(1/√T) by separating bases at √T.

## Prime distribution needed for the targets

Write t(x)=log log x and w(Q)=Σ_{q∈Q}1/q over primes. For a
power of two M≥2 with log M≤(log x)^(1−δ), fixed 0<δ<1, we use

    θ(x;M,1) = (1+o(1)) x/φ(M)                                  (3)

uniformly. Here θ counts primes with log weights. To check the
range, use [Gallagher's theorem, Theorem 28.16 in the linked
notes](https://personal.science.psu.edu/rcv4/Vol3/Vol3.pdf#page=247)
with Q=exp((log x)^(1−δ/2)) and fixed sufficiently large κ.
Then log x/log Q tends to infinity, and the total character
error in that theorem is o(x) even in the exceptional case.
The possible exceptional primitive character cannot have
conductor dividing M for large x. Indeed every real character of
a power of two factors through 8, since every unit 1 mod 8 is a
square modulo every higher power of two, by lifting. The finitely
many primitive L-functions involved are nonzero at 1. Restrict
the total error to conductors dividing M, using the unique lift
of each primitive character and noting that only the prime 2
can be removed. Character orthogonality proves (3).

For an interval I of primes defined by a≤t(q)<b, b−a≥1, in
the same uniform range throughout, partial summation gives

    2^v w({q∈I : q≡1 mod 2^(v+1)}) = (1+o(1))(b−a),              (4)
    2^v Σ_{q in this progression in I} (log q)/q ≪ exp b.

The endpoint errors in the first estimate are O(exp(−a))
after multiplication by 2^v. We use only intervals with a→∞.

## The sieve with every root

Consider source primes r in [Z,2Z) restricted to r≡1 mod M
for a power of two M≥2. The target set Q is a subset of the
primes in an earlier interval I as in (4), congruent to
1 mod 2^(v+1). The upper endpoint b of I satisfies
b≤t(Z)−G, for a sufficiently large absolute constant G.
All moduli M and 2^(v+1) used below are in the range of (3)
at the smallest prime scale under consideration.

Call q a hit when r^{2^v}≡−1 mod q. There are exactly 2^v
distinct nonzero classes giving a hit, by cyclicity. For any
integer B≥1 and fixed 0<ρ<1 the count of sources with fewer
than B hits is

    ≪ Z/(M log Z) · (1−ρ)^(−B) exp(−ρ 2^v w(Q)).                 (5)

Here the full 2^v cancels the scarcity of the progression in (4).
The applicability to r with v(r)=v follows from e_r/2^v odd.

For completeness, write r=1+Mm and sieve m on its interval of
length N=Z/M. At each odd prime ℓ≤Z^κ₀, for a small fixed κ₀,
forbid the class giving r≡0. At any chosen subset Q' of Q
also forbid the 2^v hit classes. Increase G so Q lies below
the cutoff. Let g(ℓ) be the number forbidden divided by ℓ
and extend multiplicatively on squarefree products of the
sieving primes. No g(ℓ) equals 1. By (4) and Mertens,

    Σ g(ℓ) log ℓ ≪ κ₀ log Z + exp(−G) log Z.

Choose κ₀ small and G large so the sum is ≤(log z)/2 with
z=Z^(1/16). This choice is uniform even as v grows.
Put f(ℓ)=g(ℓ)/(1−g(ℓ)) and extend on the same products.
Then F=Σ_{d≤z} f(d) is at least half the unrestricted product
∏(1+f(ℓ)), by Markov's inequality for log d under the product
weights. The sum includes 1.

To see the error bound directly choose sieve weights by

    Σ_{d≤z, u|d} λ_d g(d) = μ(u) f(u)/F,       u≤z,

on this squarefree support. Inversion gives λ₁=1 and
|λ_d|≤1/g(d)≤d. Squaring the divisor sum of the λ_d over
simultaneously forbidden classes bounds the count avoiding all
classes. The main term is N/F, by the identity

    g(lcm(d,e)) = g(d)g(e) Σ_{u|gcd(d,e)} 1/f(u).

The interval-counting error for a pair d,e is at most de before
weights, hence O(z⁶) in total. Consequently the count is

    ≪ Z/(M log Z) exp(−2^v w(Q')) + O(Z^(3/8)),

using Mertens and the extra ratio 1−2^v/(q−1) at q∈Q'.
The error is absorbed since M=Z^o(1) and 2^v w(Q')=O(t(Z))
by (4). Keeping each target independently with probability ρ,
a source with fewer than B hits avoids every kept hit with
probability ≥(1−ρ)^B. The averaged exponential is at most

    exp(−ρ Σ_{q∈Q} (1−exp(−2^v/q)))
       ≤ exp(−ρ 2^v w(Q)+o(1)).

Indeed Σ_{q∈Q} (2^v/q)²=o(1) uniformly by the lower endpoint
and the modulus range. This proves (5).

## Successive levels

Work first in a band X≤p<2X, h=t(X). Choose D intervals
I₁,...,I_D of decreasing t, with respective widths L₁,...,L_D
at least 1, all lying below h. Leave gaps ≥G+2 between them
and below h before I₁. Allow v=0,...,V at non-root sources.
Mark all primes in I_D as good. Working backwards, a prime r
of I_i is good if for **each** allowed v it has ≥B hits in
the good primes of I_{i+1} congruent to 1 modulo 2^(v+1).
This definition is independent of n.

Suppose for every 0≤u≤V that the good primes in I_{i+1}
congruent to 1 mod 2^(u+1) have weight at least
(1−ε)L_{i+1}/2^u. In I_i use (5) with M=2^(u+1), summing
over v and dyadic bands meeting the interval. Then the weight
of bad primes of this progression is at most

    C L_i 2^(−u) (V+1) (1−ρ)^(−B) exp(−ρ(1−ε)L_{i+1}).           (6)

Indeed Σ 1/log Z over these bands is O(L_i). The constants are
uniform. By (4) the induction goes through if the factor after
C L_i 2^(−u) is at most ε/(2C). No error is accumulated across
levels, because the good weight condition is re-established at
each step. For the root only v=0 is needed, so by (5) its
exceptional weight in [X,2X) is

    ≪ (1−ρ)^(−B) exp(−ρ(1−ε)L₁)/log X.                            (7)

Every nonexceptional simple root now expands by actual payments
until level D or v(r)>V. Membership of the children in n follows
successively. We check distinctness separately below.

For the fixed D case take β<β'<1/D, V=floor(exp(β' h)).
Choose s>0 small enough that D(β'+s)+s<1. Take L₁=s h,
L₂=...=L_D=(β'+s)h, with the bottom endpoint at least
(β'+s)h. These fit for large h. The progression range (3)
holds for some fixed δ>0 since β'<β'+s. Choose ε small and
ρ close enough to 1 that ρ(1−ε)(β'+s)>β'. Then B=floor(c h)
with a sufficiently small fixed c>0 makes (6) sufficient and
(7) at most O(exp(−c' h)/log X), for some c'>0. The slack in
β' absorbs the change from X to p.

For the first growing-depth version take V=ceil((2h)^A),
ρ=1/2, ε=1/4, L₁=h/8 and every other width C_A log h.
Taking C_A large, B=floor(log h) works in (6). Pack as many
levels as possible above h/4 allowing the gaps. For the last
version use the same choices except that V,B are fixed and
the later widths are a sufficiently large constant depending
on them. Again (7) has the exponential saving in h. Throughout,
the lower endpoint is ≥h/4 in these two versions.

## Excluding all collisions

Enlarge the possible edges to include a hit at any 0≤v≤V
between consecutive levels, regardless of n or goodness.
Modulo a given child q the parent lies in at most R=2^(V+1)
residue classes. If two different paths from the root to the
same level first meet again, take their common initial segment
and two internally disjoint paths from the split to this
meeting prime q. Different levels are in disjoint intervals.
There are O((D+1)³) shapes, each with at most 2D edges.

Fix q first. For any fixed child s the sum of reciprocal
weights of possible parents in their interval is ≪R log(2X)/s,
by summing over integers in these classes, all larger than s.
For two distinct fixed children s,t replace this by
O(R² log(2X)/(st)) using the Chinese remainder theorem. The
gap between levels ensures the candidate parent exceeds st.
These estimates apply also at the root with its band.
Summing upwards first from the split to the root for a fixed
split prime gives an upper bound (C R log(2X))^j divided by
that prime if there are j edges above the split. Sum the
split prime with the two-child estimate, and continue down
the two branches using the one-child estimate. The two
denominators at the meeting are both q. Thus the total root
weight admitting any collision is at most

    O((D+1)³) (C R log(2X))^(2D) Σ_{q≥Y} 1/q²,                    (8)

where Y is the smallest endpoint. This is o((log X)^(−10)).
Indeed log Y≥exp((β'+s)h) in the fixed case, while the logarithm
of the prefactor is O_D(exp(β'h)+h). In the growing cases
log Y≥exp(h/4) dominates any fixed polynomial in h. Discarding
these roots gives genuinely distinct vertices in the resulting
tree. Summing (7) and (8) over dyadic bands proves (1).

## Requiring high multiplicities as well

Fix 0<η<1. Allow an extra exceptional set depending on n with
the bound (1). In all three tree estimates **each edge r→q
can require at least r^(1−η) distinct suppliers of q in the
dyadic band containing r**. For the root we may count just
simple suppliers. Thus e_q≥r^(1−η). To see this, enlarge G
so all the potential children from [Z,2Z) lie below Z^(η/3).
In that band discard each actual supplier paying a child
with fewer than (2Z)^(1−η) suppliers in the band, using just
simple suppliers for the root case. This costs
O(Z^(1−2η/3)) primes by summing the counts over children.
For internal vertices declare discarded suppliers bad in the
backwards induction. This extra weight is negligible even
relative to L_i/2^u in (6), by the modulus range. The
root loss is smaller than the bound in (7).

There is a second version with multiplicities measured at
the **original** root scale throughout the tree. Fix A>0.
Outside simple primes of reciprocal weight O_{A,η}(h(T)^(−A))
above T, in a set allowed to depend on n, we can require all
the following simultaneously.

* Every non-root vertex receives more than X^(1−η) payments
  from distinct simple primes in the root band [X,2X).
* The root has ≫h children. The depth available is
  ≫h/log log h, with ≫log log h children per internal vertex
  thereafter and no mergers.
* Early stopping is allowed only at r with
  2^{v(r)}≫_{A,η} h/log h.

Here h=t(X). We may also keep the preceding requirement at
each edge. For the proof set y=X^min(η/3,κ₀). Among odd
primes ≤y let R be the targets with more than X^(1−η)
distinct simple suppliers in the band. If the weight outside
R up to y exceeds C_A log h, discard the whole simple band.
Indeed those paying any excluded target cost
O(y X^(1−η)) primes. Others avoid every such target, and the
same sieve as in (5) with one extra forbidden class gives
O(X h^(−C_A)/log X) survivors. Take C_A>A+3.

For the remaining bands use the previous construction, now
allowing only primes of R at all non-root levels. Increase
G so these levels lie below y. Take V maximal with
2^V≤c h/log h for a sufficiently small fixed c>0. Fix
ε=1/4, ρ=1/2. Keep the top interval of width h/8, then
pack equal widths L=C' log log h above h/4 with the required
gaps. Discard any interval of width L where the missing
weight exceeds εL/(4·2^V). Their total width is at most
4 C_A 2^V log h/ε, an arbitrarily small fraction of h by
choice of c. The top interval meets the same requirement
with its own width. Hence ≫h/L levels remain. In each
progression u≤V the weight missing from R is ≤ε/4 times
the nominal weight L_i/2^u. Start the last level with just
its members of R and apply (6) on the retained levels,
using B=floor(log log h). Since V=O(log h), taking C'
large makes the relative sieve loss o(1). The induction
still holds, including the small supplier deletions above.
At the root use (7) with a separate B₀=floor(c' h) for
sufficiently small c'>0. Formula (8) is unchanged, and
summing the excluded bands proves the assertion.

An optional **conditional** refinement uses the Dedekind zeta
ERH input of [OrderSpread3](OrderSpread3.md). Restrict roots
and root-band suppliers to simple binary seeds p|2^a+1, where
a=ν₂(n). Require also that every vertex q below the root
divide ord_p(2) for more than X^(1−η) such seeds in the
band, so q|a. In the definition of R add this witness test,
reducing the cutoff exponent to at most 1/400. Choose one
failed test at each excluded target, discard its witnesses,
and use (13) of OrderSpread3 on those avoiding all chosen
tests. This replaces h^(−C_A) by O(h^(−C_A)(1+log h)),
still summable with the stated loss. All subsequent steps
use only the bound on the missing weight of R.

## What shallow paths cost at the immediate recipients

The tree result allows early stopping several levels below p.
There is a separate estimate forcing high dyadic parts among the
**immediate** recipients even then. Fix D≥3 and A>0. Uniformly
in n, outside simple primes of reciprocal weight O_{D,A}(h(T)^(−A))
above T, every simple prime p satisfies the alternative below.
Put h=h(p), k=D−2 and U=(h/log h)^(1+1/k). Either p has a
descending tree of D full levels, all vertices distinct and
at least c_D h children per vertex before the final
level, or both bounds below hold. Sum over the distinct odd
primes q|p+1.

    Σ min(2^{v(q)},U) ≫_{D,A} h (h/log h)^(1/k),
    Σ min(v(q),h)     ≫_{D,A} h log^{∘k} h.                       (9)

Here log^{∘k} denotes k iterations. The exceptional set in (9)
may depend on n. For D=2 the direct conclusion from (1) is
stronger, since all early stops are immediate.

To prove (9), again work in a band [X,2X) with h=t(X).
Take the D intervals as before, now of equal width λh for
a sufficiently small fixed λ=λ_D>0 and above h/4. Put

    W=floor(log₂(h/(C log h))),

with C large in terms of D,A. Choose any sequence of integers
u₀=0, 0≤u_i≤W for 1≤i≤k, and u_{D−1}=ceil(h³).
For each 1≤i<D and each 0≤j≤u_{i−1} take the primes in I_i
congruent to 1 modulo 2^(j+1). Let S_{i,j} consist of those
amongst them which divide n and satisfy v(q)≤u_i. First
suppose no pair i,j satisfies

    w(S_{i,j}) < λh/(2·2^j).                                     (10)

We can then build D−1 levels beginning in S_{1,0}. Take
B=ceil(c_D h) for a sufficiently small c_D>0 and start with
all primes of I_D available.
For each v≤u_{D−1} test the
progression 1 modulo 2^(v+1) there. By (4) and (5) with
ρ=1/2, the total weight lost in each S_{D−1,j} by requiring
at least B such hits for every v is at most

    O((1+h³) h 2^B exp(−λ h/4)).

Proceed upwards, keeping in each S_{i,j} the primes with B
or more hits in the surviving part of S_{i+1,v} for every
v≤u_i. This particular target set has weight at least
λh/(4·2^v). By (5) the loss is at most
O((1+W)h 2^B exp(−λ h/8)), which is o(1) since c_D is small.
Thus at least half of each S_{i,j} survives. Applying (5) to
the simple root with v=0 gives B surviving children in S_{1,0},
except for root weight
O(exp(−c_D h)/log X). The collision estimate (8) with V=ceil(h³)
discards a further negligible weight. The required full tree
follows.

If instead (10) holds for a pair i,j, the complement of S_{i,j}
within the chosen progression in I_i has weight
≥λh/(3·2^j)≥λh/(3·2^{u_{i−1}}) by (4).
Apply (5) at the root with v=0, ρ=1/2. Except for root weight
O(h^(−A−2)/log X) after increasing C, at least
c_D h/2^{u_{i−1}} primes in that complement divide p+1.
Every such prime divides n and hence satisfies v(q)>u_i.

For the first bound of (9) take u_i=floor(iW/k) for i≤k.
Every step through k gains a factor at least 2^(W/k−1).
At the last step the cap U itself is at least 2^(W+W/k).
For the second bound put m=c_k log^{∘k} h with c_k sufficiently
small and take u_i=floor(m 2^{u_{i−1}}) for i≤k. These values
are ≤W. Indeed for k=1 this is immediate. For k≥2, starting
with m≤(1/4) log^{∘k} h, induction gives
u_i≤(1/4) log^{∘(k−i+1)} h, since at each further step
m 2^{u_{i−1}} is of smaller order than the next iterated log.
Every step through k then costs ≥m 2^{u_{i−1}} per recipient,
and h≥m 2^W at the last. This proves both inequalities in
the band. Summing over bands gives the stated exceptional
weight.

## What remains

The theorem forces many ordinary payment descendants or exponents
with large powers of two. It gives no upper bound for either
quantity across all unitary perfect numbers. In particular
the loss in (1) controls the part failing the tree condition,
and need not control the whole escaping tail.
