# A descent in the coefficient product

Let a primitive 4-full solution have two odd fourth powers. Use [the usual notation](descent.md), so the even term is E = 8mnW with W=m²+n² and n=2ᵏh for k ≥ 1 and h odd. Suppose W=w⁴. Then

1. k ≥ 3. If k = 3, the odd parameter u has a prime 3 or 5 modulo 8 to odd valuation.
2. If k ≥ 5, there is a smaller primitive 4-full solution whose fourth-power-free coefficient product is a **proper divisor** of the original D. More precisely it is D divided by the fourth-power-free part of one of two coprime factors of m, with the larger of those two parts available for the division.

## Proof

Parameterise the primitive Pythagorean triple (m,n,w²) by

    m = (r+s)(r−s),     n = 2rs,     w² = r²+s²,

where r>s>0 are coprime and of opposite parity. Let t be the even parameter and u the odd one. Thus v₂(t)=k−1. Every odd prime of any of r+s, r−s, t, u belongs to just one of these four integers, since the parameters are coprime and of opposite parity. All these odd prime valuations are at least four.

First, 2 divides t, and v₂(t)=1 would give w² ≡ 5 modulo 8. Also each odd prime p of m has 2 a square modulo p since w² ≡ 2s² modulo p. Consequently each of r+s and r−s is ±1 modulo 8. If v₂(t)=2, then t≡4 modulo 8. Since t+u is ±1 modulo 8, u is 3 or 5 modulo 8. Thus at least one of its prime factors is 3 or 5 modulo 8 to odd valuation.

For k ≥ 5 the integer t itself is 4-full. Thus **each** of the equations

    s + r = r+s,        s + (r−s) = r

is a primitive 4-full identity of smaller height. In each equation the two parameters occur as terms, and exactly one of the two factors r+s and r−s is retained. The height is at most r+s ≤ m < E. Equality of summands in a primitive identity would force the terms 1,1,2, impossible for 4-full terms.

Write f(z) for the product of p raised to the exponent vₚ(z) reduced modulo four. The product of the three terms in the first equation is E divided by 16(r−s)W, and in the second it is E divided by 16(r+s)W. Since W is a fourth power and the discarded odd factor is coprime to all retained terms, the new coefficient products are exactly D/f(r−s) and D/f(r+s). They cannot both equal D. Otherwise m would be a fourth power, so w⁴−m²=n² would be a positive square equal to a difference of fourth powers, contrary to Fermat's right triangle theorem. This proves the claimed descent.

## Application to 434

The only remaining triple at D=434 after the other tests is (434,−1,1). Its exceptional odd primes are 7 and 31, both 3 modulo 4. Every odd prime of W is 1 modulo 4, so W is a fourth power. Since v₂(E)≡1 modulo 4, k≡2 modulo 4. The first part forces k ≥ 6. The second gives a new primitive solution with coefficient product D divided by at least 7, hence at most 62. This contradicts [the earlier bound](coefficient-bound.md). No assumption on which prime is in which factor is necessary.

More generally if all exceptional odd primes are 3 modulo 4 then W is a fourth power. The valuation at 2 in E is at least six. For valuation at least eight, both smaller equations above apply, and the discarded nontrivial coefficient has a prime 7 modulo 8 since 2 must be a square modulo it. The resulting solution may no longer have odd fourth powers, so the descent need not iterate.

## Computation through 512

Run python3 beyond.py 512 401 in this directory. The log replay512.log has 117 local survivors, 40 after rank tests, and only (434,−1,1) unresolved by that script. The direct proof above handles that case independently of the auxiliary sieve. The script now skips the impossible k=2, W=w⁴ branch by the square modulo 8 argument. The earlier exploratory interval512.log predates that improvement. Together with [the preceding intervals](after257.md) this gives D ≥ 513, hence c³/rad(abc)⁴ > 2052.

## A different descent with one exceptional odd prime

When both odd terms are fourth powers and there is only one exceptional odd prime p, the [single-prime argument](descent.md) places p in W and gives even k. Thus m and h are fourth powers, and both m² and n² are fourth powers. The smaller identity m²+n²=W is primitive and 4-full, since v₂(n²)=2k ≥ 4. Its coefficient product is exactly the odd part of D, a proper divisor because v₂(E)=k+3 is odd. In particular (514,−1,1) would require a primitive solution at 257, which has already been excluded.

## Through 600

Run python3 interval600.py for the interval 513 to 600. The complete log is replay600.log. It records 96 local survivors, 39 after rank tests and no unresolved cases. The preliminary logs beyond576.log and interval600.log were stopped in favour of this calculation and are not evidence of completion.

* The case (514,−1,1) uses the single-prime descent above.
* At 577 the two difference cases have quotient coefficient 577. Run python3 central.py 577 and python3 check577.py. The argument in [after257.md](after257.md) applies with conductor 21307456 = 4616² and sign +1. All 23080 terms agree with the separate point-count computation. The outward-rounded interval lies strictly between 6.05275 and 6.05276, and the independent lower bound exceeds 6. Thus the quotient has rank zero. For (1,−577,1) run python3 sum577.py. The paired sieve at modulus 1154 uses the curve with coefficient −577 twice, saturation at 2 via 3 and 7, and saturation at 577 via 20771 and 41543. The intersections at 1109, 9041 and 9241 contain 2496, 128 and 0 pairs respectively.
* For (583,−1,1) the calculation omits the forced coordinate test at 11 in the auxiliary elliptic sieve. This can only enlarge the surviving set. For the auxiliary (484,−53,1), imposing the condition at 53 suffices to obtain an empty common image at 7.

For an enumeration check run python3 coverage600.py. It independently factors the coefficient products by iterating over divisors and trying signed triples, tests local solubility by direct addition of fourth-power residues, and compares with the original enumeration. Both give 558 locally viable triples for D ≤ 600 having a prime above 11. The rank-survivor lists match the earlier batch calculation on all 217 triples. This checks coverage and log consistency only. The proof still requires the separate cases 97, 226, 239, 257, 382 and 434 described in these notes, and the prior exclusion for support through 11.

The resulting necessary bound is **D ≥ 601**, hence c³/rad(abc)⁴ > 2404. It does not impose any upper bound on D.
