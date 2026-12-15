# Third cached timeout: exact-state successor exclusion

The 265-digit denominator at which the bounded multi-prune run stopped has
decimal SHA-256
`b716dd4519892de736a3fcdf6fc4973823abdbfe7e81fd53044bfda103806723`.
It is excluded at its exact reached prefix, without factoring the full
denominator.

[`erdos1052-a55-simple5-cached-timeout3-provenance-discovery.py`](erdos1052-a55-simple5-cached-timeout3-provenance-discovery.py)
is a bounded, read-only replay. It intercepts the denominator before
factorisation, fails closed unless the budget is 18 and the complete 20-row
prefix equals the certificate literal, and recomposes the complete residual
numerator and denominator. It refuses cache misses and target factorisation in
all retained factor mappings. The revised replay exited 0; the protected
frontier/cache hashes remained
`eaa689bd83e30d32ad2832489428f44bf35c4fcef8a4551f3d1e0d8ad44642f4`
and
`f2c6dd28d447880095a6448cc59623ff905fefce6820ddbb3a83e2088d89517b`.

[`erdos1052-a55-simple5-cached-timeout3-successor-exclusion.py`](erdos1052-a55-simple5-cached-timeout3-successor-exclusion.py)
replays the arithmetic against the hash-pinned generic enumerator. The target
denominator recomposes exactly as 18 prime powers:

```text
3^161, 11^42, 29^7, 59^2,
227, 331, 683, 2971, 4999, 5393, 25391, 49391,
41275621, 48912491, 7241830529, 56089752671707511,
43566774524335144948371487,
39170694337062518001758950746875173.
```

PARI freshly certifies all bases and prefix rows as prime; the executable
never calls `factor` on the target. None of the 18 bases has already been used.
Every future row costs at least one unit of dyadic budget and every denominator
base must occur in a future row, so support 18 equals budget 18: every future
row must cost one and use one of these bases.

The pinned exact abundance bound gives the complete next-row interval

```text
[5866742387209137336076219000133860148001013468148643940937830870732558381392731158278160084747290675168802352308757548645,
 6332154143694424013286019158130854850058561675916743238156190016243705856304075334161420602314653462059012774577733378161].
```

Enumerating every eligible required-base power in this interval leaves only
`11^116`, the upper endpoint. It has dyadic cost one. After accepting it, the
17 old bases other than 11 remain required, and the new non-unit block
`(11^116 + 1)/2` is coprime to every remaining support base and to every used
prefix base. Thus at least 18 unused bases are required with budget 17, a
contradiction.

Both executables passed. An independent adversarial audit found that the first
provenance draft did not assert the prefix and budget at interception. After
that was corrected, the auditor rechecked support recomposition, primality,
interval completeness, successor gcd accounting, factor guards and artifact
immutability and reported a final pass.

Final executable SHA-256 values:

* certificate:
  `58d9e012f58c90117ab13946c067cd3db6d1233ac9a722543e14c97216e32f60`;
* provenance:
  `af62a6568de8ca236224018dfda0e243ad172d8491cabf095892ef4d06f92f51`.

## Scope

This proves only that this one exact timed state has no completion. It does not
complete the pending parent task, exclude the other 185 frontier states, or
solve the full `a=55` case or Erdős 1052.
