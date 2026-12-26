# Transfers that cannot be concentrated on arbitrary large primes

Use binary logs and the stop convention of [LayerRectangles](LayerRectangles.md).
At a stop p, possibly 2, put X_p=p^e, e=ku with k a power of two,
u odd, T=τ(u), h=log T. Suppose T grows and

    k u/rad(u) = T^o(1),        log p = T^o(1),
    log(3+e log p) ≤ h^C                                              (1)

for some fixed C≥2. Assume at least δh primes dividing u exactly
once are at most T^o(1), for some fixed δ>0. More precisely, those
primes have a common upper bound U with log U=o(h).

Ignore 2 and any fixed number of odd stops S, including p when odd.
**There is no size bound on the ignored destinations.** Use the
original indices d|u from p^e+1 with base p^k, following payments to
the first stop. Let v_d be the product paid to odd stops outside S
in group d. For every fixed η>0,

    #{d|u : v_d ≤ T^(1−η)} = o(T).                                    (2)

In particular log ∏v_d ≥ (1−o(1))T log T. Even the largest fixed
number of recipients by total payment may be ignored. This result
uses neither Matveev nor abc. It includes the potentially closed
binary layers, even at very large k. For example (1) and the supply
of small primes hold if p is fixed, k=1 and u is a product of w
different odd primes all at most 2^o(w), as w tends to infinity.

## The estimates used

Apply the partition of [LayerRectangles](LayerRectangles.md#layer-arithmetic)
without regrouping, with H replaced by T. Drop O(h) gains and
first losses. Put g=kd/rad(d), N=kφ(d), f=Φ_(2d)(p^k)/p^N.
With A the abundance of the interior forest we have

    R = D v_d 2^t ∏_{q in S} q^j_q / p^N = A f,                     (3)

with D≤g a correction, and all exponents of 2 and S after including
p^(−N) of absolute value O(1+e log p). Here we do **not** require
R≠1. All indices are included, even those paying no odd stop.

Choose a fixed integer s>2(C+5), set G=ku/rad(u), and put

    W=h^4 G U^s (1+log p) = T^o(1).

Take 0<η<1. By the [terminal argument](LayerRectangles.md#a-terminal-unless-the-abundance-is-exceptionally-small),
among the layers with v_d≤T^(1−η), only o(T) have A−1>2^(−W).
Indeed a terminal of log size O(W) exists since W≫h, giving at
most T^(1−η) O_r((1+W)^(r+1)) possibilities for its successor,
where r=|S|. The geometric-series constants depend only on |S|, since every prime is at least two.

Suppose along a subsequence a positive proportion of T layers still
qualify, so both v_d≤T^(1−η) and A−1≤2^(−W). Call them eligible.

## Producing many different leading terms

At least δh/2 available primes of exponent one exceed √h. Divide
these primes into s pools of comparable size. Within each pool
make disjoint blocks of a sufficiently large **constant** length b,
ignoring leftovers. Select one block in each pool. For every such
selection there is a fixing of all outside factors which leaves
positive density at least the original density on this slice,
by averaging over the independent choices of divisor exponents.
The [box inequality](LayerRectangles.md#a-rectangle-of-small-prime-factors)
then supplies two different subsets per block with all corners
eligible. Indeed for density ρ it suffices to take s/2^b<ρ^(2^s).
The same b works for every selection along the subsequence.

For each rectangle choose the signs z_x=(−1)^(|x|+ω(d_x))
of the mixed difference. The value of g is constant within it.
Put m equal to the product of the least differing prime per block.
Then the first surviving exponent of the logarithmic combination
is n=gm. These n are **distinct across block selections**. None
of the pool primes divides any g since they have exponent one in
u and are odd. Thus the pool prime factors of n identify all
selected blocks, even when the outside fixings vary.

There are ≫h^s choices, and h^(s/2) ≤ n ≤ G U^s. With
Y=n log p, the first-term calculation of
[LayerRectangles](LayerRectangles.md#the-mixed-difference) gives

    (1/3) 2^(−Y) ≤ |∑_x z_x ln R_x| ≤ 2 · 2^(−Y).                   (4)

In detail the first log contributes at least (3/4)2^(−Y), all
later odd multiples of g cost at most 2^(−Y)/3, and the difference
from the actual logs costs ≤2^s 2^(−W). The latter is negligible
uniformly since W≥h^4 Y. The logs here are natural.

## Eliminating every large base

Order the rectangles by n, and greedily retain a sublist with gaps
at least 10. Only a constant factor is lost since n are distinct
integers. Use the first M=ceil(h^(C+2)) of these. In rectangle i
write the product of R_x^z_x as

    B_i 2^a_i ∏_{q in S} q^b_iq.

Here B_i is a positive rational consisting only of D and v_d
factors. Its reduced numerator and denominator have log at most
2^s (log G+h). The signed exponents include −∑ z_x N_x at p,
and have absolute value ≤K_s(1+e log p). In the 2^M subset sums
of these exponent vectors there are at most

    (1+2 M K_s(1+e log p))^(r+1)

possible values. The logarithm of this count is O_{s,r}(h^C+log M)<M.
Two different subsets therefore yield a nonzero signed combination
with coefficients in {−1,0,1} cancelling **every** exponent of 2
and S. It is harmless for rectangles to share corners.

The remaining rational B has numerator and denominator of log
at most L=M 2^s(log G+h)=O_s(h^(C+3)). Its natural log is nonzero:
the earliest used rectangle has magnitude at least 2^(−Y)/3
and all later ones together at most 2·2^(−Y)/(2^10−1), by (4)
and log p≥1 with the same p across the rectangles. Yet |ln B|≤3·2^(−Y) with Y≥h^(s/2). A positive
rational distinct from 1 of this height has |ln B|≥2^(−L)
by integrating 1/t between its numerator and denominator. This
contradiction proves (2).

## Consequence for several starting primes

If finitely many odd stops form S and some satisfy (1) and the
small-prime condition, sum (2) over those starting points. As in
[LayerRectangles (2)](LayerRectangles.md#a-cut-with-internal-payments-cancelled)
the external inflow to S costs at least

    ∑ (1−o(1)) T_p log T_p − 1

bits. The other members of S can be of any size. One further
consequence of (2) is that the number of distinct odd stopping
destinations reached from a qualifying p must tend to infinity,
even when p=2. This does not bound exponents of small divisor
count or rule out many distinct stopping primes.

## Many moving destinations

More precisely, allow |S|≤h^a for any fixed a≥1, choosing a fixed
integer s>2(C+a+5) and W=h^(a+4) G U^s (1+log p). Let r₀ count only members of S at most
2^(4W+2). For any fixed 0≤ρ<1 such that

    r₀ log(4W+4) ≤ ρ h,

all but o(T) layers satisfy v_d>T^(1−ρ−η) for any fixed
0<η<1−ρ. In particular (2) holds if r₀ log(4W+4)=o(h).

Indeed the geometric-series factor for the terminal tail is at most
an absolute constant times (1−1/√2)^(−|S|−1), of log O(1+h^a).
With this enlarged W the
terminal cutoff 2^(4W) then suffices. No larger prime than 2^(4W+2)
can occur in the terminal successor. At most (4W+4)^(1+r₀) exponent
tuples occur including the exponent at 2. Thus the non-tiny count
is at most T^(1−ρ−η) · T^(ρ+o(1)) = o(T). The mixed differences
are unchanged. Use M=ceil(h^(C+a+2)) to beat the vector count,
whose log is O(h^(C+a)). The log height remaining is O_s(h^(C+a+3)),
still smaller than h^(s/2).

Take S to be all odd stopping destinations actually reached from p,
including p itself if odd. If this exceeds h^a in cardinality,
one already has many destinations. Otherwise V=1 and necessarily

    r₀ ≥ (1−o(1)) h / log(4W+4).

For instance if k u/rad(u), U and log p are bounded by fixed powers
of h then W is polynomial in h. In this case any qualifying origin
has at least order h/log h distinct odd stopping destinations. With
no extra stops (p already a stop), these are all split primes.
If there are at most h^a destinations, at least order h/log h of
them have log size bounded by a fixed power of h. The small-prime
conclusion uses only the actual support, without an a priori list
of candidates.

## Checks

[Lean checks](LayerRectangles.lean) include the finite collision
principle and separation after the first nonzero term
([axioms](LayerRectangles.log)). Additional [integer tests](check_rectangle_cancellation.py)
exercise the block labels, cancellation and rational height gap
([output](rectangle_cancellation.log)). They test parts of the
written proof, not an asymptotic cutoff or the existence of a new
unitary perfect number.
