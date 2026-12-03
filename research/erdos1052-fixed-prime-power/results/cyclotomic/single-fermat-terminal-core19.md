# A fixed-core collision below a prime Fermat terminal

Suppose \(a=2^t\) with \(t>0\), \(F_t=2^{2^t}+1\)
is prime and the repeated part is \(3^{19}\). Then \(t\)
cannot be divisible by any member of \(\{3,4,10,11,14,29\}\).
The conclusion uses the exact Left to Solve witness predicate.
[Lean proof](SingleFermatTerminal.lean)

A prime \(F_t\) belongs to the ordinary forest. Its shift
equals \(2(2^{2^t-1}+1)\). If \(d\mid t\) and
\(2^d\equiv1\bmod k\) for an odd \(k\), then
\(k\mid 2^t-1\) and the quotient is odd. Hence
\(2^k+1\mid 2^{2^t-1}+1\). This forces the following
ordinary primes and their descendants.

| \(d\) | \(k\) | Forced descent | Core supplier of last prime |
| ---: | ---: | --- | ---: |
| 3 | 7 | \(F_t\to43\to11\) | 131 |
| 4 | 5 | \(F_t\to11\) | 131 |
| 10 | 11 | \(F_t\to683\to19\to5\) | 389 |
| 11 | 89 | \(F_t\to179\to5\) | 389 |
| 14 | 129 | \(F_t\to1033\to11\) | 131 |
| 29 | 233 | \(F_t\to467\to13\) | 389 |

The fixed core \(3^{19}+1\) requires 101917, whose
shift supplies both 131 and 389. The shift of 131
supplies 11 and that of 389 supplies 5 and 13.
In each row, the same ordinary prime has two
distinct suppliers, contrary to the balance.
The primality and divisibility facts used in the
table are kernel checked.
