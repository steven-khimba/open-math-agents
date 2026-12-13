# Linked denominators on the three elliptic quotients

Write a primitive 4-full identity in signed form

    A x⁴ + B y⁴ + C z⁴ = 0,

with fourth-power-free coefficients, positive roots and even term first. The signed terms are pairwise coprime. Every prime of a coefficient divides its own root. In particular 2 divides the even root. Use each of the three cyclic presentations, numbering them 0,1,2. In a given presentation set d=ABC², and take

    P = (−AC x²/y², −AC² xz²/y³) on Y²=X³+dX.

## An exact identity at all primes

By duplication,

    X(2P) = ((A x⁴ − B y⁴)/(2xyz²))².

Every odd prime of xyz is coprime to the numerator inside the square. For a prime of z this follows because the difference reduces to twice the first signed term. If z is even the two odd terms sum to zero modulo 16, so their difference has valuation exactly one at 2. Otherwise the difference is odd. Hence the positive square root of the reduced denominator is exactly

    xyz² if z is even,    2xyz² otherwise.

In particular the three doubled points have **identical denominator prime sets**, precisely the prime divisors of the original product. At any odd prime of that product, their formal depths are a permutation of (s,s,2s) with s the valuation of the corresponding root. The deeper point identifies the term. At 2 they are (t+1,2t,t+1) for t the valuation of the original even root. This is valid for unrestricted primitive 4-full triples on the displayed models. The same calculation holds on primitive signed identities with an even root if the support conclusion is restricted to primes of the roots.

## How a forced prime crosses to another quotient

Use any of these curves of rank one with torsion exactly O and T=(0,0). Write P=nR+T₁, G=bR+T₂ with R a generator modulo torsion and G any known nontorsion rational point. Put B₀=2G. We have b(2P)=nB₀.

* Start with M=1 dividing n. At each odd p dividing d for which 4G reduces to a smooth affine point, multiply M by p. Indeed 2P is in the formal group at p. The reduction of 4G has order p on the smooth part of the cusp by [the additive reduction argument](cusp.md), so p divides n.
* At any odd good prime q let N be the finite group order and r the order of B₀ in that group. If r divides M and b is coprime to N/gcd(N,2M), then 2P reduces to infinity. Indeed b kills this reduction and its order divides N/gcd(N,2M). For each prime l of the latter integer an auxiliary good reduction certifies that neither G nor G+T lies in l times the finite group. This proves l does not divide b.
* Therefore q divides the original product. On **every** other rank-one quotient in use, 2P also reduces to infinity. Thus the corresponding r divides its own n. Replace each M by lcm(M,r) and iterate. No depth-two assumption at q is necessary.
* If neither −AC nor −BC is a rational square, n must be odd. Otherwise P would be a double or a double plus T. A doubled abscissa is a square by duplication, and translating by T replaces X by d/X. Those two possibilities imply respectively that −AC or −BC is a square. Thus an even r on such a receiving curve is a contradiction.

For a separate test, when n is odd, nB₀=b(2P) has formal depth at least two at 2. In the computations below the reduction of B₀ is tested by its denominator. The replay checks that 16B₀ is formal in all four cases. Since n is odd, Bézout applied to n and 16 puts B₀ in the formal group as well. Odd multiplication preserves its depth. If b is also odd, this depth must equal that of 2P exactly. Oddness of b can be tested by the same two-square criterion on G or by reduction at an auxiliary prime. In particular incompatible values for t exclude a triple.

## Computations

The input list in excess.log contains 213 rows in the interval 801 through 1302 after the earlier local and rank filters. The successful chains are individual exclusions and do not require completeness of that list. Run

    python3 linked.py > linked.log
    python3 linked_two.py > linked_two.log
    python3 linked_replay.py
    python3 linked_controls.py

The replay recomputes all 12 successful chains with GP finite groups, checking the saturation witnesses, ranks, torsion, initial reductions, finite orders and divisibility at every step. Four of the same rows also give 2-adic contradictions. The controls check the exact denominator formula in all three rotations on 6,180 primitive signed identities, without imposing 4-fullness. These are computer-assisted exclusions outside Lean. No bound on all D above 800 follows.

For example, (3,−41,−7) has M divisible by 3 on quotient 2. At 13 that quotient has N=18,r=3, with a saturation witness at 13 for l=3. This forces 13 into the common support and 5 into M on quotient 0. At 17 the latter has N=20,r=5, with a witness at 11 for l=2. This forces 17 into the common support. On quotient 1 the order at 17 is two, whereas −AC=123 and −BC=21 are both nonsquares. This is impossible.
