# Two active chains per large twice-odd level

Let n be unitary perfect, a=ν₂(n)=2u with u odd, E=max(0,log₂ n−3a)
and b the number of active heads as in [Levels46](Levels46.md).
If E=o(√a/log log a), then for sufficiently large a

    b ≥ 2 #{m dividing u with 2m ≥ √a} ≥ 2⌈τ(u)/2⌉.

Each counted level requires two distinct chains ending at bases
of order 4m. For bounded b this improves τ(u)≤2b to τ(u)≤2⌊b/2⌋.
Without any size hypothesis the number of distinct primes in
2^a+1 is at least 2τ(u)−O(1).

## Splitting with uniform error

Adapt section 3 of Peter Hense,
[Distinct Prime Divisors of Normalized Cyclotomic Values at Two](https://aixiv.online/pdf/2612.10758v1#page=2),
25 December 2026. We need neither the preprint's sieve nor its
rough squarefree restriction.

For odd r let χ(r)=(2/r) and F_s(r)=2^r+1+sχ(r)2^((r+1)/2),
s=±1. These positive odd integers are coprime by subtraction
and multiply to 4^r+1. If k=2j+1, put z=2^r. Modulo F_s(r),
z²=−1, so checking j modulo four gives
z^k+1=χ(k)z^j(z+1). The signed term transforms by the same
multiplier, hence F_s(r) divides F_s(rk).

Set A_s(m)=gcd(F_s(m),Φ_{4m}(2)). Since the signs are coprime,
A_+ A_−=Φ_{4m}(2). Each A_s(e) for e|m is supported on its own
side at m by divisibility. Taking valuations in
4^m+1=∏_{e|m}Φ_{4e}(2) therefore gives F_s(m)=∏_{e|m} A_s(e).
Möbius inversion now gives, equally for both signs,

    log₂ A_s(m) = Σ_{e|m} μ(m/e) log₂ F_s(e) = φ(m)+O(1).

Indeed the absolute errors |log₂ F_s(e)−e| are summable over
all odd e by geometric decay. This works even for small
prime factors and arbitrarily high powers in m.

## Applying the chain bound

Primes of order smaller than 4m cost O(log m) bits in the whole
cyclotomic value by lifting. This proves the unrestricted seed
count since φ(m)≫m/log log(3m), and orders distinguish levels.
By [Levels46](Levels46.md) with d=2m, all exceptions to active
ends of exact order together cost O(E+√(a/log a)+m/log m) bits.
For 2m≥√a this is o(φ(m)) uniformly under the stated size hypothesis.
Thus each sign retains (1−o(1))φ(m) bits on active ends.
Coprimality distinguishes the two ends and maximal chains cannot
share a head. Pair m with u/m to finish.

This leaves open how to control E in an unrestricted family.
