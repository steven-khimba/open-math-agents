# Iterating the prime exponent sieve

Let r be an odd prime, p>1 any odd integer, c=r if r divides p+1
and c=1 otherwise. Use the primitive part and shifted product of
[PrimeExponentCost](PrimeExponentCost.md),

    A=(p^r+1)/((p+1)c),     U(p,r)=∏_{q^f || A} oddpart(q+1)^f.

All logs are binary. Put X=2^L. For any fixed B>1 and D≥0, outside
a set of O_B(X/L^B) primes r in [X,2X), uniformly for log p≤L^D,

    log U(p,r) ≥ (1/(4(D+1)) − o_{B,D}(1)) L²/log L.           (1)

The same statement holds for log p≤C L^D with fixed C, allowing
the error to depend on C. Thus for polynomially bounded p the
constant is 1/8, and for fixed p it is 1/4. The bound exceeds
every fixed multiple of log r. Even the exceptional primes across
all dyadic intervals have convergent reciprocal sum for B>1.

This uses a classical theorem on real logarithms. The estimate
remains far below r log p and exceptional exponents could still
occur in a unitary perfect number.

## First ingredient. A simultaneous sieve

Let J=B+3. For each dyadic T=2,4,8,... up to 2√X discard primes
r in the interval dividing a positive integer

    2^(t−1) u − 1,     1≤t≤T,    1≤u≤X/(T² L^J),    u odd.

The log of the product of those integers is at most
X(T+L)/(T L^J) for each T. Divide by L and sum over O(L)
scales to give O_B(X/L^B) discards, with room to spare.

Every prime q in A has order 2r for p modulo q, by the lifting
argument in [PrimeExponentCost](PrimeExponentCost.md). Write
q+1=2^t u with u odd. For r surviving, r divides the positive
2^(t−1)u−1. Choosing the first scale T≥t gives

    log u ≥ L − 2 log log(q+1) − J log L − 2.                   (2)

Indeed T≤2t and t≤log(q+1). For t>√X the right side is already
negative. This bound applies separately to every copy, at whatever
size that copy appears.

## Second ingredient. A bound after removing any initial segment

List the prime factors q₁≤...≤q_m of A with multiplicity. Write
q_i+1=2^t_i u_i, and for 0≤j≤m put

    B_j = (p+1)c ∏_{i≤j} q_i ∏_{i>j} u_i,    S_j=Σ_{i>j} t_i.

For j<m we have

    0 < 1−p^r/(B_j 2^S_j) ≤ (m−j+1)/(q_{j+1}+1).              (3)

The quotient with numerator p^r+1 is the product of q_i/(q_i+1)
over the remaining copies. The error from subtracting one is
at most 1/(q_{j+1}+1). This works for repeated factors too.
At the endpoint B_m=p^r+1.

Put H=log p and suppose H≤X. Since m≤rH and S_j≤2rH,
[Matveev's real product bound, Theorem 2](https://am-brno.math.muni.cz/20-4/am3255.pdf#page=7)
applied over the rationals to p, B_j, 2 with exponents r, −1, −S_j
bounds the positive distance in (3) below by
2^(−C₀ H L log B_j). The three heights are H, log B_j and 1
in binary units and the log of the largest coefficient is O(L).
Consequently for an absolute constant C₁ large enough, with
G=C₁ H L,

    log(q_{j+1}+1) ≤ (G−1) log B_j,
    log B_{j+1} ≤ G log B_j.

The latter follows by multiplying B_j by q_{j+1}/u_{j+1}.
Thus log(q_i+1)≤G^i log B₀ and log B_m≤G^m log B₀.

## Accumulating the costs

If log U≥L² there is nothing to prove. Otherwise log B₀≤M
where M=H+2L² for large L. Set

    h=log G,    N=L−2 log M−J log L−2.

For N positive the list contains at least floor(N/(2h)) copies,
since G^m M≥log B_m>rH≥X. By (2) each copy contributes
at least max(0,N−2ih) to log U. Hence

    log U ≥ Σ_{i≥1} max(0,N−2ih) ≥ N²/(4h)−N.                 (4)

The last step bounds the integral by the left endpoint sum and
removes its first term. For H≤C L^D we have N=L−O(log L)
and h≤(D+1)log L+O(1), proving (1). The argument also gives
a superpolynomial lower bound whenever log H=o(L), since then
N=(1−o(1))L and h=o(L). These are uniform estimates in the
stated ranges.

## What this gives for 1052

For each odd nonseed base p with odd exponent e_p in a unitary
perfect number n, use every prime r dividing e_p that survives
the sieve and meets the height restriction. By the convexity and
multiplicity argument of [PrimeExponentCost](PrimeExponentCost.md),
we have ∏ U(p,r)≤ZW, even with shared recipients. For any fixed D,C the sum of L²/log L
over the qualifying pairs with L sufficiently large is therefore
O_{C,D}(log(ZW)). In the near equality regime of
[DiffuseBranches](DiffuseBranches.md) this sum is o(a).

[Exact tests](check_iterated_cost.py) cover (3), the prefix update,
the triangular sum and finite dyadic sieves with the L^J factor
removed to make the tests more demanding ([log](iterated_cost.log)).
They do not certify Matveev's theorem or the asymptotic argument.
The full proof has not been independently reviewed.
