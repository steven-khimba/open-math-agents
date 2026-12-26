# Many shared suppliers even when small primes split

The idea of charging lost sieve classes separately in each progression
comes from [Alderliefste and collaborators, §§1–3](https://hexagonmath.org/pdf/2612.00265v3).
That paper concerns ordinary odd perfect numbers. We use neither its
theorem nor its GRH input. Here the relevant roots are those of
x^k = −1, and we must distinguish valuation one from higher valuations.

Let n be unitary perfect. Use [WideGroups](WideGroups.md) and its
notation. Suppose T tends to infinity and the log abundance A(T)
from odd full powers at least T stays above a fixed δ>0. Write
L=log T with natural logs. Let R be the odd primes r<T for which
at least two distinct odd bases q have v_r(q^e_q+1)=1, and put

    H = Σ_{r in R} 1/r,       H=o(log L).

Let K be the largest power of two ≤ log L / (4(1+H)).
Then K tends to infinity. For any fixed 0<ε<1, there is a band
[X,2X) with t=log(log X/log T) ≫_δ L exp(−H) in which the full
conclusion of WideGroups holds, with q ≠ 1 mod 2K and at least one of the following for each pair

    (i) K | e_q and every odd divisor of q^e_q+1 is 1 mod 2K,
        including its paired r.
    (ii) At least (log L)/100 distinct primes l in [exp(L^0.27),T)
         divide both e_q and q^e_q+1, with l² | q^e_q+1.

In (ii), writing k=2^v₂(e_q), all these l have order of q modulo l
equal to 2k. The number of disjoint
groups is floor(X^(1/t^(1+ε))), each with floor(ε² log t/1000)
middle bases and as many distinct paired destinations, and each
group has floor(X^(1−3/log t)) common simple suppliers.

In particular take T=Q in [SplitQuantile](SplitQuantile.md) along
any sequence where Q grows. There A(Q)>10^(−11) and H≤2·10^(−12)
since each r in R has weight at least 1/(r+1). Thus K is of order
log log Q, even if the least split prime is fixed. If H instead counts all primes with two odd suppliers,
including higher valuations, (i) alone holds by deleting the at most
T remaining suppliers hitting small primes outside that set. With
no splitting below T the earlier WideGroups modulus is stronger.

## Band selection

In each X=T·2^j discard the simple suppliers making a unit payment
to an odd prime below T outside R and at most X^κ, for κ as in
[SplitQuantile (3)](SplitQuantile.md#sieve-for-excluding-exactly-one-copy).
At most X^κ are discarded per band. That sieve and Mertens bound
the number remaining by O(exp(H) X/(L log X)), since
log min(T,X^κ) ≥ κL. Thus the log abundance for t≤u is
O(exp(H)(u+1)/L)+o(1), including the discarded terms and all
higher powers. Choose u=c_δ L exp(−H) with c_δ sufficiently small.
For t>u the bands below the WideGroups threshold
X/((log X)t^(1+ε/4)) together cost O_ε(u^(−ε/4)) by integration.
This proves the required band exists.

## Losses at primes dividing the candidate

More generally we may use any growing power of two K≤2^floor(L^0.25)
such that for every power of two k<K,

    k Σ_{r in R, r=1 mod 2k, r≥exp(L^0.27)} 1/r ≤ 0.13 log L.   (1)

The K above qualifies since k≤K/2. For each k, the progression
estimate [Routing (4)](Routing.md#why-most-receiving-bases-require-a-large-power-of-two-in-their-exponent)
gives total k/r weight ≥(0.73−o(1))log L before deleting R.
Choose remaining primes of weight between 0.55 and 0.56 times log L.

For a band [B,2B) with log B≥L^5 count present q with
2^v₂(e_q)=k. At each chosen r the k roots of x^k=−1 mod r
are forbidden except for the following cases.

* At most one odd supplier per r makes a unit payment, costing
  at most T bases overall.
* If r² divides q^k+1, the roots lift uniquely modulo r².
  Brun–Titchmarsh costs O((B/log B) k Σ_r 1/r²), negligible
  since r≥exp(L^0.27) and r²≤T².
* If r divides q^k+1 just once but r² divides q^e_q+1, then
  r divides e_q/k by lifting the exponent. This case requires
  a separate charge.

For the last case we show that almost every such q hits many roots.
Independently retain each chosen prime with probability 0.9. Count
primes q avoiding all roots at retained primes. Exactly as in
[Routing](Routing.md#why-most-receiving-bases-require-a-large-power-of-two-in-their-exponent)
the quadratic upper sieve bounds this by

    O((B/log B) ∏_{retained l}(1−k/(l−1))).

Indeed the mean log modulus is at most (0.01+o(1))log B plus
0.56 L log L, so the truncation at B^0.125 works uniformly.
The square-root error is absorbed since k/l is uniformly tiny
and the entire weight is O(log L). Taking expectations gives
O((B/log B)L^(−0.495)). Every q hitting fewer than (log L)/100
primes survives with probability at least L^(−log(10)/100).
Thus such q cost O((B/log B)L^(−0.47)) per k. After summing over
at most L^0.25 choices, and restoring the first two exceptions,
the proportion relative to B/log B is O(L^(−0.22)). At each hit
left over we have l | e_q by the third case and ord_l(q)=2k.
If k≥K instead, every odd prime dividing q^e_q+1 has order
of q divisible by 2K, proving (i).

Exclude also the class 1 mod 2K by Brun–Titchmarsh at relative
cost O(1/K). In the interval [M^32,X^(1/(log t)²)] of WideGroups,
log M = exp(t)L/t^(1+ε) ≫ L^5. Summing dyadically, all exclusions
among present bases cost O((L^(−0.22)+1/K)log t)=o(log t)
in reciprocal weight. WideGroups therefore applies.

In case (ii) the odd part of e_q has at least L^(log(2)/100)
divisors. For every nonempty subset of the indicated primes with
product d, the primitive divisor theorem for q^(2kd)−1 gives an
odd prime of order 2kd dividing q^e_q+1, since d is large and
e_q/(kd) is odd. These primes are distinct for fixed q. The later
[separation argument](Destinations44.md) gives disjoint representatives
for all subsets of a selected list across the groups.

This is a written argument. It does not force A(T) to stay
positive or control the case of large H.
