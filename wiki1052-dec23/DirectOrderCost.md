# A direct return forces many distinct prime factors in the exponent

Use natural logs. Let n be unitary perfect, a=ν₂(n) and e_q=ν_q(n).
Call an odd prime p simple if e_p=1. Consider a payment and a direct
return

    q | p+1,          p | q^e_q+1,

where q is prime. We allow q=2, so the result includes simple
prime factors of 2^a+1. Write ωₒ(u) for the number of distinct odd
prime factors of u, and put f(x)=log x/(log log x)³.

**Claim.** For all sufficiently large T there is an exceptional set
of simple primes p≥T of reciprocal sum O(1/log log T), uniformly in n.
At every other simple p≥T, **each** direct return satisfies

    ωₒ(e_q) ≥ exp(f(p)/3),                                        (1)
    log e_q ≫ exp(f(p)/3),       log(a+1) ≫ exp(f(p)/3).          (2)

The set can depend on n. The [simultaneous supplier estimate](../uniform1052/Suppliers.md)
forces high exponents at the recipients of almost every large simple
row in reciprocal weight. Here the extra return condition forces many
different prime factors of the exponent, even if p+1 has several odd
prime factors and only one of them pays p back. Compare the
[one-way payment dichotomy](OneWayPairs.md).

## Counting in one band

In fact (1) holds for arbitrary exponents e_q≥1 assigned once to
each prime q and all odd primes p satisfying the two divisibilities.
No information about other rows is needed for this counting step.

Take X≤p<2X, h=log X and L=log h. First discard p for which p+1
has a prime factor q>X/exp(h/L²). Write p=mq−1, so m≤3exp(h/L²).
The [two-prime upper sieve in WindowLoss](WindowLoss.md#large-factors-of-a-shifted-prime)
bounds the number for each m by

    O(X/(φ(m) h²) + X^(1/2)).

Indeed m is even, both primes exceed the sieve range, and
3exp(h/L²)=X^o(1). Since the sum of 1/φ(m) for m≤M is O(1+log M),
the total cost is O(X/(h L²)).

For a remaining q put

    Y=X/q,        y=log Y ≥ h/L²,        z=exp(y/L).

We will count p for each q with ωₒ(e_q)≤√z. Define
d=ord_p(q)/2. Since q^e_q≡−1 modulo p, the order is even,
d divides e_q, and 2d divides p−1. Also q^d≡−1 modulo p.

* If d≤Y^(1/5), all these p divide the product of q^i+1 for
  1≤i≤Y^(1/5). Comparing logs with log X gives O(Y^(2/5))
  distinct p, since log q≤log X.
* If d has a prime factor r>z, there are at most √z choices
  for r by the restriction on e_q. We have r≠q, since an odd r
  cannot divide p−1 and p+1. The two congruences p≡−1 modulo q
  and p≡1 modulo r give at most Y/r+1 possibilities in the band.
  This case costs O(Y/√z+√z).
* Otherwise d>Y^(1/5) and every prime factor of d is at most z.
  Multiply prime factors of d with multiplicity until their product
  D first reaches Y^(1/5). Thus Y^(1/5)≤D≤Y^(1/5)z<Y. We have
  p≡1 modulo D and p≡−1 modulo q. The greatest common divisor
  of D and q divides 2, including when q=2, so this gives O(Y/D)
  possibilities for each D.

For the last case let s=log L/log z, which tends uniformly to zero.
The sum over possible D is bounded by

    Σ 1/D ≤ Y^(−s/5) ∏_{r≤z, r prime} (1−r^(s−1))^(−1)
           ≤ exp(−L log L/5 + O(L)).

Indeed, for s≤1/4 the log of the product is at most
Σ_{r≤z} r^(s−1)+O(1) over primes. The ordinary prime harmonic
sum is O(L). Convexity on [0,log z] gives

    Σ_{r≤z} (r^s−1)/r ≤ (L−1)/log z · Σ_{r≤z} (log r)/r = O(L)

by the Mertens estimates. The other two cases have even smaller
bounds relative to Y, since log z≥h/L³. Thus the total for this q
is O(Y/h⁴) for sufficiently large X. Summing over q costs O(XL/h⁴)
by the prime harmonic estimate.

Outside these losses every return has ωₒ(e_q)>√z≥exp(h/(2L³)),
which implies (1) for p<2X. The exceptional reciprocal cost per
band is O(1/(h L²)). Summing over X=T·2^j, j≥0, gives the claim.

## From the exponent to the binary row

The first estimate in (2) follows from e_q≥3^ωₒ(e_q). To obtain
the second, write e_q=2^v u with u odd. For each divisor t>1 of u,
[Zsigmondy's theorem](https://mathworld.wolfram.com/ZsigmondyTheorem.html)
gives a prime of exact order 2^(v+1)t for q by applying it to
q^(2^(v+1)t)−1. The only possible exception is q=2, v=0, t=3.
Each such prime is odd and divides q^e_q+1, since u/t is odd.
Different t give different primes by their orders. All divide n
by the unitary identity ∏_{r|n, r prime}(r^e_r+1)=2n.

Every odd prime dividing n contributes at least one factor of 2 to
that identity. Hence, writing τ for the divisor count,

    a+1 ≥ τ(u)−2 ≥ 2^ωₒ(e_q)−2.

This proves (2). In particular, if log log(a+1)≤f(T)/4 for large T,
the sum of 1/p over simple p≥T with any direct return is
O(1/log log T), by eventual monotonicity of f.

The conclusion leaves open large a relative to T. It also permits
a positive abundance tail carried by simple rows with no direct
return at all, including rows on longer cycles. This is a written
asymptotic argument without an effective threshold.
