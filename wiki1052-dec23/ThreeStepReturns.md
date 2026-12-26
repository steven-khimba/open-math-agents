# A half bound for returns through two whole powers

Let p be a fixed odd prime and n a unitary perfect number with
e=ν_p(n)=p^J. Use full powers X_v=v^ν_v(n). Select any collection
of paths

    p → q → s → p

with odd primes, subject to

    Q=X_q divides p^e+1,    Q+1=2^t X_s,    h=ν_p(X_s+1)>0.

Count each q once. These paths include the case of two unsplit
interior primes with a single odd child at q. The terminal row
may send other payments besides p. If the same s occurs on
different paths, the sum below counts each occurrence, so it
also bounds the actual number of returning copies.

**For p=3, as J grows,**

    Σ h ≤ (1/2+o(1)) e.                                      (1)

For general p, let D=ord_p(2) and c=ν_p(2^D−1). If D is odd,
the sum is o(e). If D is even, then

    Σ h ≤ (1−D/(2p^(c−1)(p−1)log₂ p)+o(1)) e.               (2)

All logs below are binary. There is no bound on the number of
paths, and no use of abc. The same proof applies to any collection
of distinct odd prime powers Q dividing p^e+1 with
Q+1=2^t S for an odd S>1 and h=ν_p(S+1)>0, provided the Q
have distinct bases.

## Partition by order

The order of p modulo q is 2p^i for some 0≤i≤J. Since q≠p,
lifting gives ν_q(p^e+1)=ν_q(p^(p^i)+1). Thus Q divides

    F_i=(p^(p^i)+1)/(p^(p^(i−1))+1)   for i≥1,
    F₀=p+1.

Indeed q does not divide the denominator for i≥1. For each
i the selected Q multiply to a divisor of F_i. Write
g=p^(i−1) when i≥1. The alternating polynomial gives

    F_i≡1 mod p^g,    F_i<p^((p−1)g).

Since q≡1 modulo 2p^i, we have Q≡1 modulo p^i. On the other
hand Q=2^t S−1≡−2^t−1 modulo p^h. Consequently

    2^(t−1)≡−1 mod p^min(i,h).                                (3)

For i≥1 this rules out every path if D is odd. Otherwise
lifting the order shows that

    t−1 ≥ (D/2) p^max(0,min(i,h)−c).

Also S≥2p^h−1 since S is odd. Thus Q>2^t p^h and

    log Q > t+h log p.                                        (4)

## Small returns

The paths with h<i contribute o(g) copies in layer i as i
grows. In fact log Q≥i log p and t≥(D/2)p^(h−c). For
h≤2 log_p i we have h log p/log Q=O_p(log i/i). For
h>2 log_p i the same bound follows from t≫_p i² and h<i.
Summing against Σ log Q≤(p−1)g log p proves the claim.

If at least one path has h≥i, its t is at least
(D/2)p^(1−c)g. Subtract this from the layer budget in (4)
to obtain (2) for the layer, with e replaced by (p−1)g.
If there is no such path the small-return estimate suffices.
The bounded contribution from i=0 and the summed errors are
o(e), since Σ_{i=1}^J (p−1)p^(i−1)=e−1.

## The additional restriction at three

For p=3 we have D=2, c=1 and F_i=3^(2g)−3^g+1.
Every path with h≥i has t≥g+1. If there are two or more,
their combined h is less than

    (2−2/log 3)g < g

by (4). A single path would give a weaker estimate by size
alone. Instead let R=F_i/Q, a positive integer. The congruence
for F_i gives

    R(2^t+1)+1 ≡ 0 mod 3^min(g,h).

If h≥g and g≥3, put z=3^g. Then Q≥2^t(2z−1)−1 and
R<z²/(2^t(2z−1)−1). Since t≥2 and z≥27,

    0 < R(2^t+1)+1 < z.

For example the denominator exceeds (7/4)2^t z, so the
upper bound is at most (5/7)z+1<z. This contradiction proves
h<g. Hence the total per layer is at most g+o(g). Summation
proves (1).

## Other factors in the exponent

The order argument also works for e=b p^J with p∤b, including
even b. Replace i by the p-adic valuation of ord_q(p)/2.
The layer products are now

    F₀=p^b+1,   F_i=(p^(b p^i)+1)/(p^(b p^(i−1))+1).

Indeed q divides p^(b p^i)+1 but fails to divide the preceding
power plus one when i≥1. Lifting to e changes no q-valuation.
The same bounds apply with the size budget multiplied by b.
In particular (3) still gives the identical lower bound on t
for a large return. For J tending to infinity, uniformly in b,

    Σ h ≤ (1−D/(2b p^(c−1)(p−1)log p)+o(1)) e

when D is even. For D odd the contribution is O_p(b).
The small-return errors are uniform since the bound for
h log p/log Q depends only on i and p. For fixed b this
gives a positive fractional saving, although the sharper
half bound above was proved only at b=1.

## Scope and checks

For 3 with exponent 3^J the selected paths can account for
at most half the incoming valuation asymptotically. The other
copies may come from the binary row, direct returns, longer
paths, or rows that branch or receive extra supply. In
particular the bound alone does not exclude this exponent.

The order calculation was checked on 720 triples of p,i,h
with even D, p<120 and 1≤i,h≤6. The estimates at three were
checked for i=1,...,9 and t=g+1,3g+1. These finite controls
do not establish the asymptotic result. The written proof
awaits independent review.
