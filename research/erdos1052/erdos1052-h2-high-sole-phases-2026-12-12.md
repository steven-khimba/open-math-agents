# Stronger divisibility conditions for repeated bases 11, 19 and 41

Let N be unitary perfect with a sole repeated odd prime power
\(z^e\), where \(e\ge3\). The following are local computer-assisted
necessary conditions, pending independent review and Lean formalisation.

| z | Earlier exponent condition for \(A=v_2(N)\ge14\) | Condition from this replay |
|---|---|---|
| 11 | \(v_2(e)=1\) or \(2^{11}\mid e\) | \(v_2(e)=1\) or \(2^{12}\mid e\) |
| 19 | \(2^{11}\mid e\) | \(2^{13}\mid e\) |
| 41 | \(2^{11}\mid e\) | \(2^{16}\mid e\) |

The comparison is to the [repository table](erdos1052-terminal-prime-bounds.md#further-exponent-restrictions-on-the-nine-bases).
The previous nine-base and exponent scripts were also replayed locally.
Some higher exclusions overlap earlier work, especially for 257.
No priority claim is made. The rows still admit unbounded e.

## Why the high valuations fail

Put \(t=v_2(e)\). Since \(e/2^t\) is odd, every prime divisor
of \(z^{2^t}+1\) is a divisor of \(z^e+1\) and is distinct from z.
Such a prime p must be simple. Each odd prime power dividing its
successor must be supplied to the corresponding prime in N. Two
copies of any prime other than z contradict simplicity. We count
each directed edge only once and stop at z.

There is also a short residue obstruction for even e and \(z>3\).
The odd part of \(z^e+1\) is \((z^e+1)/2\) and is 1 modulo 3.
If it has a prime factor p congruent to 2 modulo 3, it has at least
two such factors counted with multiplicity. A repeated factor already
contradicts simplicity. Distinct factors would both supply 3, again
impossible. Neither argument requires factoring the full repeated
successor or knowing A.

Here are the individual steps extending the earlier table. Each
displayed p satisfies \(z^{2^t}\equiv-1\pmod p\).

| z | t | p | Obstruction |
|---|---|---:|---|
| 11 | 11 | 1691123713 | p supplies both 7 and 6397, and 6397 supplies 7 |
| 19 | 11 | 286721 | p is 2 modulo 3 |
| 19 | 12 | 3141385388033 | p is 2 modulo 3 |
| 41 | 11 | 147457 | p supplies 4337, whose successor contains 9 |
| 41 | 12 | 7815169 | p supplies 5 and 3089, and 3089 supplies 5 |
| 41 | 13 | 30668259329 | p is 2 modulo 3 |
| 41 | 14 | 8159233 | p forces 4079617 then 7937, whose successor contains 81 |
| 41 | 15 | 65537 | p is 2 modulo 3 |

## Low valuations and the small binary exponents

The [unlimited-return replay](erdos1052-h2-unlimited-returns-2026-12-12.md)
forces \(v_2(A)=1\) for these three bases. None is an exceptional
Fermat factor. Its small-A checks and second interval cover every
other possibility. Consequently simple 5 is supplied by the binary
seed and supplies 3. Every other simple prime except 3 must be
1 modulo 3. Odd e is impossible by that replay.

The [certificate checker](../../experiments/h2_sole_high_certify.py)
also checks the earlier low witnesses for these three bases, drawing
on the [previous exponent script](erdos1052-sole-core-exponent-phases.py).
A divisor 2 modulo 3 of the odd repeated successor forces a forbidden
prime. The same applies to a divisor of a forced simple successor
if it is coprime to z. In particular 5 cannot be supplied again.
For the remaining two low valuations of base 19, 181 forces both 7
and 13 and hence two copies of 7, while 97 supplies 49.

## Verification

Run the following from the repository root. The first pair uses
only the standard library. The second pair requires SymPy.

~~~sh
python3 -IS experiments/h2_unlimited_returns.py
python3 -IS experiments/h2_sole_high_certify.py
python3 -B experiments/h2_unlimited_crosscheck.py
python3 -B experiments/h2_sole_high_verify.py
~~~

The [Lucas records](../../experiments/reports/h2_sole_high_lucas.json)
give a complete factorisation of each certified prime minus one and
a witness whose order is that full value. Starting at 2 the checker
verifies the smaller factors first. It checks modular divisibility
and either a residue obstruction or explicit successor edges for
each distinct base and valuation. The second verifier regenerates
successor collisions from the [root list](../../experiments/reports/h2_sole_high_roots.txt)
by factorisation. All its primes are below \(2^{64}\).

The [first scan](../../experiments/h2_sole_high_scan.cpp) tests candidates
\(p=1+k2^{t+1}\) with \(k\le2^{20}\) that fit in a 64-bit word.
The [gap scan](../../experiments/h2_sole_gap_scan.cpp) tests larger
multipliers for selected pairs. Composite candidates are discarded.
Discovery does not enter the proof. A missing factor is inconclusive.

The completed replay checked 458 Lucas witnesses and 127 distinct
high-valuation pairs. Of these, 67 used the residue argument and 60
used a successor collision. The additional low-valuation checks close
each gap up to the bounds in the table, apart from valuation one at
base 11. The counts include known exclusions.
