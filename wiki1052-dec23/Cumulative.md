# A cumulative bound across all higher intervals

Write a=v₂(n), X_p=p^v_p(n) for a unitary perfect n. A simple prime is an odd p with v_p(n)=1. Let N_q be the number of distinct simple primes p with q dividing p+1. Use real T→∞, all logs natural, and define

    A(T) = ∑_{odd X_p ≥ T} log(1+1/X_p),
    B = {odd primes q<T : N_q ≤ T^(1/3)},
    V = ∏_{q in B} (1−1/(q−1)).

Absent primes belong to B. The following estimates apply when V→0, without any restriction on the other suppliers, exponents, cycles or size of n.

Use bands [X,2X) with X=T·2^j for nonnegative integers j. Put t=log(log X/log T). Let t* be the largest t at which the number of simple primes in the band is at least X/((log X)(1+t)²), or zero if none qualify.

**Claim.** Along every such sequence,

    exp A(T) − 1 ≤ V t* + o(1).                                      (1)

The exponential on the left comes from progressively excluding the earlier simple primes. Merely applying the lower-prime sieve separately on every band gives A(T) there instead.

If A(T)≥δ>0, one band therefore has

    t ≥ (exp δ − 1 − o(1))/V,
    log log(a+1) ≥ log log T + t − o(1).                           (2)

In that very band, primes q≥T with at least X^(1−o(1)) distinct simple suppliers in the band have reciprocal sum ≥ (1−o(1))t. In fact nearly every group of k=o(t/log t) such candidates sampled by reciprocal weight from the interval specified below shares X^(1−o(1)) suppliers. This concentrates the [global supplier requirement](CommonSupply.md) in one interval.

### Consequence for the least split prime

Let P be the smallest odd prime receiving payments from two or more distinct suppliers, including the binary supplier. Suppose P→∞. Then a→∞ by the finite classification for bounded a, or by the elementary prefix bound in [the earlier notes](../uniform1052/README.md). Take T=P. Every q<P has N_q≤1. Thus

    V ∼ C/log P,    C = 2 exp(−γ) ∏_{q>2 prime} (1−1/(q−1)²) < 3/4

by Mertens. Every full odd power below P has all its odd successor factors below P, hence they are whole payments with distinct recipients across the collection. For odd a the prime 3 cannot be consumed there since it is already supplied by 2. Thus by [the whole-power gap](WholeGap.md), the abundance below P is less than 2−g with g=1/8 for odd a and g=1/20000000000 in general. Since the total odd abundance tends to 2, (1) gives

    liminf t*/log P ≥ (2/(2−g)−1)/C.

In particular for odd a the ratio eventually exceeds 4/45. In general it eventually exceeds 1/30000000000. For odd a this forces a single band above exp(P^(4/45) log P), with simple primes numerous enough to supply a set of primes ≥P of reciprocal sum at least (4/45) log P, each receiving X^(1−o(1)) distinct payments there. In particular P ≤ (log(a+1))^(45/4) eventually. The odd-case statement only applies when P itself grows. These are asymptotic, without a numerical starting point.

## Proof of (1)

We use the [upper sieve](../uniform1052/Suppliers.md#a-uniform-sieve) and the [Bombieri–Vinogradov theorem](https://kskedlaya.org/18.785/bombieri.pdf) in its prime-counting form as in [WindowLoss](WindowLoss.md). All bounds are uniform over choices of the sets of primes, which may depend on n.

First, higher powers of exponent ≥2 contribute O(T^−1/2), by splitting bases at √T. Write U(x) for the product of 1+1/p over simple T≤p<x. We have 1≤U(x)<2. In any band the contribution from simple primes in log abundance is

    O(V/log X).                                                     (3)

Indeed discard suppliers hitting any q in B through X^κ for a fixed sufficiently small κ<1/4. There are at most T^(1/3) X^κ. Sieve out zero through X^κ and additionally −1 at these q. The missing factors of V cost a bounded ratio by Mertens since X≥T. The O(√X) sieve remainder and the discarded count are absorbed since V≫1/log T. The same proof bounds the sum of 1/p.

We now sharpen (3) for late bands t≥V^(−1/2). Put m equal to the smallest even integer ≥20 log(1/V), and set y=X^(1/(4m)). Then y≥T eventually. For the sieve use the forbidden set

    F = B ∪ {simple q : T≤q≤y}.

At most T^(4/3)+y simple suppliers hit F in this band, since each earlier simple prime admits at most one supplier. The product W=∏_{q in F}(1−1/(q−1)) satisfies

    W ≤ V/U(y) = (1+o(1)) V/U(X).

Indeed 1−1/(q−1) ≤ (1+1/q)^−1. By summing (3) between y and X the difference of the two log abundances is O(V(1+log(4m)))=o(1).

For any X≤z≤2X count primes in [X,z) avoiding −1 at F. Bonferroni through degree m gives an upper bound. Every product of at most m distinct members of F is ≤ X^1/4. Each modulus appears once and uses the reduced residue −1. Thus the summed error is O(X/log^4 X) by Bombieri–Vinogradov, uniformly in z. Endpoint choices contribute at most O(X^1/4). The coefficient multiplying the logarithmic integral difference is at most W plus

    (∑_{q in F} 1/(q−1))^(m+1)/(m+1)! = o(V).

The sum is at most log(1/V)+O(1) since the earlier simple primes have bounded reciprocal sum. The factorial estimate follows from m≥20 log(1/V). Partial summation with positive weights 1/p, including the discarded suppliers at cost ≤(T^(4/3)+y)/X=o(V/log X), therefore gives

    log(U(2X)/U(X)) ≤ (1+o(1)) V/U(X) · log(log(2X)/log X).

All errors here are uniform for t≥V^(−1/2). Exponentiating this vanishing increment and multiplying by U(X) yields

    U(2X) − U(X) ≤ (1+o(1)) V · log(log(2X)/log X).                (4)

The early bands together cost O(√V) by (3). Beyond t*, bands with t≥V^(−1/2) cost O(√V) altogether by summing 1/((log X)(1+t)²), or integrating dt/(1+t)². Sum (4) through t* to obtain (1) when V t*≤2. For V t*>2 the claim follows directly from exp A(T)<2. This avoids summing unbounded relative errors on arbitrarily long ranges.

## The last qualifying band

Assume A(T)≥δ. The band at t* has at least N₀=X/((log X)(1+t*)²) simple primes. Since a+1 bounds their count and t*≤log log X eventually, taking two logs gives (2). Write t=t*. For primes

    Q = {q : max(T,t³) ≤ q ≤ X^(1/t²)}

we have H=∑_{Q}1/q = (1+o(1))t by Mertens, since removing [T,t³] if nonempty costs O(1+log log t). Any q in Q receiving fewer than X^(1−2/t²) simple payments in this band can be forbidden at a total cost of at most X^(1−1/t²) suppliers. This is o(N₀), as log X≥exp(t). The two-residue upper sieve then gives

    N₀/2 ≪ X/log X · exp(−∑_{forbidden q} 1/q) + √X.

Thus the missing harmonic weight is O(log t). This last assertion needs no sampling argument.

For the group statement use the [ordered-sampling proof](CommonSupply.md#proof-of-1) with t in place of its parameter L throughout the profile calculation. Here H∼t, the loss from the band density is at most (1+t)², the least allowed prime is at least t³ and the product of 4H+1 allowed primes is X^O(1/t). Those are exactly the size conditions used for profile domination, the moment bound and permutation averaging. The larger-range lower bound there gives X^(1−o(1)) common suppliers with probability tending to one for k=o(t/log t). The chance of hitting a forbidden q is O(k log t/t)=o(1).

## Checks and limitations

[Lean](Cumulative.lean) checks the finite telescoping and constant comparisons ([output](Cumulative.log)). The [finite controls](check_cumulative.py) check C<3/4 by rational series and 585 recurrence and exclusion cases on synthetic simple sets ([output](cumulative_controls.log)). The sieve and asymptotic proof is written, not formally certified. The least split application also relies on the earlier whole-power enumeration.

The bound leaves two freedoms. V need not vanish, because many small primes may have high capacity. Even with V tending to zero there is no independent upper bound on t*. This does not exclude limiting abundance concentrated on fixed powers.
