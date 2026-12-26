# A uniform lower bound outside 2 and 5 for odd and twice-odd indices

Let w=1 or 2, m odd, B=2^w and Y=B^m+1. For each prime q>5
dividing Y choose X_q=q^e with e≥v_q(Y). Write H_q for the part
of X_q+1 coprime to 10. Use binary logarithms and put

    V = ∏_{q|Y, q>5} (X_q/q^v_q(Y)),     H = ∏_{q|Y, q>5} H_q,
    W = ∑_{p^j|m, p prime, j≥1} log(p^j).

**Claim.** With Ω counting prime factors with multiplicity,

    log(VH) ≥ W − 7 Ω(m).

For the minimum exponents this gives [σ*(2^a+1)]₁₀ ≥ a^(1−o(1))
for both a=m and a=2m, where the brackets remove factors of 2 and 5.
Indeed W≥log m, and W/Ω(m) tends to infinity as Ω(m) grows since
the prime powers being summed are distinct. The assertion follows
also for bounded Ω(m). This strengthens [FiveDispersion](FiveDispersion.md)
for odd indices. No novelty or publication claim is made.

For #1052, if only 3 and 5 may split and a=wm, then V=1. In fact
the argument below gives a product of distinct row contributions,
one for each prime power of m except possibly 3. Their product H
divides n/(2^a Y), by cancelling the binary row and all powers of 2
from the unitary perfect identity. In the case v₃(n)=6, w=2 and
[all primes of m above 1500](SmallIndices.md), the product of the
**other odd powers outside 3, 5 and the binary row's prime divisors**
is at least

    3^(−6) ∏_{p^j|m} (p^j/20).

Indeed only six copies of 3 can occur and no prime above 5 already
paid by the binary row can be paid again. This is a necessary lower
bound, with no upper bound for comparison yet.

## Order groups and the case of an extra copy

Take d=p^j|m, g=d/p, and F=(B^d+1)/(B^g+1).
Except for p=B+1, every prime of F has order 2d at base B.
The only possible earlier factor is p itself by evaluation of
the alternating sum. Its order must divide p−1 and be twice a
power of p, forcing order two. In the exception F contains exactly
one p by lifting. Denote by P the remaining part after removing
this copy if present. Omit d=3 for B=2. Then P>1 and all its
prime divisors exceed 5. Their powers in P equal their powers
in B^d+1. Different indices have disjoint support by order.

All such q have q≡1 mod 2d. For B=4 their order at base 2 is 4d,
so q≡1 mod 4. For B=2 they cannot be 7 mod 8 since 2 would have
odd order. In either case v₂(X_q+1)≤2, also when the exponent is
even. If any q in the group has e>v_q(Y), its factor of V is at
least q and pays for d. Otherwise if q|m, lifting gives e≥2.
For e≥3 the elementary bound from FiveDispersion is

    5^v₅(q^e+1) ≤ (q²+1)e,     H_q ≥ q^(e−2)/(8e) ≥ q/24.

Here a positive 5 valuation requires q≡−1 mod 5 and odd e, or
q≡±2 mod 5 and e twice an odd number, and lifting gives the bound.
For e=2 the same required cost H_q≥d/20 holds unless q≡±2 mod 5.
We handle that exception next.

## Replacing a square using a fresh index

Suppose q|m, q≡±2 modulo 5 and the order of B modulo q is 2d.
Consider the new index D=dq, which divides m since q>d and q|m.
Write C_D=Φ_(2D)(B). It contains q exactly once by lifting, since
q first appears at d. Every other prime in C_D has order 2D.
Indeed, for any odd prime r of B^m+1, its first index i is half
the order of B modulo r. By lifting and Möbius inversion its only
later indices are i r^h, h≥1, with one copy each. An imprimitive
factor must therefore be the largest prime divisor of D, here q.

**For every odd D with at least two distinct prime factors, C_D
is a nonzero square modulo 5.** For B=4, write the Möbius product
using the units of 4^t+1 for t|D. The removed powers of 5 cancel as rational
factors. More precisely, for t=5^h u with 5∤u,

    (4^t+1)/5^(h+1) ≡ u modulo 5.

This follows by the binomial theorem or induction through fifth
powers, starting with 4=−1+5. In the Möbius product the exponent
of 5 cancels because D has at least two prime divisors. The product
of the units u equals 1, since for each prime the sum of its
exponents with the Möbius weights vanishes. For B=2 the quadratic
character modulo 5 of 2^t+1 is minus the character modulo 4 of t
for odd t. The same cancellation proves the assertion.

Consequently C_D/q contains a prime r≡±2 mod 5 to odd valuation.
If r|m continue to Dr. Otherwise that valuation remains odd in Y.
Either an extra copy in X_r pays at least r through V, or X_r is
±2 modulo 5 and H_r≥r/4. The indices strictly increase through
divisors of m, so this process ends. The new indices never coincide
with a prime power, and the predecessor of each is determined by
removing its largest prime once. Thus paths from distinct starting
groups do not intersect, and their terminal contributions are fresh.

## Unchanged groups at B=4

We are left with groups where X_q equals the power in P for each q.
For p=5 all q≡1 mod 5, so H_q≥q/4. For p≠5, use the half of
F with no factor 5. For odd t write c(t)=1 for t≡1,7 mod 8 and
−1 otherwise. Put

    U(t)=2^t+1−c(t)2^((t+1)/2),     G=U(d)/U(g).

By [the half identities](BinaryHalves.md), G is an integer divisor of F.
It exceeds one since d≥3g. Checking t modulo 8 gives U(t)≡1 or 3
modulo 5 according as t≡1 or 3 modulo 4. If p≡3 mod 4 then G
is 2 or 3 modulo 5. Thus at least one full X_q in G is not −1
modulo 5 and H_q≥q/4.

For p≡1 mod 4, G≡1 mod 5. In fact

    v₅(G−1)=1+v₅(p−1).

To see this take y=2^((g+1)/2), z=c(p)2^((d+1)/2) and s=−c(g).
Then 2(U(d)−U(g))=(z−y)(z+y+2s). The ratio z/y is 1 mod 5
by p mod 8. Also g≡1 mod 4 so y≡±2 mod 5 and the second factor
is a unit. Squaring the ratio and lifting at 2^4 gives valuation
1+v₅(g)+v₅(p−1) for z−y. Here 5∤g.

Let h be the minimum v₅(X_q+1) over G. If h>0 then G≡±1 mod 5^h
and the sign is positive. Hence d≡1 mod 5^(h−1). For a minimiser,

    2^(v₂(X_q+1)−1) H_q 5^h = 1+kd,     k≥1.

Then 5^(h−1)|k+1, giving H_q≥d/20. If h=0 the same bound is immediate.

## Unchanged groups at B=2 and the total

Use the unchanged-group proof in [FiveDispersion](FiveDispersion.md).
For p≥7 the sign in P≡±1 mod 5^h must be positive when h>0, since
2^d+2^g+2 is nonzero modulo 5. Thus 5^(h−1)|p−1 by lifting
and the preceding cost argument applies. The p=5 case is immediate.
For p=3 and j≥2 that note gives H_q≥d/(50·5^v₅(j−1)) using
3P=x²−x+1 with x=2^g. The total additional logarithmic loss from
these valuations is at most Ω(m) log₂(5)/4 by the factorial bound.
Together with the omitted d=3 this fits the stated 7Ω(m), since
log₂(50)+log₂(5)/4<7 and log₂(3)<7 for the omitted term.

[Integer controls](check_five_transfer.py) and [output](five_transfer.log)
test the congruences, sample replacements and small direct comparisons.
[Lean](FiveTransfer.lean) checks only the local arithmetic in the
[axiom log](FiveTransfer.log). This is a written proof.
