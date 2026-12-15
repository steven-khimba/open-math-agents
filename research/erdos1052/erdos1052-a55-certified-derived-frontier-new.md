# Certified derived frontier for the pinned a=55 branch

This is a deliberately bounded mechanism for recording four independent
closures without rewriting the published 193-item checkpoint. The generator
replays the exact branch, runs the pinned saved-head base-overlap audit and the
pinned primitive-cofactor rigidity replay, then creates a separate canonical
JSON artefact containing the 189 items not covered by those certificates.

The removals are disjoint and position-bound:

* source index 0 is the candidate continuation with state ID
  `b721430ba19a0990c80f2a4fa610047dea66254ea2b1df7327f02ac49a9aea53`;
* source indices 36, 59 and 96 are the three stable states with already-used
  denominator bases, IDs `7ab30e939d33b3665f549a17c83483226ff99aad1143272652fc681e81649442`,
  `96648dff058189fb6bf02bb3c81ff5a256b8f16e966be5e01ef954e465ecfe32`
  and `953d176b0b4914a748119ce626e3f7e4b2abeb79c428da711980373d9bae266c`.

Each removal also binds the canonical full-work-item digest. The output binds
the expected-head file and digest, source semantic-state and work-list digests,
a canonical digest of every file in the source bundle, the generator's own
runtime SHA-256, both proof script and
note hashes, proof exit status and output hash, the exact removed records, and
the ordered remaining work list and its digest.

The output is **not executable**. It is neither a v3 store nor a branch
descriptor, has no cache or operation log, and does not claim that deleting
items is a valid persisted runner transition. Before using these 189 items as
runner input, a separate transition protocol must define and verify totals,
events, cache identity, operation ancestry, crash recovery and resumption
semantics. The 189 remaining items are not claimed solved.

Writes are create-only, staged in the destination directory, linked into place
without overwrite, fsynced and made read-only. Output inside the published
branch bundle, including through a symlinked ancestor, is rejected. The complete source bundle is hashed before replay
and checked after certificate execution and after output creation. The code
also refuses optimised Python so certificate assertions cannot be disabled.

`erdos1052-a55-certified-derived-frontier-self-test.py` uses only a temporary
destination and synthetic certificate-success records. It exercises the real
193-item branch replay, the exact four-item selection, canonical output,
byte-deterministic repeated output, create-only collision handling, staged-file
cleanup after injected failure, direct and symlink-aliased branch-local-output
refusal, read-only mode,
optimisation refusal and source non-mutation. The full proof replays are kept
for the post-audit generation run rather than duplicated in this fixture test.

No durable derived JSON artefact should be created until an independent reviewer
has audited this generator and its temporary-output self-test.
