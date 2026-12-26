# Large distinct second recipients from escaping abundance

Use natural logarithms. Fix 0<λ<1. For sufficiently small fixed δ>0 put

    L = log(1/δ),     α = (1−λ) log log L / L.

There is an absolute c>0 such that, for all sufficiently large T,
a unitary perfect n with

    Σ_(odd p dividing n, p^e_p ≥ T) log(1+1/p^e_p) ≥ δ,     e_p = ν_p(n),

has the following configuration in one band [X,2X), X=T·2^j,
j≥0. There are floor(T^α) groups, each consisting of

* a prime q>T^α and a prime r>T^α dividing q^k+1, where k is
  the largest power of two dividing e_q,
* ceil(T^(cδ)) simple primes p in the band, all paying q, i.e.
  e_p=1 and q divides p+1.

All vertices are distinct, even across roles and groups. Any prescribed
list of at most T^α primes may be avoided. The unitary identity makes
e_q at least the group supplier count and ensures r divides n.

This trades some of the first-recipient exponent in
[Order10](Order10.md#escaping-abundance-forces-many-disjoint-groups-of-suppliers)
for control of distinct second recipients as in [PowerPaths](PowerPaths.md).
The new point is a smoothness bound uniform over the choice of dyadic
exponent at each prime. No conjectural input is used.

## A uniform estimate for the middle primes

Fix 0<η<λ/10, put ρ=η/20, and take y large and a set R of at most y odd primes of arbitrary sizes.
Call an odd prime q restricted if for some k=1,2,4,8,… all odd
prime factors of q^k+1 belong to R. Write w=log W/log y. For w at
least a constant w₀ depending on η the count of restricted q in [W,2W)
is at most

    O(W/log W) exp(−b w log w) + O(W/y² + y³ log W),                (1)

with b=1−η/2. Constants in this proof may depend on η.

Indeed take D the least power of two ≥4 ceil(y). For k≥D use
[the two-prime detection proof](PowerPaths.md#large-powers-of-two-by-detecting-the-exponent)
with B=ceil(y), costing O(y³ log W) over all these k. For smaller
k discard witnesses having a prime-power block r^ν_r(q^k+1)>y⁴.
For each r in R or r=2 use the first power exceeding y⁴. There are
at most k roots modulo that power, by cyclicity for odd r and by
direct inspection at 2. Since Σ_(k<D) k<D over powers of two, this
costs O(y²(W/y⁴+1)).

For a remaining witness retain each entire prime-power block
independently with probability (1−2ρ)/k, and let A be their product.
The mean of log A is (1−2ρ)log(q^k+1)/k, equal to
(1−2ρ)log W+O(1). Its variance is at most 4 log y times its mean.
Thus for w₀ sufficiently large, with probability at least 1/2,

    W^(1−3ρ) ≤ A ≤ W^(1−ρ).

Put s=log w/((1+ρ) log y). For the moment assume s≤ρ/3. Use the
multiplicative function g_s given by g_s(1)=1 and
g_s(r^i)=r^(is)−r^((i−1)s) at prime powers. Since Σ_(d|A) g_s(d)=A^s,
taking expectations gives

    Σ_(d|q^k+1, 1<d≤W^(1−ρ)) g_s(d) ((1−2ρ)/k)^ω(d) ≥ W^((1−3ρ)s)/2 − 1.

Here ω counts distinct prime factors. Every prime in the sum belongs to J=({2}∪R)∩[2,y⁴].
For each d the number of primes q is O(k^ω(d) W/(φ(d) log W)),
by the root bound, CRT and Brun–Titchmarsh. Thus the sampling weight
cancels the cost of the roots. To sum over k, if d has an odd
prime factor r, the order of q modulo r must be 2k, allowing at
most ν₂(r−1) choices. If d is a power of two, the single possible
residue at each k costs only one class and Σ_k 1/k=2.

Write a_r=Σ_(i≥1) g_s(r^i)/φ(r^i) ≪ (r^s−1)/r. The total weighted
sum over q,k is therefore at most a multiple depending only on η of

    (W/log W) (1+Σ_(odd r in J) ν₂(r−1) a_r) ∏_(r in J)(1+a_r)
       ≤ (W/log W) exp(O(w)).

For the last inequality use Σ_(odd r≤z) ν₂(r−1) log r/r ≪ log(2z),
proved by summing Brun–Titchmarsh over powers of two in
[PowerPaths](PowerPaths.md#small-powers-of-two), and the same
bound without the valuation. In fact integrating r^v log r/r
for 0≤v≤s against the prime weights gives the crude bound
O(y^((1+ρ)s)−1) through y^(1+ρ) by replacing r^v with y^((1+ρ)v).
Above this cutoff the sum over J costs O(y log y / y^((1+ρ)(1−s)))
even with the valuation, by cardinality. This is bounded. Since
(1−3ρ)/(1+ρ)>b, taking w₀ sufficiently large proves (1) in the
stated moment range. For larger w use s=ρ/3 instead. The exponential
factor in the upper bound is then exp(O(y^((1+ρ)ρ/3)))=exp(O(w)),
so division by W^((1−3ρ)ρ/3) absorbs the count in the W/y² error.

## A second smoothness estimate

In a band X=T·2^j put

    v = log X/log T,    a = (1−λ/2) log log L / L,
    y = T^(a v^(3/5)),    u = log X/log y = v^(2/5)/a.

Thus u→∞ uniformly as δ decreases, and y grows faster than every
fixed power of log X uniformly as T grows with δ fixed. In particular
u≤y eventually. Allow R to depend on the band. Let F consist of 2, all
primes ≤y and all restricted primes for R. Put

    t = (1−η) log log u / log y.

For large T this is below 1/4 uniformly. We claim

    Σ_(q≤2X, q in F) (q^t−1)/q = o(u)                             (2)

as δ decreases, uniformly for large enough T. Through y^w₀ the
elementary estimate used above gives O((log u)^w₀). Above it,
group q in intervals [y^i,y^(i+1)) for integers i≥w₀ (enlarge
w₀ to an integer). Cover each by doubling bands starting at y^i.
By (1) their total reciprocal weight is

    ≪ exp(−b i log i) + (log y)/y² + y^(3−i) log(2X).

Here each doubling band in the cover has log W≤log(2X) if truncated
at 2X. The errors multiplied by (2X)^t and summed over O(u) indices
are o(1) for large T, since u log log u=o(log y) uniformly for
large T at fixed δ. For the main terms write h=(1−η)log log u.
Then

    Σ_(i≥w₀) exp((i+1)h−b i log i)
        ≤ exp(h+O(exp(h/b'))) Σ_(i≥w₀) exp(−(b−b') i log i)
        = o(u),

where b'=1−3η/4. Indeed maximise ih−b'i log i over positive
real i and use (1−η)/b'<1. This proves (2).

The number of primes p in [X,2X) whose p+1 has all prime factors
in F and at most X^η is

    ≪ X/log X · exp(−(1−2η)(1−η)u log log u + o(u)).              (3)

Here the size restriction applies to each prime factor. Multiply
factors up to the first divisor reaching X^(1−2η). It is at most
X^(1−η). The sum of g_t over its divisors is at least X^((1−2η)t).
Use Brun–Titchmarsh for p≡−1 modulo each candidate divisor up
to X^(1−η) and sum the resulting Euler product as in (1), now
without the valuation factor and using (2). This proves (3).

## Selecting the paths

Put M=ceil(T^(cδ)), z=X/(M(log X)³), choosing c sufficiently small
and absolute. The [two-class sieve estimate in Order10](Order10.md#selecting-disjoint-suppliers)
shows that all simple suppliers paying some q>z cost at most
δ/4 in reciprocal weight summed over all bands, for large T.
Decrease c if needed so that α+cδ<a for small δ.

In each band take a maximal collection as in the claim with q≤z.
Suppose all have fewer than floor(T^α) groups. Form R from the
odd primes ≤T^α, the prescribed list and all chosen vertices
(including suppliers), retaining only odd primes. Then |R|≤y for
large T. Enlarge F above by adjoining R. This preserves (2) and
hence (3), since

    Σ_(q in R, q>y) q^(t−1) ≤ y^t = (log u)^(1−η).

Exclude from further selection primes p
in R, costing at most y/X per band. Any q≤z outside F receiving
at least M+1 remaining simple suppliers could be used for a new
group. Indeed q lies outside R and is unrestricted, so some odd
prime r outside R divides q^k+1 for the actual k attached to q.
At most one supplier must be dropped to avoid r. Thus at most
Mz=X/(log X)³ remaining suppliers pay any q≤z outside F.

It remains to bound suppliers paying some X^η<q≤z in the enlarged F.
By Brun–Titchmarsh their reciprocal cost in this band is at most

    O(1/log M) Σ_(X^η<q≤z, q in F) 1/q

since log(X/z)≥log M. Sum (1) directly in doubling bands from
X^η through z, adding y/X^η for R. The sum of 1/log W on these
bands is O_η(1). Thus the reciprocal cost is

    ≪ (exp(−b ηu log(ηu)) + y^(−2) log X
                         + y³ (log X)²/X^η) / log M.              (4)

The y/X^η term is absorbed. All other surviving primes are counted
by (3), which also holds for the enlarged F by the same proof.

Finally sum over bands with v advancing by log 2/log T. The errors
y/X and 1/(log X)³ and the last two terms of (4) sum to o_T(1)
by direct integral comparison. For (4)'s first term the sum is
at most O_η(1/(cδ)) times the integral over v≥1, plus the first
term. Since u=v^(2/5)/a, this is
O_η((cδ)^(−1) exp(−Ω_η(a^(−1)log(1/a)))) = o(δ)
as δ decreases. For (3) the measure is dv/v. Its reciprocal cost
is at most

    O_η(exp(−(1−4η)a^(−1) log log(1/a))) = o(δ),

including the first term. Both integral bounds follow by replacing
the increasing logarithmic factor in the exponent by its value at
v=1 and integrating in v^(2/5). The last equality uses
(1−4η)/(1−λ/2)>1 and log log(1/a)∼log log L.

Repeated powers cost O(T^(−1/2)) by splitting their bases at √T.
Since log(1+1/x)≤1/x, these estimates contradict the tail hypothesis.
This is a written necessary condition. It provides no upper bound
on the number of such groups in a unitary perfect number.
