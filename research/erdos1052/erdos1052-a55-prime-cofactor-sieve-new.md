# Prime-cofactor elimination for the saved a55 parent

The 189 unresolved stripped cyclotomic cofactors were screened for primality,
without attempting to factor them.  Exactly four passed PARI/GP's probable-
prime screen, and all four were then proof-certified prime by `isprime`:

| missing-layer record `(s,e,d)` | cofactor bits | component bits |
|---|---:|---:|
| `(3,446,446)` | 704 | 704 |
| `(11,194,194)` | 665 | 665 |
| `(227,62,62)` | 462 | 470 |
| `(25391,32,32)` | 468 | 469 |

Every prime cofactor exceeds the 401-bit upper endpoint of the parent row
interval.  The factors stripped before this test were either fixed prefix or
support primes, which cannot be the one new base, or members of the 15-prime
shared-factor set already excluded by the exact interval-power and successor-
smoothness tests.  Therefore no prime divisor of any of these four components
can supply the required new base.  All four records are eliminated.

This improves the certified frontier to:

- **185** unresolved cyclotomic components;
- **63** unresolved components at most 512 bits;
- at most **112,520** candidate prime-power rows; and
- at most **370** exponent-one prime rows.

The prime-power union bound falls by 2,295, the sum of `bit_length-1` for the
four certified prime cofactors.  The exponent-one bound falls by two per
eliminated top-layer component.

[`erdos1052-a55-prime-cofactor-sieve.py`](erdos1052-a55-prime-cofactor-sieve.py)
hash-pins and reconstructs the saved parent and all 189 post-diagnostic
cofactors, repeats the exhaustive probable-prime selection, proof-certifies
the four selected cofactors, verifies their exact relationship to the
cyclotomic components, reproduces the improved bounds, and snapshots the
saved branch bundle before and after the read-only run.

The probable-prime result for every other cofactor is used only to select
proof candidates, not as a compositeness certificate or factorisation.  This
result closes four records in the closest saved parent; it does not close the
remaining 185 records, the parent continuation, or Erdős 1052.
