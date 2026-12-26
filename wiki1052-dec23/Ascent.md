# Prime powers in the binary exponent force distinct payments

Let n be unitary perfect, a = v₂(n) odd, Y = 2^a+1 and X_r = r^v_r(n). An odd prime r is split if at least two distinct prime powers of n have successors divisible by r. This includes the supplier 2. Use the [exact order approach](CrossWiki.md) with prime-power indices.

## Result for unrestricted odd a

Let P consist of primes p dividing a with p ≡ 2 mod 3. Write k = |P|, m = ∑_{p in P} v_p(a), D = ∏_{p in P} p. Put

    C = v₃(n) − 1 − v₃(a)
        + #{split r dividing Y with r ≡ 2 mod 3}.

For k > 0 we have

    C ≥ m − k + 1,
    C (2 log₂ D + k) ≥ k².

In fact the number of copies of 3 received from odd suppliers plus the number of split seeds in the indicated residue class bounds the number of exits below. Each exit supplies a distinct odd factor of n/(2^a Y) counting multiplicity, so this quotient is at least 3 to the power of the larger of the two lower bounds for C. These estimates allow unrestricted splitting and repeated powers. They can be weak when a has few prime factors.

## Proof

For each j = p^i dividing a with p in P and i ≥ 1, take

    L_j = (2^j+1)/(2^(j/p)+1).

Writing x = 2^(j/p), the alternating polynomial x^(p−1)−x^(p−2)+…−x+1 is p modulo 3 since x ≡ −1. Thus choose r_j ≡ 2 mod 3 with odd valuation in L_j. Its order for 2 is 2j. Indeed, any smaller order would divide 2j/p and force x ≡ −1 modulo r_j. The polynomial would force r_j = p, impossible since the order would be even and divide both 2p^i and p−1, hence be 2, forcing p = 3. Therefore the selected primes are distinct and r_j ≥ 2j+1.

Call j an exit if r_j does not divide a. In that case v_{r_j}(Y) = v_{r_j}(L_j) by lifting, since r_j does not divide a/j or the denominator. This valuation is odd. If the seed r_j is unsplit then X_{r_j} ≡ −1 mod 3 and its successor contributes a copy of 3. Otherwise count the split seed itself, which has an extra copy beyond Y. No two exits charge the same supplier or the same split seed. The two types of charge use different prime bases in the quotient. The seed already contributes v₃(Y) = 1+v₃(a) by lifting. Thus the number E of exits satisfies E ≤ C.

Every non-exit uses a different element of P, and the smallest member of P cannot be used because r_j > p. Hence E ≥ m−k+1.

For the second inequality retain only j = p, drawing p → r_p whenever r_p belongs to P. Distinct targets and strict increase give disjoint paths on P, isolated vertices included. The number b of paths is the number of exits among these first powers, so b ≤ E. A path of length l counted in vertices contributes a product at least 2^(l(l−1)/2) by doubling. Sum over paths and apply Cauchy to obtain

    2 log₂ D ≥ ∑ l² − k ≥ k²/b − k.

This proves the claim with E and hence with C.

## Consequences for one split prime

Assume a ≥ 9 and use [the odd case reduction](SharedOdd.md).

* If only 3 is split, v₃(n) ≥ 1+v₃(a)+m−k+1 when k > 0, with the path bound also available.
* If only 5 is split, C = 0 since 3 is unsplit and 5 never divides Y for odd a. Thus P is empty. The earlier reduction excludes 3 dividing a, so **every prime divisor of a is 1 modulo 3**.

There is a further restriction in the 5 branch. Let p be the largest prime divisor of a. Then **(2^p+1)/3 has at least two distinct prime factors, including one congruent to 19 modulo 120**.

Indeed this quotient is 3 modulo 8, and every prime r dividing it has order 2p by the same order argument (3 is absent by lifting). Thus r > p and its valuation in Y is unchanged. The order excludes r ≡ 5,7 mod 8 by the quadratic supplement for 2. Consequently some r ≡ 3 mod 8 has odd valuation, and the unsplit X_r has that same odd exponent. Since 3 already receives its unique copy from 2, every odd X_s other than 3 is 1 modulo 3. Thus r ≡ 1 mod 3. Now (X_r+1)/4 is odd and 2 modulo 3. Every factor other than 5 comes as a full power 1 modulo 3, so 5 divides X_r+1. As the exponent is odd and the unit group modulo 5 has order four, r ≡ −1 mod 5. Combining gives r ≡ 19 mod 120. If r were the sole base, the quotient would be −1 modulo 5, whereas for odd p it is 1 or 3 modulo 5.

Moreover this r cannot be 19 since the order of 2 modulo 19 is 18. It and the forced 19 row therefore give distinct payments to 5. The proof of this paragraph requires exactly one split prime, unlike the general bound above.

## Checks

[Lean](Ascent.lean) checks local residue and counting steps only, with [axiom output](Ascent.log). The [finite controls](check_ascent.py) use SymPy for order, valuation, path and quotient checks. Run `python3 check_ascent.py` to reproduce [their output](ascent_controls.log). The general proof is written, with no claim of a complete Lean verification.

**Finite consequence.** The largest prime p in the single split 5 branch must be at least 103. For each prime p ≡ 1 modulo 3 below 103 the controls exhibit a factor r of (2^p+1)/3 with exact exponent e for which either r^e ≡ 2 modulo 3 or r^e+1 has a prime s ≠ 5 congruent to 2 modulo 3 to odd exponent. The former pays 3 directly. In the latter case s is unsplit so its full power pays 3. Both are impossible. The script rechecks the factorisations by multiplication and recursive primality certificates. For each prime power dividing x−1 it verifies a witness whose order modulo every prime divisor of x contains that prime power, forcing every such divisor to be at least x. This finite cutoff makes no claim that 103 is feasible.
