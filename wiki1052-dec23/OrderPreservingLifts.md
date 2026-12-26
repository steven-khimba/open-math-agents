# Keeping the order through binary lifts

The [replacement bound](Replacement.md) counts primes above five
that are 2 modulo 3 and occur to odd valuation in the binary
successor. Here each initial requirement keeps its own order divisor,
and multiple lifts impose additional requirements. This applies to
arbitrarily many paths and all binary exponents. It uses the
[signed-layer calculation](../erdos1052-research/research/erdos1052/erdos1052-layer-strata.md#two-required-recipients-at-dyadic-part-two)
and the exact-order construction in [LiftAscent](LiftAscent.md).

## Distinct primes for specified orders

Write a=bm, b a power of two, m odd, and Y=2^a+1. Let P consist
of primes q>5 dividing Y with q≡2 modulo 3. Put

    d_q = ord_q(2)/(2b),     l_q = ν_q(m),     c_q = ν_q(2^(b d_q)+1).

Then d_q divides m and ν_q(Y)=c_q+l_q. Form a list L of positive
integers, retaining repetitions. Start with the following entries.

| b | Entries |
|---|---|
| 1 | Each prime power p^j dividing m with p≡2 modulo 3, once |
| 2 | Each prime power p^j dividing m with p≡5,7 modulo 8, twice if p≠5 and once if p=5 |
| ≥4 | One entry equal to 1 |

In all rows j≥1. For **each** q in P append the entries

    d_q q^j,      1≤j≤l_q,

except that j=1 is omitted when both c_q and l_q are odd. If
c_q is even and l_q is odd, append also d_q. Thus the number of
additional entries is exactly

    2 Σ_{q in P} floor(l_q/2) + 2 #{q in P : c_q even and l_q odd}.

**Theorem.** Each entry d of L can be assigned a distinct prime
r in P such that ν_r(Y) is odd and

    2bd divides ord_r(2).

In particular r≥2bd+1, and for b≥4 we have r≥4bd+1 since 2
is a quadratic residue at r. A requirement from a small divisor
can move to a larger index but retains its original divisibility.

## Application to unitary perfect numbers

For any cover by pure paths of odd full powers let H be the product
of the odd parts of the successors of the heads. For odd primes q
write e_q=ν_q(n). Each prime r matched above either

* has e_r odd and supplies 3 with valuation ν₃(r+1)+ν₃(e_r), or
* has e_r even and receives an odd total number of extra copies
  from heads, so ν_r(H) is odd.

Indeed a binary recipient cannot be internal to a path as the
following vertex would already supply it in full. Nor can a
nonhead pay it, since a nonhead's entire odd payment goes to its
predecessor. These facts give the stated alternatives by lifting
and the exact balance. In particular with t=ν₃(n)−ν₃(Y), at
most t matched primes can take the first alternative. The radical
of gcd(H,Y) is at least the product of the smallest max(0,|L|−t)
values 2bd+1 from the list. This needs no bound on the number of
heads or of payments from any one head.

In the [six-path setting](SixMoving.md) eventually 3 is simple
and its supplier is 5 or 11, while a is even. Neither can be a
matched prime, since 5 is excluded and 11 has order ten for 2.
Consequently **every matched prime divides H to odd valuation**.
Let C be the odd part of the successor of the largest head, with
all five smaller heads below 2^52. For every entry with 2bd>2^52
the matching gives a different r dividing gcd(C,Y), with ν_r(C)
odd and e_r even. In particular

    rad(gcd(C,Y)) ≥ ∏_{d in L : 2bd > 2^52} (2bd+1).

When b=2 a single prime power p^j dividing m above 2^50, with
p≡5,7 modulo 8 and p≠5, forces two such primes, each 1 modulo
4p^j. For b≥4 the entry 1 forces at least one such prime once
2b>2^52. Hence if C stays supported on fixed primes, b is bounded
and, in the b=2 case, every prime power factor of m based at a
prime 5 or 7 modulo 8 is bounded. The other prime classes at
b=2 and general odd indices at b≥4 remain unrestricted by this
last conclusion.

## Proof of the matching

For each odd divisor d of m let F_d=Φ_(2bd)(2), so that
2^(bd)+1 is the product of F_u over u dividing d. At an odd prime
q dividing Y, the order has 2-part 2b. Lifting shows that the
valuation in the layer at d_q is c_q, in the layers at d_q q^j
for 1≤j≤l_q it is one, and in all other layers it is zero.
Indeed the cumulative valuations over divisors agree, determining
the individual ones. At a layer d there is at most one imprimitive
prime, meaning a prime with d_q<d. It must be the largest prime
factor of d since d_q divides q−1. These statements also hold
for primes outside P when the same definitions are used.

First select a prime with odd c_q at its own layer for each initial
entry, always in P. For b=1 the alternating quotient at p^j is p
modulo 3, and no imprimitive prime is possible since p≠3.
For b≥4 the initial layer 2^b+1 is 2 modulo 3 and neither 3 nor
5 divides it. In this case we may take **all** q in P at d_q=1
with odd c_q, adding one entry per additional such prime.

For b=2 write

    S_±(u)=2^u ± 2^((u+1)/2)+1,     χ(p)=1 if p≡1,7 mod 8 and −1 otherwise.

At u=p^(j−1) the two coprime halves of F_(pu) are
S_σ(pu)/S_(σχ(p))(u) for σ=±1. To check divisibility put
x=2^u and y=2^((u+1)/2). Modulo the denominator, x²=−1 and
x+1=−σχ(p)y. Substituting p modulo 8 gives
x^p+1=χ(p)x^((p−1)/2)(x+1), proving the claim. Modulo 3 the
ratio is χ(p)(−1)^((p−1)/2), negative at the stated primes.
Each half therefore gives a prime 2 modulo 3 to odd multiplicity.
The only possible imprimitive prime is 5 at p=5, in just one
half. Use the other half there. This constructs all initial
selections at distinct primes.

Next take any q in P and 1≤j≤l_q. The layer d=d_q q^j has q
as its imprimitive prime, to valuation one. It is disjoint from
the initial indices. Indeed for b=1 or 2 we have d_q>1, so d has
at least two distinct prime factors. For b≥4 all initial entries
are at index 1. In all cases F_d≡1 modulo 3. For even b this
follows by induction on divisors, since every 2^(bu)+1 is 2
modulo 3. For b=1 compare 2^(vq^j)+1 with 2^(vq^(j−1))+1
for each v dividing d_q. Their quotient is q modulo 3 by the
alternating sum. It is the product of F_(w q^j) over w dividing v.
The factor at w=1 is already q modulo 3, so induction gives 1
at every w>1, including d_q.

Thus F_d/q is 2 modulo 3, giving a prime s in P with d_s=d
and odd c_s. Draw an arrow q to one such s for **every** j,
including the possibly omitted j=1. These arrows have distinct
destinations, since the incoming index d_s determines q as its
largest prime factor and then determines j. No destination is an
initial selection, and s>q follows from the order.

Begin one walk at each initial selection, and one at each
destination whose j was not omitted. Also begin at q itself
for the extra entry d_q when c_q is even and l_q odd. Such a q
cannot already have been chosen since all other starts have odd
primitive valuation. Whenever a walk reaches a prime with odd
valuation in Y, stop. Otherwise it has odd primitive valuation
and odd l_q, so follow its omitted j=1 arrow. This transition
strictly increases the prime and multiplies its order by q.
The walks terminate since P is finite. No two can meet since
the omitted arrows have distinct destinations and none enters
a starting vertex. This proves the matching.

## An example where the extra entries matter

Take b=2 and m=5·41². At d=5 the initial prime is 41. Its
valuation in 4^5+1 is one and its valuation in Y is three.
The two additional entries 205 and 8405 give primes 821 and
571541 respectively. Their orders for 2 are 820 and 33620,
and their valuations in Y are one. If m=5·41 instead, the
initial prime 41 has even valuation in Y, so the first entry
is matched to 821. This example concerns the binary successor
alone and makes no assertion that a unitary perfect n exists.
