# Inherited collisions in families of fixed cores

An odd multiple of an exponent retains every ordinary-prime
supplier collision already forced by the smaller core shift.
For instance, \(5^6+1\) supplies 13 and 601, and both shifts
supply 7. The same collision holds for every odd multiple
of 6 since \(5^6+1\) divides \(5^e+1\) in that range.

Each odd prime \(\ell\) in the checked data excludes all
\(e=2^s\ell k\) with \(k\) odd, for any binary exponent \(a\).

| Core base \(q\) | \(s=v_2(e)\) | Forbidden odd prime factors of \(e\) |
| --- | ---: | ---: |
| 3 | 0 | 102 |
| 3 | 1 | 139 |
| 3 | 2 | 124 |
| 5 | 1 | 153 |

The last row contains every odd prime up to 29. Thus any
surviving \(5^e\) case with \(v_2(e)=1\) and \(e\ge6\)
has \(e\ge62\).

## Exact verification

    python3 verify_inherited_core_collisions.py

Each row contains two paths to the same ordinary prime.
The verifier checks the initial modular powers, each shift
divisibility, the distinction of the final suppliers or divisibility
by a square, and primality of all listed vertices. It uses trial
division for small numbers and recursive Pocklington certificates
for the larger numbers. None of the 518 exclusions uses a probable prime.

The small-root search reproduces 514 certificates.

    python3 find_modular_core_collisions.py 20000000 2000 data.json q s

A nontrivial root is tested at primes congruent to
1 modulo \(2^{s+1}\ell\). Its order for base \(q\) divides
\(2^{s+1}\ell\) and is not a divisor of \(2^s\ell\).
The remaining possibility is order \(2^{s+1}\), which is already
a root of the base seed \(q^{2^s}+1\). This sieve only finds witnesses.
The verifier proves every exclusion independently of search coverage.
The \(q=5\) row includes four additional certificates from larger roots.

Lean verified the supplier-path deduction, the odd-multiple
inheritance, and the sample core \(5^6\) in
[InheritedCoreCollision.lean](InheritedCoreCollision.lean).
The entire 518-row data set was replayed by the exact Python verifier.
