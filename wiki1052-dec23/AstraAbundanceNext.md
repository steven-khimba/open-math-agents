# Reciprocal tails along an entire simple chain

Let n be unitary perfect, e_q=ν_q(n), and use natural logs. A simple
prime is an odd prime of exponent one. Each simple p has a unique path

    q → r → … → p

where q is 2 or a repeated odd prime and the rest are simple. Arrows
mean divisibility of the supplier's full power plus one. The unitary
identity gives the unique incoming edge at a simple prime. Tracing
these edges backwards strictly increases the simple prime until q is
reached. Allow r=p. Put d=ord_r(q)/2, so d|e_q, e_q/d is odd and
r≡1 modulo 2d.

There are two separate estimates. The first is a power saving for
the descendants of almost all output **by log weight** of rows with
large exponents. The second applies to all order levels, with a price
for their number. Neither restricts the length of the path or requires
abc. The estimates concern the reciprocal weight of the **last**
simple primes p, even when the first primes r are much larger.

## 1. A power saving across all sources

Fix 0<β<1, 0<η<1, 0≤κ<1 and s>0 with

    (1−η)(2(1−κ)(1−s)−1) > β.                                  (1)

Uniformly in n,

    Σ 1/p ≪ T^(−s),                                               (2)

where the sum is over all simple p≥T whose paths satisfy

    q ≤ e_q^β,       d ≥ e_q^(1−η),       p ≥ r^(1−κ).

For example take e_q≥q² and keep d≥e_q^0.9. Over the whole graph
the simple descendants p≥T with r≤p^1.2 have total reciprocal weight
O(T^(−1/16)). Indeed the left side in (1) is 81/160>1/2.

At each qualifying source q the selected order levels retain
(1−o(1)) e_q log q of the output as e_q grows, counting all copies
and all odd recipients, whether simple or repeated. To see it, put
e=e_q. At an odd recipient r the valuation is

    ν_r(q^e+1) = ν_r(q^d+1) + ν_r(e/d)

by lifting. The second terms cost at most log e altogether. For
d<e^(1−η) the first terms cost at most
τ(e)(e^(1−η) log q+log 2)=o(e log q), since τ(e)=e^o(1).
The binary payment costs at most log(q+1). This is the elementary
order deletion from [HighCutElementary](HighCutElementary.md).
The low-order remainder can still supply many small simple primes.

### Proof of (2)

For any r in the simple part of the graph, its simple children
have product dividing (r+1)/2<r. Thus the sum of logs at every
depth below r is at most log r. Also a child y has
y−1≤(r−1)/2, so there are O(log r) depths. There are consequently
O((log r)²) simple descendants including r itself.

Write u=(1−κ)(1−s). Choose v strictly between 1/2 and u such that
(1−η)(2v−1)>β. The contribution for each first r is at most

    O((log r)² T^(−s) r^(−u)) ≪ T^(−s) r^(−v).

For fixed q,d the possible r divide q^d+1 and are 1+2dk with
distinct positive k. Here q≤d since β<1−η. There are O(d)
possibilities by comparing logs with log(q^d+1). Thus

    Σ_r r^(−v) ≪ d^(−v) Σ_{k≤O(d)} k^(−v) ≪ d^(1−2v).

For each q summation over at most τ(e_q) levels costs
O(e_q^(−(1−η)(2v−1)+o(1))). This is O(q^(−1−c)) for some c>0
by (1). Summation even over all integer bases converges.

## 2. All order levels and a quadratic threshold

For each source q distribute at most one unit of weight over the
possible levels d|e_q with odd quotient, writing the weights w(q,d).
The rule can depend on n. Use any **one** such scheme throughout
the following estimate, putting W=w(q,d) along each path. Write
h=log p, L=log h. Outside a set of simple p≥T of reciprocal sum
O(1/log log T), uniformly in n and the chosen scheme,

    q d      ≥ W p/L²,
    q √r     ≥ W p/L²,
    q (r/d) (log r/log p) ≥ W p/(h L³).                           (3)

In particular choose W=1/τₒ(e_q), where τₒ counts divisors of the
odd part. Whenever q τₒ(e_q)=p^o(1), the nonexceptional paths satisfy
r≥p^(2−o(1)) and d≥p^(1−o(1)). For a direct payment r=p one needs
q τₒ(e_q)≥√p/L². Another choice is W=φ(2d)/e_q, using
Σ_{d|e, e/d odd} φ(2d)=e, by comparing degrees in the factorisation
of x^e+1. Both choices can be used at once by uniting exceptions.

### Proof of (3)

First discard all p≥T having a simple child. This costs
O(1/log log T) by the [simple-successor estimate](IndirectOrderCost.md#discarding-very-large-factors-and-simple-successors).
Briefly, in a band [X,2X), a child above X exp(−log X/(log log X)²)
gives a prime pair y,my−1 with small m, contributing
O(X/(log X (log log X)²)) possible parents by the upper sieve.
Below the threshold each y has only one parent, so the count is
smaller still. The surviving terminal primes below each r form
an antichain. Summing the child log inequality recursively gives

    Σ_{terminal p below r} log p ≤ log r,                         (4)

including p=r if terminal. This step allows one charge over all
sizes p together, in place of a separate charge at every depth.

For the first inequality in (3), a violating p has q≤p and
1/p < W log p/(q d h L²). At fixed q,d use (4) and
Σ_r log r≤log(q^d+1)≤2d log q. Thus the exceptional sum is at most

    2 Σ_q log q / (q H_q (log H_q)²),     H_q=log max(T,q).

Here the weights at q sum to at most one. For q≤T this is
O(1/(log log T)²) by Mertens. Above T partial summation of the
prime reciprocal estimate gives O(1/log log T).

For the second inequality a failure implies q≤p and r≤p².
By (4) each r has at most two such terminal p. At fixed q,d use
only r≥q. Their number is at most 2d by the same product estimate,
so Σ_r 1/√r ≤ Σ_{k≤2d} 1/√(2dk) ≤ 2. Since a violation costs
at most W/(q √r L²), the total is

    ≪ Σ_q 1/(q (log H_q)²) ≪ 1/log log T.

For the last inequality group p by H≤log p<2H, where
H=2^j log T, j≥0. A violation implies q≤p and r/d≤p.
Its cost satisfies

    1/p < W d log p/(q r log r · H (log H)³).

Use (4) once per r in this block. For fixed q,d the sum of d/r
over r/d≤exp(2H) is O(H) by r=1+2dk. Sum the weights at q
and then Σ_{q≤exp(2H)}1/q=O(log H). The block costs
O(1/(log H)²), giving the asserted tail after summation.
The factor log r/log p is needed in this argument when r may
be superpolynomial in p.

## 3. The band forced by a growing split quantile

Take the band [X,2X) from [SplitQuantile (2)](SplitQuantile.md)
when its quantile tends to infinity. Its heavily supplied bases
q satisfy q≤X^o(1), e_q≥X^(1−o(1)). Fix 0<δ<1 and 0<θ≤1.
Among simple p in this band whose source q is one of these bases,
at most

    X^(1−δ/2+o(1))                                               (5)

have both r≤X^(2−δ) and d≥e_q^θ. If e_q≤X^C for a fixed C,
the condition on d may be omitted. This is a count in the same
band, even when its own reciprocal mass is small.

Indeed for each contributing q one has e_q≤X^(2/θ) in the first
case, so in either case there are X^o(1) levels per q. At each
level the candidate count is at most both O(d) by the product
bound for r≥X and X^(2−δ)/(2d) by the progression. Their geometric
mean is O(X^(1−δ/2)). Each r has O((log X)²) descendants by the
argument for (2). There are only X^o(1) possible q. This proves
(5), extending the elementary level count in [OrderTail](OrderTail.md)
to descendants.

**Local checks.** Factoring q^d+1 for all primes q<80 and 1≤d≤16
gave 352 levels and 690 distinct odd prime incidences of exact
order 2d. The progression, product log bound, count for r≥q and
reciprocal square-root bound passed on these levels. The degree
sum was also checked for 1≤e≤500. These finite checks do not
certify the general arguments.

The heavily supplied bases are recipients of many payments from
this band. They need not be the sources of those same suppliers.
Even when they are, the first simple prime can exceed the quadratic
scale or lie in a small part of a source's log output. The estimates
do not establish a vanishing full abundance tail or finiteness.
