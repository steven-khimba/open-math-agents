# The remaining `3^13`, `v2(a)=3` phase: divisor-ladder screen (2026-12-10)

Write the binary exponent as `a=8u`, with `u` odd, and suppose the sole
repeated odd component is `3^13`.  The exact replay

```text
python3 -u -B experiments/h2_3e13_phase3_divisor_ladder.py
```

proves the following necessary condition:

> `u>1`, the least prime divisor of `u` is at least 241, and `257` does not
> divide `u`.  In particular `a>=1928`.

This is a new infinite-progression exclusion, not a global closure of the
phase.

## Divisor ladder

If an odd prime `d` divides `u`, then `u/d` is odd.  Consequently every prime
`q` satisfying

```text
2^(8d) = -1 (mod q)
```

also divides `2^(8u)+1`.  Such a `q` is a compulsory simple seed root.  For
every odd prime `d<=239`, the replay stores one root `q`, independently
checks its primality and the modular relation, and follows exact factorizations
of forced successors.  For 50 of the 51 primes it reaches a simple recipient
with demand greater than one.  The most frequent collisions are at the
already forced primes `5,7,17,19` in the `3^13` core.

The root `1697` at `d=53` is the only one without an immediate collision.  In
that case the forced closure of `3^13`, `257`, and `1697` is

```text
simple rows = {5,7,11,13,17,19,43,71,103,257,283,617,1697,398581}
remaining 3-capacity = 4
dyadic cost = 26.
```

The existing exact adaptive forest search then exhausts the deliberately
larger class of all possible continuations in 46,283 states, with greatest
horizon `27263866555416961`.  It does not impose the other binary seed factors
or even the congruence `a=8u`, so its exhaustion excludes the actual
`53|u` progression.

The direct roots were inherited as discovery hints from the checked
`3^11` seed work, except `d=199`, where the small root `1835550529` was found
separately.  The new replay trusts none of that provenance: every root and
every successor factor used in a collision is rechecked exactly.  At
`d=199`, for example,

```text
1835550529 -> 113 -> 19
```

duplicates the `19` already forced by
`3^13+1 -> 398581 -> 19`.

## Endpoints and the 257-adic ladder

At `u=1`, the exact closure for `a=8` has dyadic valuation 20 where the
unitary-perfect identity permits only 9, so this endpoint is excluded.

The fixed seed root `257` supplies a second independent progression
obstruction.  Since `2^8+1=257`, LTE gives, for odd `u`,

```text
v_257(2^(8u)+1) = 1 + v_257(u).
```

Thus `257|u` would put `257^2` in the binary seed, impossible because 3 is
the unique repeated odd prime.  The replay checks the first lifted congruence
modulo `257^2`.

Combining the endpoint, the 51 prime-divisor progressions through 239, and
the lifted 257 progression yields the stated restriction.

## Remaining obstruction

The first untreated odd index is `u=241`.  The known decomposition of
`2^(8*241)+1` exposes `257` and a large unresolved cofactor, but no certified
auxiliary prime root was available for an exact successor collision.  More
fundamentally, a finite divisor table cannot cover prime `u` without a
uniform theorem controlling a primitive divisor of `2^(16u)-1`.  Bang-
Zsigmondy guarantees such a divisor but does not by itself control the
factorization of its successor, which is exactly the missing input needed
for a capacity collision.  Therefore this replay does not claim that the
whole `v2(a)=3` phase is closed.
