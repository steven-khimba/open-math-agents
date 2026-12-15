# Event-sourced production-v2 adapter qualification

Status: **implemented, locally qualified and independently approved at source
SHA-256 `4ad0d7b5c165459623703db62156a2cc6ee7295767a64b5a976c7033af6d7cff`**.

`erdos1052-a55-event-dfs-production-v2.py` binds the tested explicit DFS core
to the current three-prune v2 frontier without modifying that frontier or its
cache.  A separately cloned durable cache is a validated deterministic
optimisation; one digest-chained, non-overwriting operation log is the only
coverage authority.

The binding derives all 186 roots from the pinned source checkpoint in source
order, marks them `count_visit=false`, and retains the 197-visit baseline.  It
pins the core, v2 driver, complete public registry, source descriptors,
frontier, cache and cache identity.  Every operation is rederived during
linear replay.  Exact-prune events are embedded in their operation and link
the certificate, target, budget, row digest, operation sequence and input
state.  Registered targets are forbidden from reaching factorisation.

The long-lived runner replays once at start, appends separately fsynced
operations while maintaining in-memory derived state, and performs one full
replay at batch end.  Its memory and wall guards cover initial replay, work and
final replay; timeout terminates and reaps GP.  Initialisation holds both the
event-path and cache-initialisation locks and publishes the manifest last.

Local qualification passed:

- the pinned bounded core's result/visit, cursor-phase, ordering, crash,
  deletion and durable replay suite;
- a temporary exact 186-root clone and a fresh cache identity containing the
  source's 26 factorisations and 1,290 classifications;
- source-byte preservation, source/root recomposition, manifest and operations
  symlink rejection, lock contention and factor-callback identity for retained
  generic helpers;
- canonical source/destination locks across locked reload, cache cloning,
  pre-publication comparison and manifest publication, with unconditional
  under-lock cleanup for write/rename-then-fsync failures;
- cache persistence before any operation commit;
- all three registered targets through full state derivation and operation
  validation, plus event tampering and pre-factor guards;
- injected pre/post-publication, serialisation and PARI failures, and
  non-overwriting operation publication.

No persistent production clone and no actual a=55 operation were created.
The v2 source hashes remained:

- outer `bada6ee5c8b6840a12dc788c2b188bcb272db0ea932788606777148b53a4bea6`;
- inner `4408ce06643882f2d34b617b56c8701299e690add3f39d65a59c379a9c8dc09b`;
- frontier `2f68459bf2ffe047fc11c0bd1f87b77bf27270b004de7cc647a30a6a136a8b9c`;
- cache `8cf181d5b6dde837a512c7b8945de7f53b676767de59c479765631980bbd3427`.

The independently audited fourth exact-state certificate is intentionally not
folded into this binding.  It requires a separately pinned four-prune driver,
registry, source clone and a new production adapter version; silently changing
this v2 registry would invalidate its qualification boundary.

The final independent re-audit reran compilation and the complete self-test,
inspected the former initialisation race and both post-publication failure
injections, and reported no remaining production-v2 adapter blocker.  That
approval does not certify the fourth-prune version or prove completion of the
a=55 subtree.
