# Full-prefix independent v3 branch creator

`erdos1052-a55-full-independent-v3-branch.py` is a qualification-only
candidate for creating a complete independent branch from the saved v2
history. Its CLI exposes only `selftest`; it has not created a real branch or
run the search.

The creator holds the cooperating v2 lock and requires the locked source to
have the expected operation count, manifest and final head. For production
those pins are 21,273 operations and the already qualified saved boundary. It
fingerprints every operation plus all manifest-bound source and cache files,
then validates the complete history through the pinned v3 runtime while
writing a bounded compressed store and a fresh cache identity. It checks the
old log, cache and frontier again before publication.

Publication is one atomic rename of a bundle containing the unchanged
audited `branch/` layout and a sibling `expected-head.json`. The sibling is
external to the compressed store, but it is not an independently retained
witness: a coordinated whole-bundle rewrite or rollback can change both. The
record explicitly requires a trusted copy outside the bundle before any
continuation. `validate_bundle` accepts that caller-supplied trusted digest;
validation without it proves internal consistency only.

The branch remains `independent-no-merge` and `this-branch-only`. The old
history may advance independently, duplicate work is possible, and there is
no cross-branch merge or exact-once claim.

The fixture test builds an exact 17-operation branch, rejects a committed
suffix, checks the unique cache identity, injects crashes around publication,
semantically validates the published bundle and rejects one-sided descriptor
tampering. Limits are a 384 MiB bundle, a 64 MiB cache clone and a 1.5 GiB
free-space reserve.

A stable destination-specific creation lock serialises cooperating creators,
and publication uses Darwin's atomic no-replace rename so an appearing target
cannot be overwritten. The source cache is cloned from a bounded, no-follow,
inode-anchored capture which must match the locked source fingerprint. The
exception-based crash tests prove visibility rules at the injected boundaries;
they do not simulate `SIGKILL`. A process killed before publication may leave
a hidden `.build-*` directory consuming quota, while a kill after rename but
before the parent-directory `fsync` has the filesystem's ordinary durability
semantics. Those remnants must be inspected against the creation lock and
removed by a separately audited recovery tool; this module does not delete
unknown stale builds.

The final parent-inode comparison detects a changed parent after publication;
it cannot undo an artefact redirected by a hostile concurrent parent-path
replacement. Such replacement is outside the cooperative local-filesystem
model, as is coordinated rewrite of all bundle records.

Before a real branch is created, this module requires independent adversarial
audit. Continuation additionally needs a separately audited bounded v3 suffix
runner and a genuinely independent retained expected head. No production
branch or search operation has been created by this artifact.
