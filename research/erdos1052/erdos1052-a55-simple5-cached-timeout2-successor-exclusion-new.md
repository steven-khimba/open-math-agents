# Second cached timeout: exact-state successor exclusion

## Scope

This excludes only the explicitly replayed exponent-55 simple-5 state whose
residual denominator begins `146238030804547...`. It does not complete the
parent frontier, the simple-5 case, exponent 55, or Erdős 1052.

## Provenance

`erdos1052-a55-simple5-cached-timeout2-provenance-discovery.py` starts from the
first pending state `a05c3e26...8ba4` of the separately versioned cached
frontier. It intercepts the target before factorisation and asserts the exact
20-row prefix and budget 18 used by the certificate. The replay has a 60-second
alarm, a 512 MiB sampled-RSS watchdog, a hard target-factor guard, and a cache
write refusal. Its successful 39.5-second run left these bound files unchanged:

- frontier SHA-256: `44c3ca2ddfad13755d94139caf9cdfede11b268a1d244c1ad8e8ca2fcb28f502`
- cache SHA-256: `53c922f1c7205fd98a47c6d4b3a3afffc6d62362ddf64ca7cf7ac83e671c26ef`
- replay SHA-256: `c7570ee871be7f88ef217c8951a87c23ceb428e347bd30228dee9bd9fa6d3ad0`

## Exact exclusion

`erdos1052-a55-simple5-cached-timeout2-successor-exclusion.py` reconstructs the
prefix residual and budget, freshly proves the prefix and support-base
primality with PARI, and recomposes the complete target denominator from 18
distinct prime bases already known from prime-validated cache entries. It never
calls `factor` on the target denominator.

The exact accepted-row prefix is

```text
5, 7, 13, 17, 19, 23, 31, 37, 43, 47, 53, 61, 71, 1297,
183361, 991721677, 53681578990427251,
22650191808103744518078542605351,
31821683207738780445140143019160707736408722977920688323798373,
1548472214092302398618687134174921401262003951008681588598212230393455582201536248989520880975166715513936630118760999193
```

It leaves budget 18. The denominator recomposition is exactly

```text
3^140 * 11^53 * 29^6 * 59^2 * 227 * 331 * 683 * 2971 * 4999 *
5393 * 25391 * 49391 * 41275621 * 48912491 * 7241830529 *
56089752671707511 * 43566774524335144948371487 *
39170694337062518001758950746875173.
```

Because support count equals budget, the next row must use a required base and
cost exactly one dyadic unit. With the SHA-pinned original enumerator's exact
lower and abundance upper bounds, exhaustive power enumeration across all 18
required bases leaves one candidate: `331^48`. After that forced row, the 17
other support blocks remain and `(331^48 + 1)/2` is a nontrivial block coprime
to all of them and to every used base. Thus at least 18 unused bases are needed
but only 17 dyadic units remain.

Certificate SHA-256:
`b39ab6aa92fb2a714b425b1be57164a5897b63b6749b403bc89b7271710ff327`.

The standalone certificate ran successfully in 3.5 seconds. Independent
arithmetic, static, and provenance audits passed. The audit required no
correction to the mathematical certificate; the provenance replay was tightened
before its final run to assert the certificate's exact denominator, prefix, and
budget at the interception point.
