# Counting exceptional prime powers using the order of the base

Let d=r^j with r an odd prime and j≥1. For an odd integer x>1 set

    h=d/r,    c=r if r|x+1 and 1 otherwise,
    A=(x^d+1)/(c(x^h+1)),    U_d(x)=∏_{q^f || A} oddpart(q+1)^f.

Logs are binary. For fixed C>0 and δ≥0, write X=2^L and allow
all odd x with log x≤C L^δ. Let N count the different prime powers
d in [X,2X) admitting at least one such x with log U_d(x)≤T.
For 0≤T≤L² and large L,

    log(1+N) ≤ min(2√(Tg), √(2Tg)+C L^δ) + O_{C,δ}(log L),
    g=(1+δ)log L+O_{C,δ}(1).                                    (1)

In particular, for fixed x, all but O_B(X/L^B) prime powers in
this interval satisfy

    log U_d(x) ≥ (1/2−o(1)) L²/log L

for any fixed B>1. For δ<1 the same conclusion holds uniformly
over the stated bases with leading coefficient 1/(2(1+δ)).
For arbitrary δ the first term of (1) gives 1/(4(1+δ)).
At T=C₀L for fixed C₀ the count is at most
2^((2√(C₀(1+δ))+o(1))√(L log L)), even with variable bases.

This adapts the encoding in [SparseOrders](SparseOrders.md) and
the prefix estimate in [IteratedCost](IteratedCost.md).
The extra saving comes from specifying d by the order of x modulo
one prime. The earlier uniform sieve counted all candidate divisors
of q−1. For prime indices at a fixed base this doubles the leading
constant from 1/4 to 1/2.

## Factors and intermediate products

The alternating sum (x^d+1)/(x^h+1) is odd and exceeds r since
it is greater than (3/4)3^(r−1). Its only possible common prime
with x^h+1 is r by evaluation at −1. This happens precisely when
r|x+1 by Fermat and the copy of r is unique by lifting. Thus A>1
and each prime q|A has ord_q(x)=2d. Indeed the order divides 2d
and fails to divide 2h. In particular q≡1 modulo 2d.

List the factors of A with multiplicity. For each q put
q+1=2^t u with u odd. Start with

    R = c ∏(q+1) / x^(d−h).

Process the values q in increasing order, replacing q+1 by q
in the numerator. In the same ordering include one event at x^h,
at which R is multiplied by 1+x^(−h). Append a cutoff at x^d.
If the next value is y>2(m+1), then

    0 < |R−1| ≤ O((m+1)/y),                                      (2)

where m is the number of copies. Before the extra event the ratio
with every q processed would be (1+x^(−d))/(1+x^(−h)). After
the event it is 1+x^(−d). Unprocessed factors multiply these
expressions by ∏(1+1/q). The sum of the unprocessed reciprocals
is at most m/y<1/2, so the product differs from one by at most
2m/y. The complete ratios differ from one by at most 1/y.
This proves the upper bound in (2). For y≤2(m+1) we use
log y=O(log(m+1)) directly, with m≤d log x/log(2d).
Nonvanishing before the event follows from the even numerator
and odd denominator when any q remains, and from the complete
ratio otherwise. After the event the ratio exceeds one.

## Bounding the first factors

Write H=log x. Let W be the sum of the logs of processed values
and M=1+L+T. Extract the powers of two and x from R. The remaining
rational coefficient has log height O(M+W) because the unprocessed
odd parts have product at most 2^T. The exponents of two and x
have absolute value at most 2dH. By [Matveev's theorem, Theorem 2](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7)
applied to the coefficient, two and x, omitting unit factors,
log |R−1|≥−O(HL(M+W)). Thus log y≤C₁ HL(M+W), also in the
small-y case. Starting at W=0, each step multiplies M+W by
at most G=1+C₁ HL. Choose g=log(1+C₁ C L^(1+δ)).
For the i-th prime copy, counting the possible extra event,

    log(q_i+1) ≤ 2M·2^((i+1)g).

If fewer than k copies exist then the cutoff has log at most
M·2^((k+1)g). Hence for either choice below, if the bound on
the right of (1) is below L by more than a sufficiently large
multiple of log L, the first k copies exist. Otherwise the trivial
count N≤2X suffices.

## Encoding a single copy

For the first k copies, ∑ log u_i≤T. For any a>0 at least one
position i satisfies

    log u_i + ai ≤ T/k + a(k+1)/2.

A pair (u_i,t_i) gives q_i. There are at most 2M·2^((i+1)g)
choices of t_i. With the base specified, q_i determines d uniquely
as ord_{q_i}(x)/2. Allowing all bases costs at most 2^(C L^δ)
choices. Take a=g and k=max(1,ceil(√(2T/g))). Summing over
positions gives the second bound in (1), since log M, g and
log k are all O_{C,δ}(log L).

Alternatively omit x. Each q_i permits at most log(q_i)/L candidate
prime powers in [X,2X) dividing q_i−1. Indeed at most one power
of each prime lies in the interval, so their product divides q_i−1.
This adds at most another (i+1)g+O(log L) bits. Take a=2g and
k=max(1,ceil(√(T/g))) to obtain the first bound. In both cases
(k+1)g is at most the corresponding bound plus O(g), as required
for the cutoff argument.

The stated density bounds follow by taking the threshold just below
the limiting coefficient, with relative loss tending to zero slowly
enough to dominate the error terms of (1). For example a relative
loss of 1/√(log L) suffices for fixed δ<1.

## Application to 1052

For an odd nonseed x in a unitary perfect number with odd exponent
e_x, the factors A at all prime powers d|e_x divide distinct
cyclotomic factors Φ_{2d}(x) of x^e_x+1. Therefore the product of
U_d(x) over all these pairs is at most ZW, including shared
recipients, by [the multiplicity inequality](PrimeExponentCost.md#paying-for-every-copy).
The count (1) concerns possible indices, leaving open whether a
solution concentrates on them. The estimates also leave a gap
between log U_d(x) and d log x.

The intermediate product and order identities were checked on
352 layers and 1,169 prefixes for odd x from 3 to 75 and odd
primes r<59 with (d−h) bitlength(x)≤108. The asymptotic proof
is written and awaits independent review.

## Counting arbitrary exponents

For any fixed C₀>0 and fixed odd x>1, the number of integers
2≤e≤X satisfying

    ∏_{q odd prime} oddpart(q+1)^ν_q(x^e+1) ≤ e^C₀

is at most

    2^O_{x,C₀}(√L log L).                                       (3)

The estimate also holds uniformly for the union over odd bases
log x≤C L^δ with max(ν₂(x−1),ν₂(x+1)) bounded by a fixed constant.
The implicit constant may then depend on these bounds.

Even e are bounded by the exponential estimate in
[AllExponent](AllExponent.md). For odd e write its distinct primes
as r₁,...,r_k. Put b=max(ν₂(x−1),ν₂(x+1)).
We first show k=O(log L) by using all squarefree mixed divisors.

For each such divisor d with at least two prime factors, put
h_r=ν₂(r−1) for r|d and H_d=Σ_{r|d} h_r. By the
[mixed valuation formula](CyclotomicMixed.md), Φ_{2d}(x) has
a prime q with t=ν₂(q+1)≤b−1+H_d. At most k squarefree indices
have an imprimitive prime since each such prime r|e can occur
only at d=r·ord_r(x)/2. At every other index q=1+2vd
for some v≥1. Put l=min(t−1,min_{r|d} h_r). Then 2^l divides
v+1 since 2^(t−1) divides vd+1 and d≡1 modulo 2^l. Thus

    oddpart(q+1) ≥ d/2^(t−l).

Restrict to subsets of primes r>2^(2b+2), dropping only boundedly
many. If min h_r≥b, then t−l≤H_d−1, giving oddpart(q+1)>2
since d>2^H_d. If some h_r<b, that factor alone has
r/2^h_r>2^(b+2), so even t−l≤b−1+H_d suffices. Each retained
subset therefore costs at least log 3. These factors are disjoint
in the cyclotomic product, so 2^(k−O_b(1))−2k−1≤C₀L/log 3,
giving the desired bound.

For all k primes record T_i=ceil(log U_{r_i}(x)).
The sum of these integers is at most C₀L+k because the underlying
cyclotomic factors are disjoint. For each T_i the number of
possible r_i is at most

    2^O(√(T_i log L)+log L).

Indeed apply the first bound of (1) on dyadic intervals with
log r_i≥√L, enlarging δ to 2δ so that the base restriction
holds there. If T_i exceeds the square of the interval log,
the trivial count suffices. For smaller primes the same proof
works with M=1+L+T_i and g=log(1+C₁ C L^(1+δ)), using the
interval log in the cutoff and in the divisor count. The latter
only needs a lower bound of one for that log. The estimates
log M=O(log L) and log(2dH)=O(L) remain valid, so the resulting
bound holds on every interval. Summing over at most L+1 intervals
adds O(log L) bits.

By Cauchy–Schwarz the primes cost O(√(k L log L)+k log L)
bits in total. The choices of k, the T_i and the multiplicities
cost O((k+1)log L) more since each is O(L). Adding these
estimates proves (3). In particular even across the growing
family of bases, the exceptional exponents have convergent
reciprocal sum when the bounds are fixed as functions of their
own log size. An infinite sequence using only these exponents
remains possible under this count.
