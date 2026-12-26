# A size restriction on shared recipients and on the two cycles

Use the notation and hypotheses of [Escape18](Escape18.md). Fix
0<ε<1/4. The following refinements hold after reducing c. They
are necessary conditions for escaping abundance.

* In the **closed** shared case one may require, for every
  retained supplier q of r,

      j_q ≥ q^(1/2−ε),       log r ≥ q^(1/2−ε).

  Thus both the dyadic part of e_q and the shared prime itself
  must be exponentially large in a power of q.
* In the **simultaneous cycles** case write K=2^J=k_r and
  k=2^j=k_q. One may require

      q^(1−ε) ≤ K ≤ 4k,     C=ν₂(q+1)=2.

  In particular k≥q^(1−2ε). There must be a simple s with

      s | r^K+1,      s+1=2q^a,      2^(J−C) | a.

  Consequently r>q^(1/4). The product U of all powers in
  r^K+1 of odd primes paying only r satisfies

      1 < U | 2^(2K)−1,        r^K ≡ ±2U−1 mod q^A,
      A=2^(min(J,j+1)−C) ≥ K/8.

The first assertion uses only unique factorisation, and allows
arbitrarily many dyadic labels at a single shared recipient.
The second uses the same finiteness input as Escape18.

## Counting small primes in the subgroup at a closed r

For a high-label closed choice in Escape18 put
t=ν₂(r−1)−1. Then (r+1)/2 is a product of an even positive
number of distinct Mersenne primes of minimum index t. Hence
r≫2^(2t). All q with q^(2^j)≡−1 modulo r lie in the same
subgroup of order 2^(t+1)≪√r. With j≤L one can instead use
the subgroup of order 2^min(t+1,L+1).

For N such primes in [W,2W) and subgroup size H, products
of d of these primes with repetition allowed give

    N^d/d! ≤ H(1+(2W)^d/r).                                   (1)

Indeed unique factorisation gives at least the left side in
distinct positive integers, and each eligible residue class
contributes at most the parenthesised quantity.

Write h=log W and ρ=ε/2. For high labels we have r≥exp(h^0.09), which follows from j>h^0.1 for large W.
We claim that for any single closed r the number with
j≤W^(1/2−ρ) is O(W^(1−γ)) for some γ>0, **provided**
r≥W^0.1. For smaller r we will count all closed r together.

For W^0.1≤r≤(2W)^2 take d=2 in (1), obtaining
N≪W r^(−1/4). For larger r put D=ceil(log r/log(2W)).
If D≤W^(1/2−ρ/2), take d=D and H≪√r to get

    N ≪ D W r^(−1/(2D)) ≪ D W^(1/2+1/(2D)).

For D≥2/ρ this saves a power of W, and the bounded smaller
values D≥3 do also. Otherwise take d=floor(W^(1/2−ρ/2))
and H≤2^(1+W^(1/2−ρ)). Then (2W)^d≤r, H^(1/d)=O(1)
and N≪d. This proves the claim.

For exp(h^0.09)≤r<W^0.1 the count N≪W/√r follows
directly from (1) at d=1. In each doubling interval [V,2V)
there are exp(O(√(log V))) possible closed r by the
[subset count in Escape17](Escape17.md#the-small-dyadic-labels).
Summing the resulting reciprocal costs over r and then over
dyadic W is finite.

## Selection with a forbidden list

In the band selected in Escape18 keep q>T^α with reciprocal
weight at least one, taking α small enough to cover the
preceding summable exclusions and those below. If a disjoint
alternative is already available there is nothing to show
for the shared case. Otherwise, as in Escape18, suppose there
are fewer than T^β chosen r for β>0 sufficiently small
compared with αγ. The claim above removes, at cost o(1),
all high-label q with closed r and j≤W^(1/2−ρ), since

    T^β Σ_(dyadic W≥T^α/2) W^(−γ) = o(1).

Low-label choices always give paths. There remain ≫T^α
choices, and some one r receives ≫T^(α−β) of them.
If closed, each retained q has j>W^(1/2−ρ)≥q^(1/2−ε)
and log r≥(j+1)log 2≥q^(1/2−ε) for large W. Otherwise
the shared path conclusion is unchanged. With at least T^β
distinct r the disjoint selection works with β in place of
2α/3, subject to the following refinements.

## A pure power of q at the triangle

Use the no-path even-exponent choice of Escape18. Every odd
factor of r^K+1 is either a simple s with s+1=2q^a r^d,
a≥1, d≥0, or a u with u^f+1=2r^m, f=e_u a power of two.
Both kinds occur. There must be an s with d=0 and
q^a not congruent to 1 modulo r. Otherwise all s are ±1
modulo r, so squaring the product for r^K+1 modulo r gives
exactly the contradiction of the
[even closed case of Escape17](Escape17.md#a-restriction-on-a-two-step-dead-end).
Explicitly u²≡±1 for f≤2. For f≥4 necessarily m=1 for
large r by Schinzel–Tijdeman, leaving at most one such u.
Without it we get 4≡±1, and with it we get 4u^v≡±1
for some even 0≤v≤f−2, impossible since 4u^(f−2)<r−1.

Every s is 1 modulo 2K, so for the specified pure s,
q^a≡1 modulo K. If J>C, repeated squaring and q≡3 mod 4
give 2^(J−C) dividing a. As ord_r(q)=2^(j+1), this forces
J≤j+C, which holds also for J≤C. For J>C we get
r^K≥s−1=2q^a−2>q^a and hence the claimed lower bound on r.
For every s reduce q^a r^d≡1 modulo 2^min(J,j+1).
Since r≡1 at this modulus, A divides a once min(J,j+1)>C.
For g=ν_u(r^K+1) we have g≤f by incoming valuation.
Hence 2r^m≡1 and r^K≡−1 modulo u^g, giving
2^K≡(−1)^m modulo u^g. Thus U divides 2^(2K)−1.
Reducing r^K+1=2U∏s modulo q^A gives the stated residue.

## The prime set and a summable exclusion

From the start take q≡11 modulo 120 in the prime set of
Escape18. This gives C=2. The same proof works with ζ₁₂₀
in place of ζ₆₀, since the ramification index at two changes
from two to four, still coprime to five. Thus the reciprocal
weight coefficient is now 4/(32·25)=1/200.

Every
u determines r uniquely via its sole odd output. For fixed r
there are at most two q in the fork case, since three with
no path force r closed, impossible at large even exponent.
All u used where K≤(2W)^(1−ε) divide

    ∏_(K a power of two ≤(2W)^(1−ε)) (2^(2K)−1).

Its binary log is O(W^(1−ε)) by the geometric series.
Thus at most O(W^(1−ε)) such q occur in the band, also
summable in reciprocal weight. These choices establish
the remaining claims, including min(J,j+1)>C for large q.

The product count (1) loses a factorial when the subgroup
and r are extremely large. It does not eliminate concentration
there. The congruence with U also leaves simultaneous cycles
possible. Neither argument establishes a vanishing tail.
