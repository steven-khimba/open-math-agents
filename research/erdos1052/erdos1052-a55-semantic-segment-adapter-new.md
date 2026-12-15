# Production-v2 semantic segment qualification

Status: **read-only qualification passed; production continuation is not implemented**.

The qualification-only adapter
`erdos1052-a55-semantic-segment-adapter.py` pins the previously audited
production-v2 event engine and bounded segment store.  It has no command that
migrates, publishes, advances or resumes a search.  Every output store and both
cache clones exist only inside an automatically removed temporary directory.

## What is checked

While holding the legacy event-log writer lock, the adapter:

1. opens the legacy root, operations directory and manifest without following
   symlinks, anchors their inode identities, and uses bounded descriptor reads
   with pre/post-read metadata checks;
2. binds the segment manifest to the legacy path and inode identities, exact
   manifest hash/digest, operation count, final operation digest, production
   cache identity and exact cache-file hash, source digest, and the three pinned
   module hashes;
3. clones the captured cache document to a fresh identity and verifies every
   legacy operation against the pinned production `derive_at` semantics while
   constructing compressed segments;
4. clones the cache a second time and independently replays every compressed
   operation through the same semantic engine;
5. requires exact equality of the resulting work stack, visit/prune/solution
   totals, exact-prune events, operation count and final operation digest; and
6. enforces a 512 MiB segment-store quota, a 520 MiB total scratch quota and a
   1 GiB free-space reserve.  A separately held expected segment head is passed
   through every append and the final replay.

The self-test also rejects a changed predecessor binding, a generically
well-formed and correctly rehashed operation with a forged search outcome, and
replacement of the legacy directory pathname after its inode was anchored.

## Full qualification result

The exact adapter SHA-256
`474ef812503b3574e1a6788267e93485b6d0a92b0280779feec18c1d31c575ea`
passed its self-test and then completed a full read-only qualification with exit
status zero.  The result was:

- legacy manifest SHA-256
  `03d6e99ceab1a0d767c32576915e21a457fd95067439b3366b01d87ccc30a446`;
- 21,273 operations, ending at
  `d403f9e72dfa28444af397f81a75e9506fffff0b2db2ba28df72e9067167b5d5`;
- 42 compressed segments occupying 2,955,671 bytes;
- total temporary scratch use 3,315,611 bytes;
- final segment digest
  `6ce2d4f0e87340bed9ac1cf552fef288586e8203022c10e48b8ed2a2ba93897e`;
- 193 remaining work items, 210 visits, two ordinary prunes, zero exact-prune
  events and no solutions.

The temporary mirror and cache clones were removed automatically.  The legacy
manifest and ordered operation set were unchanged, and the existing 166 MiB
legacy log remains the authority.

## Deliberate limit

This does not satisfy the production migration/continuation gate.  No compressed
store or external expected head survives the command, and there is no atomic
handoff from the legacy log to a durable compressed writer.  A separate audited
continuation adapter must persist the qualified store and expected head, define
crash-safe ownership transfer, append newly derived operations in bounded
batches, and replay the combined history before any new `a=55` search is run.

Any source change, including a change to this adapter, invalidates the tested
SHA above and requires both the self-test and the full qualification to be run
again before relying on its result.
