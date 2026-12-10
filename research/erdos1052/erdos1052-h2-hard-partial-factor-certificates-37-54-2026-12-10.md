# H2 exponents 37–54: 40 of 41 hard pairs excluded by partial factors (2026-12-10)

> The [later binary-seed theorem](erdos1052-h2-1201-definitive-exclusions-2026-12-10.md) closes both remaining 1201 pairs. The counts below describe the factorisation methods and their historical dispositions.

The full-GP cascade left 41 incomplete pairs after the stronger partial screen
for `37 ≤ e ≤ 54`. An independent partial-factor route now excludes 40. The
only pair still unresolved in this exponent range is `(z,e) = (1201,47)`.

## Certificate method

`experiments/h2_hard_partial_37_54.py` downloads candidate factors of
`z^e+1` in its `run` mode and saves them in the certificate. FactorDB supplies
candidate data only. The offline `verify` mode:

1. verifies each initial factor product exactly;
2. determines primality locally with rigorous PARI/GP `isprime` calls;
3. partially factors reachable successors with `factor(p+1,10^7)`;
4. verifies every successor product and primality flag locally; and
5. reconstructs the demand graph until a simple prime receives at least two
   incoming copies.

Composite cofactors add no demand to the partial graph. This makes the screen
weaker and preserves the validity of every collision found.

The saved certificate
`experiments/reports/h2_hard_partial_37_54_certificates.json` pins all source
record identifiers, initial candidates, successor factors, and exact demand
witnesses. Strict offline replay reports:

    VERIFY OK: {'EXCLUDED': 40, 'UNRESOLVED': 1}

The witnesses use only small receiving primes. Across the 40 exclusions they
are drawn from `3,5,7,11,13,17,19,41,43,59,73,173`. Exact per-pair counts are
stored in the certificate and printed by the deterministic `run` command.

## Remaining pair `(1201,47)`

The initial component has the verified partial factorisation

    1201^47 + 1 = 2 · 601 · Q,

where

    Q = 4556347931854305528513153645722607808721441271099325377589638334918756640363539923961703462464512250609171757452263724847803072959243065787601.

PARI proves that `Q` is composite and not a perfect power. FactorDB record
`1100000000012348063` also leaves it unfactored. The known successor chain is

    601 → {7,43}, 43 → 11, 11 → 3.

Thus `601,7,43,11,3` already have full simple capacity. Any surviving
factorisation of `Q` must be squarefree, and every prime divisor `r` of `Q`
must avoid

    r ≡ -1 (mod 3, 7, 11, 43, or 601).

In particular all prime divisors of `Q` must be `1 mod 3`, since `Q = 1 mod
3` and even one `2 mod 3` divisor would force a second such divisor and
overfill 3. These are necessary survival conditions and do not yet exclude
the pair.

There is an additional cyclotomic restriction. Here `Q = Φ₉₄(1201)`, and
`47 ∤ Q`. Every prime divisor of `Q` is therefore `1 mod 94`. Combining this
with the saturated-3 condition shows that every prime divisor in a surviving
factorisation must be

    r ≡ 1 (mod 282).

More generally, for an odd prime exponent `e`, a remaining `Φ_{2e}(z)`
cofactor whose prime divisors do not include `e` has all prime divisors `1
mod 2e`. If the forced closure of `z+1` has already filled the capacity at 3,
survival sharpens this to `1 mod 6e`. This class-wide restriction is useful
for future factoring or sieve work, but it does not contradict the present
value `Q ≡ 1 mod 282`.

## Replay

From `experiments/`:

    python3 h2_hard_partial_37_54.py verify reports/h2_hard_partial_37_54_certificates.json
    python3 -m unittest tests.test_h2_hard_partial_37_54 -v

`run` regenerates the certificate using the FactorDB API. `verify` is the
proof replay and performs no network access.

## Updated H2 frontier

The cascade work now leaves one incomplete pair in each completed exponent
range: `(1201,32)` for `19 ≤ e ≤ 36` and `(1201,47)` for `37 ≤ e ≤ 54`.
It also leaves the complete cascade survivor `(3,19)` and the eleven pairs
from `e ≤ 18`. Exponents `e ≥ 55` remain unchecked.
