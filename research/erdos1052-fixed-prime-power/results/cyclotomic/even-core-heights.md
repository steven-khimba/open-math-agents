# Even-core height exclusions

Write \(e=2^s m\), with \(s\ge1\) and \(m\) positive odd. For each
of these 59 pairs, every binary exponent is excluded for H2 at the
indicated \(q,s\). These entries refine the exponent-side table of
Hargrave's Theorem H.

| \(q\) | Additional excluded values of \(s\) relative to that table |
| --- | --- |
| 11 | 9, 10, 11, 14, 15, 19, 27, 28, 31, 35 |
| 17 | 8, 11, 12, 13, 19, 24, 26, 36, 38 |
| 19 | 8, 9, 14, 16, 17, 22, 23, 26, 39 |
| 23 | 7, 8, 9, 10, 15, 18, 19, 39 |
| 41 | 15, 17, 18, 28, 31, 36, 39 |
| 53 | 5, 11, 14, 19, 21, 22, 29, 34 |
| 257 | 13, 14, 15, 17, 18, 20, 21, 36 |

The same Lean theorem has seven additional odd-divisor certificates.
The (q=257, s=11) row also follows from the published residual table.

| \(q\) | \(s\) | Odd divisor \(d\equiv2\bmod3\) |
| ---: | ---: | ---: |
| 11 | 16 | 149300051969 |
| 19 | 12 | 3141385388033 |
| 19 | 18 | 1671522942977 |
| 23 | 16 | 77443760129 |
| 41 | 14 | 110135738369 |
| 41 | 16 | 132287621890049 |
| 257 | 11 | 114689 |

Six further height classes are excluded for every binary exponent
by repeated ordinary demand inside an inherited core. The first
prime in each path divides \(q^{2^s}+1\), so the certificate also
applies when its exponent is multiplied by any odd cofactor.

| \(q\) | \(s\) | Forced path or paths | Repeated prime |
|---:|---:|---|---:|
| 17 | 14 | \(29918035969\to1049\) | \(5\), since \(25\mid1050\) |
| 23 | 12 | \(725041153\to211\to53\) | \(3\), since \(9\mid54\) |
| 41 | 12 | \(3391489\) and \(3391489\to229\) | \(5\) in both shifts |
| 41 | 13 | \(30668259329\) | \(3\), since \(9\mid30668259330\) |
| 53 | 13 | \(497221633\) and \(497221633\to13\) | \(7\) in both shifts |
| 257 | 12 | \(319489\to5\) and \(319489\to743\) | \(3\) in both shifts |

The [Lean certificate](CoreHeightCollisions.lean) checks the
Pratt witnesses for the starting primes, their seed divisibility
by modular squaring, and every repeated-demand step. All six
theorems use only propext, Classical.choice, and Quot.sound.

The same file checks twenty-two more height classes. The indicated
suppliers are forced through prime divisors of the initial seed
or through divisors of an earlier supplier's shift.

| (q) | (s) | Forced supplier or suppliers | Repeated prime |
| ---: | ---: | --- | ---: |
| 11 | 12 | 72019615177179018262963851313153 and 298261 | 167 |
| 17 | 15 | 9516181291009 forces 951618129101 | 3 |
| 17 | 16 | 109 and 47459 | 5 |
| 17 | 17 | 330301441 and 1901592577 | 37 |
| 19 | 13 | 269 | 3 |
| 19 | 15 | 47 and 761 | 3 |
| 23 | 17 | 5 and 1301 | 3 |
| 23 | 20 | \(159979143169\to179\) | 3, since \(9\mid180\) |
| 23 | 21 | 15923 and 593633, children of 16239254568961 | 3 |
| 41 | 9 | 1189032961 | 13, since \(13^2\mid1189032962\) |
| 41 | 10 | 133121 and its child 11 | 3 |
| 41 | 11 | 12289 and its child 1229 | 5 |
| 41 | 19 | 28559899 | 5 |
| 41 | 22 | \(3876971347969\to1786622741\) | 3, since \(9\mid1786622742\) |
| 41 | 24 | \(9688640913409\to17\) | 3, since \(9\mid18\) |
| 41 | 26 | 101891 and 1707179, children of 347892350977 | 3 |
| 53 | 12 | 6761 | 7 |
| 53 | 15 | 13 and 1231 | 7 |
| 53 | 16 | 173 and 2843429 | 3 |
| 53 | 17 | 786433 and 147849217 | 11 |
| 53 | 20 | 815611772929 and its child 3169 | 5 |
| 257 | 16 | 35747 | 3 |

Lean checked `no_witness_extra_core_height` with the same three axioms.
The \(q=17,\ s=15\) root was found with Pollard’s \(p-1\) method;
its child has shift divisible by 9. Both primality and the modular
seed divisibility are checked by the kernel.
The result holds for every binary exponent and every positive odd
cofactor of (2^s).

The starting point is cbastean's even-core observation. If \(q\ne3\)
and \(e\) is positive even, the odd part \(N=(q^e+1)/2\) is 1
modulo 3. Suppose an odd divisor \(d\equiv2\bmod3\) of \(q^e+1\)
is known. Then both \(d\) and \(N/d\) have a prime divisor
congruent to 2 modulo 3. If the two prime divisors coincide the
ordinary prime is demanded twice by the seed. Otherwise the two
primes each supply the ordinary prime 3 through their shifts.
Either alternative contradicts the incidence balance. This version
takes arbitrary \(d\); the replay need not verify its primality.

For each listed row, an exact modular witness gives
\(q^{2^s}\equiv-1\bmod d\). Odd-multiple inheritance makes \(d\)
divide \(q^e+1\). The [Lean file](EvenCoreHeights.lean) checks every
modular witness by repeated squaring, proves the obstruction from
the local supplier budget, and proves exclusion for arbitrary odd
\(m\) and every \(a\) in the official fixed-core witness. Its final
theorem uses only propext, Classical.choice and Quot.sound.

[cbastean's even-core proof](https://github.com/cbastean/open-math-agents/blob/ae93162ceee27bdf36b3e0f8ec5c7b0329ef1ec8/research/erdos1052/EvenCoreSeed.lean) · [Hargrave's statement of Theorem H](https://doi.org/10.5281/zenodo.24709184)

## The smallest surviving exponents

Four further height classes are excluded when \(a=2n\) with \(n\)
odd. The binary seed then demands 5, which supplies the ordinary
prime 3. The indicated core paths demand 5 again or supply 3 again.

| \(q\) | \(s\) | Path from a core root |
| --- | ---: | --- |
| 11 | 6 | \(316955440822738177\to251\) |
| 23 | 6 | \(1260241990896941895937\to307\to11\) |
| 41 | 9 | \(218416129\to5\) |
| 53 | 10 | \(268662329640961\to692068381\to71\) |

[EvenCoreSeedCross.lean](EvenCoreSeedCross.lean) checks the Pratt
certificates and proves both forms of the collision. The four
theorems require only propext, Classical.choice and Quot.sound.

For \(q=11\), \(s=1\), and \(v_2(a)=1\), there is an additional
restriction on the odd cofactor \(m=e/2\). The exact replay excludes
every odd prime through 181, and also 197, 199 and 211, as a divisor
of \(m\). Each certificate is a bad odd seed divisor, a repeated
ordinary demand inside the inherited core, or an exact prime path
that meets the binary 5–3 chain. The replay uses integer arithmetic
and recursively verified Pocklington certificates. Candidate factors
from a factor database are accepted only after the replay checks
the required divisibilities and, where needed, primality.
[Standalone replay](verify_q11_odd_cofactors.py)

Combining these checks with the residual cases of Hargrave's
Theorem H and its exponent-side table gives the following lower
bounds. For \(q=11\), the separate classification for a single
prime square also excludes \(e=2\). These comparisons use the
published residual classification as an input.

| \(q\) | Consequence for \(e\) |
| --- | --- |
| 11 | \(e\ge382\) |
| 17 | \(e\ge512\) |
| 19 | \(e\ge524288\) |
| 23 | \(e\ge2048\) |
| 41 | \(e\ge1048576\) |
| 53 | \(e\ge262144\) |
| 257 | \(e\ge1024\), the existing lower bound |
