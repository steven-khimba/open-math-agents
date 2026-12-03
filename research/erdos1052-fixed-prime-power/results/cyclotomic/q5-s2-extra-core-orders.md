# Additional odd multiplier exclusions at the second 5-core height

Suppose \(q=5\), \(v_2(e)=2\), and the binary packet owns ordinary \(3\), as it does when \(v_2(a)\ge2\). Write \(e=4m\) with \(m\) odd. The [first inherited-factor certificates](q5-s2-core-terminal-roots.md) exclude 95 distinct odd prime divisors of \(m\). The new exact replay excludes 19 more, including \(23,31,53,67,71,79,83,101,113,127\). Among odd \(3\le m<191\), the only value that passes all 114 exclusions is \(139\). Consequently
\[
 e=4,\qquad e=556,\qquad\text{or}\qquad e\ge764.
\]
In particular \(e=4\) or \(e\ge556\). The assertion leaves \(m=139\) unresolved.

## Inherited-factor checks

If \(\ell\mid m\) is odd, then \(5^{4\ell}+1\mid 5^e+1\). An odd divisor of this inherited number that is \(2\pmod3\) contains at least one ordinary prime \(2\pmod3\). That prime supplies a second copy of ordinary \(3\). No primality assertion about the negative divisor is needed. The replay verifies 13 exclusions this way by exact modular exponentiation.

For \(\ell=67,83,233,271\), the replay checks a prime terminal \(p\) dividing the inherited factor and a divisor of \(p+1\) that is \(2\pmod3\), again forcing ordinary \(3\). For \(\ell=31\) it certifies the prime \(P_{31}=(5^{124}+1)/626\). The chain \(P_{31}\to193\to97\) then forces \(7^2\mid97+1\), contrary to the squarefree ordinary part. For \(\ell=151\), the prime terminal \(110455897\) directly supplies \(7^2\).

The 84-digit \(P_{31}\), the 185-digit \(P_{67}=(5^{268}+1)/626\), and two large prime factors used in the certificates have explicit partial factorizations of their predecessors in the replay. For each integer \(p\), the known prime-power product \(F\) divides \(p-1\) and satisfies \(F^2>p\). For each prime \(r\mid F\), a checked base \(a\) satisfies \(a^{p-1}\equiv1\pmod p\) and \(\gcd(a^{(p-1)/r}-1,p)=1\), which proves primality by Pocklington's theorem. For \(\ell=67\), exact division gives \(83\mid P_{67}+1\). The closed arithmetic certificates replay independently of the factor discovery database.

Run `python3 results/cyclotomic/check_q5_s2_extra_core_orders.py` from the repository root. [Source](check_q5_s2_extra_core_orders.py) · [Output](q5-s2-extra-core-orders.out)
