# Independent review of the cap-order sieves

Reviewed `ten/cap-new/order.cpp`, `closure-order.cpp` and `indices.py` without
rerunning the production ranges.  The arithmetic sieves and the fixed-closure
exclusions are safe for their stated conditional branch: `3^19` is the sole
repeated odd component and the cap-13 replay has closed.

## Direct order sieve

For height `t`, every relevant prime divisor of the Fermat layer has

```text
q = k 2^(t+2) + 1.
```

The layer is `2 mod 3`, so at least one prime factor is `2 mod 3`.  The code's
starting multiplier is `k=1 mod 3` for even `t` and `k=2 mod 3` for odd `t`,
which is exactly the condition `q=2 mod 3`.  Its upper multiplier

```text
2^(cut-t-2)-1
```

enumerates exactly the candidates below `2^cut`.

For every sieving prime `p`, the stored residue is the exact solution for
`p|q`.  The chunk offset is applied correctly.  Every sieving prime is
strictly below every candidate: for small control heights the explicit
`p<2^(bottom+2)` guard ensures this, while for production heights the fixed
sieve limit is already smaller.  Thus a genuine prime candidate is never
removed merely because it equals a sieve prime.

The GMP test accepts exactly

```text
2^(2^t) == -1 (mod q).
```

The program does not prove that a surviving `q` is prime.  This is safe in the
needed direction: composite survivors can create false hits and thereby lose
an exclusion, while a zero-hit height still excludes every prime candidate.

The multiplier fits in 64 bits because the asserted interval width is at most
50.  Candidate construction and modular exponentiation use GMP.  The native
modular arithmetic is below the 131072 sieve modulus and cannot overflow the
required 64-bit type.

## Fixed-closure sieve

The ten initially forbidden primes are exactly the fixed simple closure of
`3^19`:

```text
5, 7, 11, 13, 23, 31, 131, 389, 2851, 101917.
```

Each already has its unique incoming supply in that closure.  A new seed root
whose successor contains one of them would give a second supply and is
impossible in this branch.

The increasing-prime pass marks a prime `p` forbidden if the odd part of
`p+1`, after removing 3, either contains a square or a previously forbidden
prime.  This induction is sound:

- every remaining odd child is smaller than `p`, so its status has already
  been computed;
- a square supplies two copies to a non-3 base, impossible because every such
  component is simple;
- a forbidden child propagates the same contradiction.

I independently recomputed this classification with exact SymPy
factorisations for all 12,249 primes from 5 through 131071.  All 11,705
forbidden flags agreed, with zero mismatches.

The second residue in `closure-order.cpp` is exactly the solution to
`p|(q+1)`.  Only forbidden primes below the sieve limit are used.  Missing
large closure conflicts, collisions between two retained branches and square
factors directly in `q+1` are not rejected.  Those omissions make the search
strictly more permissive and are therefore safe for a zero-hit exclusion.

## Independent bounded replay

Both programs were rebuilt with C++17 warnings and assertions.  On the small
range `18<=t<=23`, `cut=32`, the direct counts and hits agreed with an
independent enumeration using exact primality tests and factorisation:

```text
t   eligible  direct survivors  direct hits  closure survivors
23       42          8          167772161             1
22       85         14          none                  2
21      170         27          none                  5
20      341         55          none                 10
19      682        103          none                 21
18     1365        208          13631489             36
```

The closure run correctly removes the height-18 hit because its forced
successor closure conflicts with the fixed simple columns.  It retains the
height-23 hit because the only unchecked child is above the sieve limit,
illustrating the intended one-sided relaxation.

## Bookkeeping script

`indices.py` correctly extracts the 42 phase rows, combines them with the
existing collision ledger, checks the historical control hits, validates
every aggregate line against the `cut=224` candidate count, and uses only
complete zero-hit height lines.  On the current files it reports new
conditional exclusions

```text
192, 193, 194, 196, 197, 198, 199, 200
```

and 109 remaining indices between 9 and 200 after all prior phase exclusions.

This script is a bookkeeping check rather than a self-contained certificate.
It trusts the collision JSON and any file matching `orders*.log`; it does not
bind the logs to source hashes or assert the intended complete height ranges.
For a final certificate, pin the two log filenames and their digests, assert
the continuous ranges `195..221` and `192..194`, and independently replay the
collision ledger.  These provenance limitations do not change the safety of
the current source-level exclusions, but they prevent `indices.py` alone from
certifying them.

No production worker or high-cost range was started during this review.
