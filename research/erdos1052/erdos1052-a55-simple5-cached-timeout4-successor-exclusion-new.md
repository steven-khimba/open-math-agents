# Fourth cached target: forced-successor exclusion

[`erdos1052-a55-simple5-cached-timeout4-provenance-discovery.py`](erdos1052-a55-simple5-cached-timeout4-provenance-discovery.py)
replays the first pending `a=55`, `simple5` subtree through all three existing
exact prunes.  It intercepts the next denominator before factorisation, refuses
cache writes, and verifies that the bound outer descriptor, inner descriptor,
frontier and cache do not change.

The replay reaches a 20-row prefix at budget 18.  Its reduced denominator is

```text
1602925769949359883770813588209622299862826839741261886597330670629161660768207268164457701765236998712022532405420247674920915012295879504055339209083760560593380403268165359519017824180091900668610692166966234454450104650479696490712211665682827970314197232878361
```

and the complete cached factorisation is

```text
3^89 * 11^75 * 29^7 * 59^2 * 227 * 331 * 683 * 2971 * 4999 * 5393
* 25391 * 49391 * 41275621 * 48912491 * 7241830529
* 56089752671707511 * 43566774524335144948371487
* 39170694337062518001758950746875173.
```

Thus 18 distinct denominator bases must be supplied by the 18 remaining units
of dyadic budget.  Every remaining row must consequently have dyadic cost one
and use one of those required bases.

[`erdos1052-a55-simple5-cached-timeout4-successor-exclusion.py`](erdos1052-a55-simple5-cached-timeout4-successor-exclusion.py)
independently certifies the support primes with GP, recomposes the exact
residual from the replayed prefix, and replays the hash-pinned enumerator's
lower and abundance bounds.  The exact next-row interval is

```text
[5300141015239903936398616645139678159917955518427099088763208332721646605201868937486025298599494985558511573883191657609,
 6332154143694424013286019158130854850058561675916743238156190016243705856304075334161420602314653462059012774577733378161].
```

The complete eligible cost-one required-base list in that interval is the
singleton `11^116`, which is exactly the upper endpoint.  After accepting that
row, the remaining budget is 17.  The new reduced denominator contains the 17
old support blocks other than 11 and the additional nontrivial coprime block
`(11^116 + 1) / 2`.  It therefore needs at least 18 unused prime bases, a
contradiction.

The certificate prints

```text
fourth cached target prefix rows=20, budget=18
exact denominator support bases=18
forced next row=11^116, remaining budget=17
new coprime successor block forces at least 18 bases > 17
fourth cached target state excluded without new factorisation
```

It completed in 3.7 seconds.  The provenance replay completed in 44.6 seconds
with the 512 MiB memory guard.  At the replay boundary the frontier and cache
SHA-256 values were respectively
`2f68459bf2ffe047fc11c0bd1f87b77bf27270b004de7cc647a30a6a136a8b9c`
and
`8cf181d5b6dde837a512c7b8945de7f53b676767de59c479765631980bbd3427`.
Their bytes were unchanged after replay.

Artifact SHA-256 values:

* certificate: `a25675266a73d6983d6738308ff188304e609852e5f5a7d25c5dd3e064ac1056`;
* provenance: `b83dd3763a09cf071697180d8d3af61a3732c077bcf074441815f5c69bb6d6a6`.

This excludes the fourth target state only.  It has not yet been registered in
a production driver, and it does not complete the first pending subtree or the
full `a=55` case.
