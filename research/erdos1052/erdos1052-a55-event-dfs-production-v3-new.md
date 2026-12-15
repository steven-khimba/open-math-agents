# Fourth exact-prune event-driver qualification

[`erdos1052-a55-event-dfs-production-v3.py`](erdos1052-a55-event-dfs-production-v3.py)
extends the hash-pinned production-v2 event adapter with the independently
certified fourth cached target.  It is a separate driver and has not migrated,
resumed, compacted, or modified any saved event log, frontier, descriptor, or
cache.

The fourth registry entry is bound to certificate SHA-256
`a25675266a73d6983d6738308ff188304e609852e5f5a7d25c5dd3e064ac1056`
and provenance SHA-256
`b83dd3763a09cf071697180d8d3af61a3732c077bcf074441815f5c69bb6d6a6`.
At budget 18 it requires the exact 20-row prefix and recomputes the exact
residual fraction before pruning.  At lower budgets it checks that no accepted
row uses one of the denominator's 18 required support bases.  The registered
denominator is also intercepted before factorisation.

The v3 manifest commits to the four-entry public registry, the v3 adapter, both
fourth-target artefacts, the inherited event core and the inherited v2 driver.
Source-frontier loading is deliberately performed under the original
three-entry registry.  Only after that registry and its independent source
reader have replayed their pinned certificates is the four-entry registry
installed for the v3 manifest and operation semantics.  This prevents the v3
hash from being mistaken for the inherited driver's verified hash.

The self-test ran the certificate and read-only provenance programs, then used
only a temporary event directory and cloned cache.  It checked:

* all four registered targets prune at their exact maximum budgets and not one
  unit above them;
* a missing or shortened fourth prefix is rejected at budget 18;
* the support-count contradiction is accepted at budget 17 only when the
  support bases remain unused;
* the fourth target derives one operation-linked exact-prune event and replays
  through the production operation validator;
* a tampered accepted-row digest is rejected;
* the fourth denominator cannot reach factorisation;
* the temporary manifest contains the four-rule registry and the original 186
  roots, 197 visits and zero prunes; and
* all four bound source artefacts are byte-identical after the test.

The command

```text
python3 research/erdos1052/erdos1052-a55-event-dfs-production-v3.py selftest
```

completed successfully and printed
`production v3 four-exact-prune qualification passed`.  The tested driver
SHA-256 was
`fb9158863c101cfc9d0bf54dc6f6812dbfdffbd22d5b468cbb97e437c88eda8f`.

The saved v2 frontier and cache retained SHA-256 values
`2f68459bf2ffe047fc11c0bd1f87b77bf27270b004de7cc647a30a6a136a8b9c`
and
`8cf181d5b6dde837a512c7b8945de7f53b676767de59c479765631980bbd3427`.
No production run has been made with v3.  This qualification does not address
the existing per-operation storage growth and does not authorise migration to
the separate compressed-segment prototype.
