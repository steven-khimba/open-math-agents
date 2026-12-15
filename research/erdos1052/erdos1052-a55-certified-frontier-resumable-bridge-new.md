# Certified-frontier resumable bridge

`erdos1052-a55-certified-frontier-resumable-bridge.py` is a fixture-only,
fail-closed bridge from the immutable 189-item certified derived frontier to a
new independent version-3 or version-4 event suffix. It does not modify the
193-item branch, the 189-item JSON artefact, its cache, or any published search
log, and it exposes no production creation/search command.

## Exact certified transition

Every validation hash-checks the pinned 189-item artefact and the complete
source branch bundle. The first qualification independently replays the full
21,273-operation source prefix and rebuilds the published derived artefact with
the pinned generator. Later validations may reuse that in-process replay only
after re-hashing the full bundle, checking the cache's own canonical digest,
and returning a deep copy.

The four removals are explicit administrative certificate events, applied at
source indices 96, 59, 36 and 0 in descending order so each live index remains
its original source index. Each event binds the complete before/after ordered
work-list hashes, removed work hash and state ID, reason and exact proof-script,
note and output hashes. The genesis also contains all 189 source-to-derived
index, state-ID and work-hash links. The first remaining cursor is therefore
source index 1, not merely an unordered set difference.

These four closures do not invent search operations or change the historical
visit/prune/solution totals. The genesis preserves the independently replayed
historical exact events and places the four administrative closures in a
separate versioned boundary event list.

## Versioned independent suffix

A fixture runner chooses v3 or v4 once in its genesis and binds the exact
adapter, registry and operation schema. It uses a fresh cache identity whose
factor and classification maps must exactly clone the pinned source cache at
genesis; later live cache growth is allowed only as a monotone extension of
those pinned entries. The suffix store starts at source sequence 21,273 with
the genesis digest as its new independent-chain predecessor. No merge with the
source branch is supported or claimed.

Every resume rebuilds the complete expected genesis from the still-pinned
source and requires exact equality, then validates the descriptor, cache pins,
store scope/limits, external-head binding and initial control digest. This
prevents a locally rehashed change to a certificate event, source history,
ordering, work stack or totals from being accepted as the certified boundary.
It does not claim an external witness against a coordinated replacement of the
entire local runner; the trust model remains a cooperative local filesystem.

## Crash and resource qualification

Runner publication writes its completion descriptor last and rejects unsafe
or symlinked parents and all checkpoint/source destinations. The temporary
self-test covers incomplete creation, after-publication validation, every
prepare/segment/anchor/commit crash point, reconciliation, exact idempotent
retry, stale tokens, writer locking, v3/v4 cross-schema rejection and source
immutability.

The runner caps frontier, genesis, event, work-item, cache, batch, store and
whole-runner bytes and maintains a free-space reserve. Each operation batch has
a validated memory limit and wall deadline. A deadline terminates the
version-specific PARI manager and refuses to prepare or commit. Because that
termination is intentionally destructive to the process's arithmetic session,
the v3 and v4 timeout/no-advance checks run in separate supervised subprocesses.

The authoritative command is:

```text
python3 research/erdos1052/erdos1052-a55-certified-frontier-resumable-bridge.py selftest
```

It completed with:

```text
certified frontier resumable bridge fixture self-test: ok
```

## Fixed scope and later closures

This bridge is permanently scoped to the audited 189-item frontier and exactly
four removal events. The later twelve whole-state upper-bound closures are not
silently applied here. They can be incorporated safely only through a new
immutable derived artefact, a newly replayed removal-event set and ordering
map, and a new genesis/schema/digest. An already-created 189-item suffix must
remain on its original lineage; it cannot be reinterpreted in place as the
later 177-item frontier.
