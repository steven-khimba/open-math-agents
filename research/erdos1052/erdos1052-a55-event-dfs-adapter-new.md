# Single-authority event-DFS adapter: experimental snapshot

Status: **bounded semantic prototype; production use is blocked**.

`erdos1052-a55-event-dfs-adapter.py` has SHA-256
`c05c1fb182fa69f712fe02131361b84eee983d925db70ec3f5fbe1f8c64e6657`.
It is a separate file and does not modify the audited cursor ledger, generic
enumerator, checkpoint managers, descriptors, frontiers or caches.

## Implemented

The prototype replaces the unsafe two-authority cursor/frontier idea with one
append-only event log.  Its replay-derived work list contains explicit search
states and candidate/tail continuations.  Each exact operation atomically
replaces the first work item with:

- child state followed by successor continuation for an accepted candidate;
- successor continuation for a rejected or non-yielding position; or
- nothing for an exhausted, terminal, pruned or bound-closed branch.

This child-before-continuation ordering reproduces recursive DFS.  Operations
also carry exact visit, prune and solution deltas.  Every operation is replayed
from the manifest roots, sequence-numbered, digest-chained, fsynced and
published by a non-overwriting hard link.  The implementation uses the pinned
audited cursor/ledger and generic enumerator.

The executable deliberately exposes only:

- `selftest`, which uses bounded generic cases and temporary event logs; and
- `verify-production-source`, which only reads and pin-checks the old v1 source.

Manifest validation rejects every mode except `bounded`.  There is no command
which creates, clones or advances a production a=55 adapter run.

## Verification

```text
python3 -m py_compile research/erdos1052/erdos1052-a55-event-dfs-adapter.py
python3 research/erdos1052/erdos1052-a55-event-dfs-adapter.py selftest
single-authority event-DFS adapter self-test passed
```

The built-in suite compares exact solution tuples and visit counts with the
hash-pinned recursive enumerator for exponents 1–15, 17, 19 and 21.  It also
checks absent, minima, fixed, ordered-fixed and repeated-only variants; direct,
required, both smooth, repeated, singleton-tail and pair-tail phases; a durable
exponent-6 run; pre/post-publication interruption; committed-prefix recovery;
and middle-operation deletion.

Independent adversarial testing additionally covered 40 bounded case variants,
child-before-continuation ordering, semantic outcome tampering, two-operation
partial-batch recovery and cross-process lock exclusion.  The semantic bounded
core passed those checks.

## Unresolved production blockers

This snapshot is not the requested production adapter:

1. Production manifests and runtime contexts are intentionally rejected.  The
   engine does not yet seed the current pending frontier with false visit flags,
   clone/bind the durable cache, execute the exact-prune registry, carry the
   existing baseline counters, or validate production child outcomes against
   that bound stack.
2. The read-only binding targets the now-superseded v1 two-prune snapshot.  A
   concurrent independently audited v2 three-prune run is the newest source.
   Retargeting it requires a separate reviewed pin/runtime change; it was not
   silently changed during this audit.
3. One batch is linear in the existing log plus new work, but each
   `commit_many` call replays the prior log at entry and again at exit.  Repeated
   fixed-size restarts over a growing log are therefore cumulatively quadratic.
   Production needs either a long-lived runner with bounded O(n) restart replay
   and suitably large/geometric batches, or a separately designed authenticated
   replay-acceleration scheme.  A mutable unverified snapshot would recreate the
   authority problem and is not acceptable.
4. Production resource guards, timeout/PARI reaping and exact-prune event
   linkage remain design requirements, not implemented production behaviour.
5. Before any future production mode, harden `load()` to reject a symlinked
   manifest/operations directory and recompose every empty-row production root
   against the pinned source.  The bounded manifest already derives its sole
   root exactly, so these are not bounded-test coverage gaps.

No production run, clone or a=55 cursor transition was performed.  Existing v1
and v2 artifacts remain authoritative and untouched.  The fuller required
architecture and qualification gates are recorded in
`erdos1052-a55-cursor-frontier-adapter-design.md`.
