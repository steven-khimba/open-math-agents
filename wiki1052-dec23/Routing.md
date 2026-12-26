# Large simple suppliers force two successive transfers

Use natural logs and let n be unitary perfect, a=v₂(n), e_q=v_q(n), X_q=q^e_q for q dividing n. Call p simple when it is an odd prime with e_p=1. A supplier of r is any prime q dividing n with r dividing X_q+1, including q=2. This argument uses the full product identity, irrespective of cycles or multiplicity.

## Result

Let P tend to infinity and write L=log P. Suppose

* at most exp(L²) distinct suppliers in total pay any odd prime below P, counting each supplier just once across that union,
* log log(a+3) ≤ L^1.4.

Write J=floor(L^0.25), K=2^J and Z=exp(L^6). Define disjoint sets of odd bases dividing n by

    G = {r : r ≡ 1 mod 2K},
    H = {q outside G : K divides e_q},
    S = {simple p ≥ Z outside G}.

For each p in S let D_p be the part of p+1 supported on H, with multiplicities. Then

    ∑_{odd X_p ≥ Z, p outside S} log(1+1/X_p) = o(1),
    ∑_{p in S} log((p+1)/D_p) / (p log p) = o(1).                   (1)

Thus apart from o(1) total reciprocal weight, every simple supplier above Z sends 1−o(1) of its log size into H. Every q in H then sends its entire odd output to G, and its dyadic cost is exactly one bit. In particular there is a subset S' of S missing only o(1) reciprocal weight with

    log(n/2^a) ≥ (3−o(1)) ∑_{p in S'} log p.                         (2)

The coefficients concern log size, not the number of distinct targets. Payments on the first step may share recipients arbitrarily.

**Application.** Let P be the least split prime, meaning the least odd prime with two or more suppliers, and suppose P grows. The first assumption is automatic. Either P < exp((log log(a+3))^(5/7)), or the two transfers above are forced and S' has log abundance at least log(2/(2−g))−o(1), with g=1/8 for odd a and g=1/20000000000 in general. Indeed the [whole-power gap](WholeGap.md) applies below P. Between P and Z the simple primes cost O(log L/L) by [the first sieve bound](Cumulative.md#proof-of-1) with T=P and V=O(1/L). Higher powers cost O(P^−1/2). Thus in the second alternative the transfer has a positive amount of abundance to act on, even if a is much larger than a polynomial in P.

## Why most receiving bases require a large power of two in their exponent

Call a base exceptional if it is in G or its exponent is not divisible by K. For Q≥exp(L^5), the number of exceptional bases in [Q,2Q) satisfies

    # exceptional ≪ Q / ((log Q) L^0.45).                            (3)

Here is the analytic input. For every integer 0≤s<J put k=2^s. Among primes r in [exp(L^0.27),P) with r ≡ 1 modulo 2k we have uniformly

    ∑ k/r ≥ (0.73−o(1)) log L.                                      (4)

Use [Tao's quantitative Linnik theorem, Theorem 2(i)](https://terrytao.wordpress.com/2015/02/22/254a-notes-7-linniks-theorem-on-primes-in-arithmetic-progressions/) with modulus 2k. All real characters modulo a power of two are induced from conductor dividing eight, since every unit 1 modulo eight is a square modulo each higher power of two (lift the root by adding half the old modulus if needed). The finitely many primitive real L-functions have a fixed zero-free neighbourhood of 1, using Dirichlet nonvanishing and the pole in the principal case. Hence there is no exceptional-zero obstruction. The theorem gives ψ(x;2k,1) ∼ x/k uniformly on this range. Indeed log x / log(2k) grows uniformly, the additional log²(2k)/(2k) error tends to zero for growing k, and bounded moduli follow by the fixed-modulus prime number theorem. Prime powers contribute O(√x log² x), negligible here. Partial summation proves (4).

If v₂(e_q)=s, every r with q^k ≡ −1 modulo r divides q^e_q+1. Discard the exp(L²) possible suppliers to small primes. For each of the r in (4), k nonzero residue classes of q are now forbidden, by cyclicity of the multiplicative group. Choose a subset of those r with ∑ k/r between 0.70 log L and 0.71 log L, possible since each summand tends uniformly to zero.

Sieve q in the band, forbidding zero at every prime through Q^0.01 and these k additional classes at the chosen primes. The [quadratic upper sieve](../uniform1052/Ancestry.md) with squarefree moduli ≤Q^0.125 applies even with varying numbers ν(r) of forbidden classes. In detail the unrestricted Selberg denominator has local factors 1+ν(r)/(r−ν(r)) and mean log modulus

    ∑ ν(r) log r/r ≤ (0.01+o(1)) log Q + 0.71 L log L.

This is less than half the truncation threshold in log size, so at least half the denominator survives. The remainder is O(√Q), since the normalised residue term for two moduli d,e is at most de as in the linked proof. Mertens gives an upper bound O(Q L^−0.70/log Q) per s. Sum over J choices and restore the discarded suppliers once. The class G itself costs O(Q/(K log Q)) by Brun–Titchmarsh. This proves (3). The argument is uniform in Q and the actual exponents chosen by n.

## Moving the estimate back to the simple suppliers

Work in [X,2X) starting at Z and doubling, with h=log X and η=L^−0.5. We may stop at X≤(a+3)² since there are at most a+1 odd bases and the remaining reciprocal contribution is o(1) as a grows. If a stays bounded the same conclusion follows from Z tending to infinity. Discard globally the simple suppliers to odd primes below P, at total reciprocal cost ≤exp(L²)/Z. For the others p+1 has no odd factor below P. The upper sieve with zero forbidden through X^κ and −1 additionally at odd primes below P gives O(X/(hL)) rows, for a sufficiently small absolute κ. The first assertion of (1) follows from Brun–Titchmarsh for G and the higher-power bound, since ∑_{bands}1/h ≪ 1+log log(a+3).

The weight to bound for each remaining simple p is log((p+1)/D_p) divided by p log p. Repeated copies beyond the first in p+1 and all powers of 2 cost O(1/h²) per band. Indeed for d=q^j≤√X with j≥2 use Brun–Titchmarsh, summing log q/φ(d), and include d=2 separately. For larger d use the integer bound O(X/d) for d≤2X+1. The series tail ∑_{q^j>√X,j≥2} log q/q^j is O(X^−1/8) by extracting d^−1/4 and summing the convergent remainder.

For P≤q≤X^(1−η), count potential simple suppliers p=mq−1 in the band. Sieve m for primality of p and exclude m ≡ 0 at odd primes below P. The interval length is X/q, its log at least ηh, so P lies within the sieve range. The prime q itself may be omitted at bounded cost. As above, the bound is

    ≪ X / (q L log(X/q)).

For q≤X^η this charges O(η/(hL)) per band by ∑_{q≤Y} log q/q ≪ log Y. In X^η<q≤X^(1−η) charge only exceptional bases. By (3), summing over doubling intervals for q gives

    ∑_{exceptional q in range} log q / (q log(X/q)) ≪ L^−0.45 log(2/η).

Indeed each doubling interval contributes at most a constant times L^−0.45 divided by its minimum log(X/q), and the smallest denominator is ηh. Here X^η ≥ exp(L^5.5), so (3) applies even at the lower end. This part costs O(L^−0.45 log(2/η)/(hL)).

For q>X^(1−η) exchange the roles of the variables. Then m≤3X^η is even with no odd divisor below P. The [prime pair sieve](WindowLoss.md#large-factors-of-a-shifted-prime) bounds the number for each m by O(X/(φ(m)h²)+√X). Summing 1/φ(m) over these permitted m costs O(ηh/L) by the Euler product over 2 and primes in [P,3X^η], since each odd local factor is 1+q/(q−1)². Hence this final part costs O(η/(hL)) including the negligible remainders. There is no extra residue exclusion on q from the roughness of p+1 at this step.

Summing the band estimates gives O(L^−0.05 log L)+o(1), proving (1).

## The second transfer

Choose S' by deleting the rows whose fractional loss exceeds the square root of the total weighted loss in (1). When the loss is zero retain all rows. Then ∑_{q in H} log X_q ≥ ∑_{p in S'} log D_p ≥ (1−o(1))∑_{p in S'} log p by the odd valuations in the product identity.

For q in H, X_q is an odd square, hence v₂(X_q+1)=1. Every odd prime r dividing X_q+1 has the order of q modulo r dividing 2e_q but not e_q. Thus 2K divides this order and r−1. By the product identity,

    ∑_{r in G} log X_r ≥ ∑_{q in H} log((X_q+1)/2)
                       ≥ (1−1/K) ∑_{q in H} log X_q.

Adding the three disjoint sets gives (2).

## Verification and limits

[Lean](Routing.lean) checks the odd multiple, order divisibility and addition of the three contributions ([output](Routing.log)). Run python3 check_routing.py with SymPy for the [finite tests](routing_sympy.log) of root counts, lifts, output classes and artificial partial networks. The analytic input and sieve estimates are written arguments, without a complete Lean verification. No effective threshold is asserted.

This leaves open the case of many suppliers to small primes and the possibility that G accommodates the required size in very few enormous powers. Estimate (2) alone cannot bound a.
