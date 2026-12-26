# Subpower many exponent pairs near equality

Let n be unitary perfect, a=v₂(n), b=v₃(n), E=a log 2+b log 3, Δ=log n−2E. Write L=log X.
For X≤E<2X and 0≤Y≤L², the number of distinct pairs (a,b)
with Δ≤Y is at most

    exp O( √((Y+L) log L) ).             (1)

Hence if Y=o(L²/log L), there are X^o(1) pairs. No parity, primality,
smoothness or lower bound on opposite orders is assumed.
Moreover each positive exponent has O((log L)^4) distinct prime
factors throughout Y≤L². The argument
uses Matveev's theorem and does not require the Vojta manuscript.
This counts projections onto exponents. It neither gives finiteness
nor controls the number of n above a pair.

## A cost on disjoint groups

For p>3 dividing n let Z_p be the part of p^f+1 coprime to 6,
where f=v_p(n). Taking the part coprime to 6 of σ*(n)=2n gives

    T=Σ log Z_p=Δ+O(L),

since the present rows have v₂(3^b+1)≤2 and, for a>0,
v₃(2^a+1)≤1+v₃(a). For f≥2 we have
log Z_p ≫ f log p outside finitely many pairs. For even f only
a factor 2 is lost, and for odd f lifting bounds the lost factor
by (p+1)f.

If b is positive and even, [SelfProfile, equation (2)](SelfProfile.md)
gives Δ ≫ √(b log b) for sufficiently large b. Hence even b,
including zero, costs only O(log L) bits since b=O(1+Y²).
We always treat (r,e)=(2,a) by the argument below and also
(3,b) when b is odd. Write s for the other base, w=v₂(e).
A zero exponent can simply be flagged and omitted.
For d|e with e/d odd let Q_d be the multiset of primes q>3
of order ord_q(r)=2d in Φ_{2d}(r), with multiplicity. Put

    z(q)=(q+1) stripped of 2 and 3,     T_d=Σ_{Q_d} log z(q).

Each cyclotomic factor divides r^e+1. The groups have disjoint
prime supports and each multiplicity is at most f=v_q(n).
For f=1 we have z(q)=Z_q. Otherwise f log(q+1)≪log Z_q
apart from the finite exceptions. Thus Σ T_d ≪ Y+L.

## Local description of any one odd prime dividing d

Use d=2^w times a product of one, two or three distinct odd primes.
Set K=log(3d). Any one odd prime ℓ|d can be specified in

    O(1+log K+√(T_d log(2K)))                                  (2)

bits, with an absolute constant. The decoder only needs the base
r and the message. There is no efficiency assertion about decoding.

Here are details extending the [prefix argument](PrimeReturn.md).
Bounded d can be sent directly. For large d put N=φ(2d)≥(16/35)d.
Writing g over divisors of the odd part of d gives

    u ∏_{Q_d} q = Φ_{2d}(r) = r^N ∏_g (1+r^(−d/g))^μ(g),

where u≤2d. Indeed for an odd prime p not dividing r, lifting
and Möbius inversion give positive valuation in Φ_m(r) only at
m=ord_p(r) or m=ord_p(r) p^j for j≥1. In the latter case the
valuation is one and p is the largest prime divisor of m.
The factor 2 is absent for r=3 since d>1 is odd and Φ_{2d}(1)=1.
For large d the prime 3 cannot have full order. As q≥2d+1,
the multiset size M is O(d/K).

For r=2, q cannot be 7 mod 8 since 2 would have odd order.
Thus v₂(q+1)≤2. For r=3, the oddness of d implies
(3/q)=(−1/q), hence q≡1 mod 3 by reciprocity and v₃(q+1)=0.
Start with

    R=u ∏_{Q_d}(q+1) / r^N.

In increasing order of height divide R by 1+1/q at height log q
for each copy, and by (1+r^(−d/g))^μ(g) at height (d/g)log r
for g>1. Stop before height d log r. At each prefix let P be
the current rational, S the sum of processed heights and x the
next height capped at d log r. Then

    0 < |P−1| ≪ (M+1) exp(−x).

Indeed the remaining product includes the final g=1 term, at
most seven other correction factors and prime factors with total
reciprocal sum ≤M/(2d+1). For nonvanishing, v_r(P) is at most

    log_r(2d)+2M−N+d(1/15+1/21+1/35) < 0

for large d. Only the two-prime corrections can raise this valuation.

Write P as powers of 2 and 3 times a positive rational. The
exponents from the initial product are O(d), and the rational
has logarithmic height O(K+T_d+S) by retaining u, the z factors
and all processed corrections in it. The rational case of
[Matveev's product bound, Theorem 2](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7)
with at most three bases now gives

    x ≤ C K (K+T_d+S).

Consequently after i prime events, allowing all seven corrections,

    log x ≤ log(K+T_d)+(i+8) log(1+C K).                       (3)

Take j=max(1,ceil √(T_d/log(2K))). If fewer than j prime events
precede the cutoff, (3) bounds log d within (2), and we send
ℓ directly. Otherwise one of the first j has log z(q)≤T_d/j.
Write q+1=2m s^h. For r=2 take m=2^(v₂(q+1)−1)z(q),
and for r=3 take m=z(q). Then

    d | m s^h−1 = (q−1)/2 > 0.

Send m,h and the index of ℓ among the distinct prime divisors
of this integer. There are O(1+log m+h) such divisors. By (3)
applied before this event, log(1+h) is within (2), as is log m.
Here log(K+T_d)≤log K+O(√T_d). A mode bit and integer codes
using a unary length followed by binary digits suffice.

## A bound on the number of prime factors

Here d may have many more odd prime factors. We only need the
first two steps of the prefix argument. Set t=ceil(10 log L).
Partition the prime divisors ℓ of e above (log L)^4 into bins
U≤log ℓ<2U, starting at U=4 log log L and doubling U each time.
There are O(log L) bins. We claim none contains 2t primes for
large L.

Otherwise form d from 2^w and any t of these 2t primes. There
are at least 2^t such d, and only O(L²) have positive cost.
Consider one of the zero-cost groups. As before K=log(3d)≪L,
K≍1+w+tU and N/d=∏(1−1/ℓ)=1−o(1) uniformly. The same
cyclotomic identity holds. There are now 2^t corrections including
the final term, but **all except one** have height at least

    2^w exp(U) log r ≫ K³

with the ratio tending to infinity. Indeed 2^w/(1+w)^3 is
bounded below and exp(U)/(tU)^3 tends uniformly to infinity,
already at U=4 log log L. The sole smaller correction has
height 2^w log r. The total log contribution in absolute value
of all corrections is O(1), so M=O(d/K) as before.

Initially and after processing just the smallest correction,
v_r(P)≤log_r(2d)+2M−N+2^w<0. At either prefix the remaining
product differs from one by O((M+2^t)exp(−x)), since the sum
of absolute logarithms stays bounded. As log(M+2^t)≪K, the
same Matveev estimate gives x=O(K(K+S)) when T_d=0.
The first event thus has height O(K²). If it is the smallest
correction, the next event has height O(K³). In either case
a prime q must occur by height O(K³), since every other
correction and the final cutoff lie beyond this range.

Each d gives a different q because its order recovers d.
Yet q+1 is either 2·3^h or 4·3^h for r=2 and a power of 2
for r=3. Thus there are only O(L³) choices, contradicting
2^t−O(L²) distinct groups. This proves the claim about bins.
Counting smaller primes trivially gives ω(e)=O((log L)^4).
An even b treated separately above also satisfies this by size.

## Combining overlapping triples

Write ℓ₁,...,ℓ_k for the distinct odd prime factors of e.
By k!≤e≪X we have k=O(L/log L). For k=0 send just w and k.
For k=1,2 use the full squarefree odd part times 2^w in (2).
For k≥3 and each i choose the cheapest triple containing ℓ_i,
using d equal to its product times 2^w. Denote the selected
costs by B_i. Averaging over the possible partners gives

    Σ_i B_i ≤ 3 Σ_d T_d / binom(k−1,2) ≪ (Y+L)/k².

Thus the sum of square-root terms in (2) is O(√((Y+L) log L))
by Cauchy, also for k=1,2. The partners need never be sent.

By the preceding bound the non-square-root terms sum to
O((log L)^5). The ordered multiplicities, w and k each take
O(log L) bits per integer since e≪X. This overhead is absorbed
by √(L log L). Each e is recovered from its message. Counting
binary strings for the two bases proves (1).

[Arithmetic checks](check_sparse_pairs.py) and [output](sparse_pairs.log)
test finite instances of the order decomposition, rational prefixes,
prime-index decoding and triple averaging. The growing-bin argument
is asymptotic and is not certified by these tests.
