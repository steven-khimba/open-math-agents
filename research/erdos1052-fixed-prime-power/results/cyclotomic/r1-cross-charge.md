# Ordinary primes shared by the binary and core searches

In Hargrave's residual case R1, let \(a=2m\) and let \(w\) count the
copies of \(q\) supplied by the binary side. Together with the
[core bounds](r1-core-charge.md), [further core exclusions](r1-extended-core-charge.md)
and earlier packet exclusions, the [cross replay](r1-cross-charge-check.py)
gives the following lower bounds.

| \(q\) | Newly excluded \(w\) | Minimum remaining \(w\) from these tests |
|---|---|---|
| 11 | 30, 32, 37, 39 | 41 |
| 17 | 31, 33, 34, 43, 44, 45, 54–57, 65–68, 77–80, 88–91, 100, 101 | 102 |
| 19 | 19, 20, 23, 24, 27, 28, 31, 32 | 36 |
| 23 | 32, 34, 36, 38, 40, 42, 51 | 53 |
| 41 | 30, 33, 36, 39, 44, 47, 50, 53 | 58 |
| 53 | 78, 82, 89, 96, 100, 103, 104, 107, 111, 114, 115, 118, 122, 125, 126 | 129 |

For any prime \(\ell\ne3\) dividing \(m\), take the two ordinary
Aurifeuillean packets from \(4^\ell+1\) and the ordinary packet from
\((4^m+1)/(4^\ell+1)\). Their closures are pairwise disjoint and
disjoint from the core closure. Their positive charges have the
[dyadic gain bounds](r1-aurifeuillean-charge.md). The residual
quotient with zero charge is allowed an empty prefix, which is an
overapproximation. With positive charge \(r=w-u-v\), the replay
uses the residual gain lane \(R_r(q,1)\) when screening triples:

\[
 R_u(q,5)R_v(q,1)R_r(q,1)
 \ \le\ \frac{5}{8} R_w(q,1)T^3 .
\]

Each packet's actual gain is within a factor \(T\) of its own lane.
The product of actual gains is bounded by the binary gain after the
fixed \(3,5\) cluster is removed. This justifies the inequality
even when the residual closure is represented by an empty prefix.

None of the six repeated primes divides \(4^m+1\). Their orders
for base 2 are \(10,8,18,11,20,52\) respectively. The first four
orders have the wrong 2-part, and the last two would require
\(5\mid m\) or \(13\mid m\), both forbidden by Hargrave's exponent
sieve. Thus accounting for the residual seed uses the same gain
formula even for \(q=11,19,23,41\). The target gain in all listed
cases is below \(5/(4T)\) after removing \(\{3,5\}\), which rules
out a neutral divided factor. The untouched neutrality argument
uses only the \(\{3,5\}\) exclusion and applies to all six bases.

For \(q=17,w=31\), the binary search leaves a single triple
\((8,23,0)\). Every disjoint union of surviving prefixes contains
\(67,271,577,2311,4621,8191,9241\). The replay proves each
requirement by removing all prefixes containing that prime and
checking that no disjoint triple remains. It then runs the full
[integer core enumeration](r1-core-charge-check.py) with those
seven primes forbidden. All 144 prefixes are checked and none
completes. This closes the last of the five earlier lanes where
the packet arguments had forced \(m\) to be prime.

The same cross test is used for \(q=11,w=37\), for \(q=19,w=20,24,28,32\),
for \(q=23,w=40\), for \(q=41,w=39,53\), and for \(q=53,w=118,125\).
For \(q=17,w=33\), the only charge triple is \((10,23,0)\).
The inclusion-minimal disjoint unions form three rows. Every
actual binary prefix contains one of the rows, so any compatible
core prefix must avoid every prime in that row. The three
separate core replays fail after 149, 395, and 149 prefixes.

For the further \(q=17\) cases the same test with binary prefix
cutoff \(10^5\) gives the following exact counts. The cases
\(w=88,89\) use cutoff \(10^6\). A zero in the second column means the binary
prefixes alone rule out the charge.

| \(w\) | Surviving charge triples | Inclusion-minimal disjoint unions | Core prefixes across all unions |
|---:|---:|---:|---:|
| 34 | 8 | 355 | 5,807 |
| 43 | 5 | 79 | 8,907 |
| 44 | 0 | 0 | 0 |
| 45 | 5 | 139 | 3,266 |
| 54 | 3 | 32 | 11,699 |
| 55 | 0 | 0 | 0 |
| 56 | 4 | 45 | 22,051 |
| 57 | 21 | 762 | 51,405 |
| 65 | 0 | 0 | 0 |
| 66 | 12 | 161 | 70,299 |
| 67 | 0 | 0 | 0 |
| 68 | 15 | 368 | 13,706 |
| 77 | 1 | 6 | 941 |
| 78 | 0 | 0 | 0 |
| 79 | 10 | 88 | 70,655 |
| 80 | 33 | 127 | 11,094 |
| 88 | 0 | 0 | 0 |
| 89 | 6 | 841 | 79,039 |
| 90 | 0 | 0 | 0 |
| 91 | 40 | 920 | 172,135 |
| 100 | 6 | 23 | 10,103 |
| 101 | 0 | 0 | 0 |

In the other cases there is no feasible disjoint triple.
To replay all the exclusions, run

    python3 r1-cross-charge-check.py --verify-low

The core exponents and the allowable odd parts of \(a\) are
unbounded in these computations.
