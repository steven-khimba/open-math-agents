# Infinite exclusions by the phase of a repeated odd exponent

Let \(z^e\) be the unique repeated odd prime power of a unitary perfect number. These exclusions concern \(t=v_2(e)\), the phase of the odd-prime exponent \(e\). They apply to every binary exponent \(a=v_2(n)\).

## Whole-phase exclusions for the H2 range \(z<1269\)

If \(v_2(e)=t\), then \(z^{2^t}+1\mid z^e+1\). Every discovered odd prime factor of this fixed divisor is therefore forced. Follow the successors \(p+1\) of each forced prime \(p\ne z\). If two copies of a prime other than \(z\) are required, its simple receiving capacity is exceeded. This excludes every \(e\) in the phase. The replay ignores demand at \(z\), since that capacity changes with \(e\).

At \(t=0\) the replay factors \(z+1\) completely. For \(t>0\), it finds every prime divisor \(p\le10^6\) of \(z^{2^t}+1\) by testing \(z^{2^t}\equiv-1\bmod p\). Such an odd prime has \(\operatorname{ord}_p(z)=2^{t+1}\) and hence \(p\equiv1\bmod 2^{t+1}\). The replay counts each discovered initial \(p\) once, irrespective of its initial multiplicity, and factors its successors exactly. This weakens the screen and preserves every exclusion.

| \(t=v_2(e)\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nonbinary collisions | 146 | 191 | 147 | 174 | 140 | 146 | 138 | 157 | 75 | 71 | 71 | 84 | 57 |
| Additional exclusions using the binary seed | 44 | 8 | 14 | 0 | 2 | 2 | 0 | 1 | 1 | 1 | 0 | 0 | 0 |

The result comprises **1,670 whole-phase exclusions**, comprising 1,597 collision exclusions and 73 additional seed exclusions. For example, 199 bases are excluded for every exponent congruent to 2 modulo 4. Replay uses a standard-library integer sieve, modular exponentiation and trial division. Its controls leave the repeated parts \(3^2\) of 90 and \(5^4\) of Wall's number eligible.

    python3 -B experiments/h2_repeated_exponent_phases.py

For odd exponents, the only bases left by this screen are
`3, 5, 7, 13, 31, 61, 103, 127, 223, 433, 487, 823, 853, 991`.
The base 5 additionally requires `v₂(a)=1`. Every base in this list except 3 and 5 is 1 modulo 3.

Unresolved phases may have all their initial prime factors above the search limit or may have a forced closure with no detected collision.

## When the repeated row forces simple 3

Suppose \(z\ne3\) and a forced successor closure starting at \(z^e\) supplies 3. An odd \(a\) is impossible because \(3\mid2^a+1\), a second demand. If \(a\) is even, let \(j=v_2(a)\ge1\). The Fermat number \(F_j=2^{2^j}+1\) divides \(2^a+1\), and \(F_j\equiv2\bmod3\). It has a prime divisor \(r\equiv2\bmod3\).

If \(r\ne z\), it is simple. If it is already in the forced closure, it has an incoming nonbinary supply and \(r\mid F_j\) supplies a second copy. If it is outside the closure, its successor \(r+1\) is a new payment into 3. Both are impossible. Thus the only possible prime divisor of \(F_j\) congruent to 2 modulo 3 is \(z\). In particular \(z\mid F_j\) and \(z\equiv2\bmod3\). For \(z<1269\), exact modular exponentiation leaves only \(z=5,17,257,641\) with \(j=1,2,3,5\), respectively. The search is finite since \(\operatorname{ord}_z(2)=2^{j+1}\) must divide \(z-1\).

Consequently every odd \(e\) with \(z\equiv2\bmod3\) either has one of those four repeated bases and its prescribed binary phase, or is excluded: the repeated row pays directly into 3. An odd \(e\) with \(z\equiv1\bmod3\) and even \(v_2(z+1)\) is also excluded. Its odd successor part is \(2\bmod3\) and therefore contains a simple \(r\equiv2\bmod3\), forcing 3.

For a base outside the four exceptions and distinct from 3, a candidate necessarily contains simple 3. Odd \(a\) supplies it directly, so no odd simple prime can be \(2\bmod3\). Even \(a\) forces a simple seed factor \(r\equiv2\bmod3\), whose successor supplies 3. It is the only odd simple prime in that residue class and \(v_3(r+1)=1\). In either binary phase, a closed nonbinary cascade from \(z^e\) must avoid 3.

## Forcing arbitrarily many repeated odd primes within any phase

Fix an odd prime \(z\), a nonnegative integer \(t\), and a positive repeat cap \(K\). There is an odd positive integer \(M\) such that **every unitary perfect number with the prime power \(z^e\), \(v_2(e)=t\), and \(M\mid e\)** has more than \(K\) repeated odd bases. This also applies beyond \(z<1269\).

Choose \(K\) distinct odd target primes \(s_i\ne z\). Seek primes \(r\) satisfying

$$
 r\equiv 1+2^{t+1}\pmod{2^{t+2}},\qquad
 r\equiv -1\pmod{s_i^2}\quad\text{for all }i,\qquad
 \left(\frac{z}{r}\right)=-1.
$$

The first congruence fixes \(r\bmod4\). By quadratic reciprocity the last condition can be imposed by choosing one nonzero residue for \(r\bmod z\), with the Legendre sign at \(z\) chosen accordingly. The moduli are coprime. The Chinese remainder theorem produces a coprime residue class, so Dirichlet's theorem supplies \(K\) distinct primes \(r_j\) in the class, all larger than \(z\) and the target primes. By Euler's criterion, \(\operatorname{ord}_{r_j}(z)\) has 2-adic valuation \(t+1\). Thus \(\operatorname{ord}_{r_j}(z)/2=2^t m_j\) with \(m_j\) odd. Take \(M=\operatorname{lcm}_j m_j\). Then \(z^e\equiv-1\bmod r_j\) throughout the stated progression, so all \(K\) primes \(r_j\) are forced factors of \(n\).

If \(z\) is repeated and \(n\) had at most \(K\) repeated odd bases, at least one of the \(K\) forced primes \(r_j\) would be simple. Its successor has every \(s_i^2\) as a divisor, so all \(K\) targets would be repeated in addition to \(z\), a contradiction. When \(e=1\) is algebraically allowed by a progression, restrict the conclusion to \(e\ge2\) as required for \(z\) to be repeated.

This proves an obstruction in every phase. It gives one family of progressions from each choice of target primes and witnesses, while unrestricted exponents can avoid those progressions.
