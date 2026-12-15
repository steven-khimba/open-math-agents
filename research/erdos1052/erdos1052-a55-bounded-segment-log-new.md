# Space-bounded immutable event segments for the a=55 DFS

Status: experimental, implemented, locally qualified and independently audited
with no remaining standalone store-integrity blocker as a **new, isolated
format**. This does not qualify a production adapter. It is
not connected to the production-v2 driver, has not been initialised from the
existing event log, and has not advanced the search.

## Why this is separate

The production-v2 log has 21,273 committed operations, one JSON file per
operation. Its content must remain available as the original audit record. This
module therefore does not compact, migrate, rewrite, remove, or even name that
log. A future adapter may continue from a fully replayed legacy head, but only
after it proves the exact predecessor binding end to end.

Implementation:
`erdos1052-a55-bounded-segment-log.py`.

The executable surface has only:

```text
python3 erdos1052-a55-bounded-segment-log.py selftest
python3 erdos1052-a55-bounded-segment-log.py inspect NEW_STORE_PATH
```

There is deliberately no command that creates, appends, migrates, or runs the
production search.

## Authoritative format

A store contains an immutable `manifest.json`, a separately digested durable
`anchor.json`, an empty cooperating `.lock`, and `segments/`. The manifest binds:

- a caller-supplied scope and operation schema;
- the first new operation sequence and prior operation digest;
- caller-supplied predecessor evidence;
- total logical-byte quota and minimum live free-space reserve;
- maximum compressed and decompressed segment sizes; and
- maximum operations per segment.

Each segment has a fixed RFC 1952 header (single member, deflate, no flags,
`mtime=0`, maximum-compression hint, unknown OS) containing canonical ASCII
JSON Lines. The raw DEFLATE payload need not be reproduced by the reader's zlib
version:

1. a header binding the manifest digest, segment number, first operation,
   previous segment digest, and previous operation digest;
2. the exact operation documents, including their existing sequence,
   `previous_digest`, and document digest; and
3. a trailer binding the operation range/count, final operation digest,
   uncompressed payload byte count, and payload SHA-256.

The filename binds segment number, first and last operation sequences, and the
SHA-256 of the complete compressed bytes. Replay checks all of these fields and
recomputes every operation document digest and both chains. The durable anchor
records the expected committed head. Replay derives the physical head from all
segments, requires the anchor to be an exact prefix, and applies operations only
through the anchor. The anchor never substitutes for full segment replay.

A caller may also supply a separately retained expected head. That detects a
coordinated rollback of both the local final segment and local anchor. No files
inside one local store can by themselves prove that the entire store was not
rolled back together; this is an explicit trust boundary.

## Commit and recovery rules

One cooperating writer holds a nonblocking `flock`. It encodes at most one
bounded segment in memory, checks quota and live free space, writes and fsyncs a
uniquely named temporary file, rechecks both limits, then publishes the already
fsynced inode with an exclusive hard link, fsyncs the segment directory, then
atomically replaces and fsyncs the durable anchor.

- Before the hard link, the batch is uncommitted and replay retains the old
  head.
- After the hard link is visible but before the anchor is durable, the segment
  is an uncommitted orphan. Replay does not advance durable coverage. A retry
  adopts it only when exact recomputation produces the same operation documents.
- Append returns success only after the segment-directory and anchor-directory
  fsyncs. A real power loss before either fsync may recover old or new physical
  state, but never invents durable coverage; callers rescan and recompute.
- If the local anchor became durable but the caller crashed before persisting
  its separately retained expected head, an exact retry may reconcile one
  transition. The old expected head must equal the preceding physical head,
  every supplied operation is revalidated, and its canonical bytes must equal
  the replayed final segment. The call returns
  `append_outcome="already_committed"`; it never appends a duplicate segment.
- A reader ignores a regular, correctly named stale temporary file for replay,
  counts it against quota, and never deletes it.
- A malformed segment, discontinuous chain, deleted/renamed committed suffix, or
  anchor mismatch fails closed. It is not skipped or repaired automatically.

Every store ancestor, the store, and the segment directory are opened one
component at a time with `O_DIRECTORY|O_NOFOLLOW`; later reads, links, unlinks,
replacement and stats are relative to those anchored directory descriptors.
The implementation records the store, segments and held lock-file inode
identities and re-resolves the complete requested pathname around space probes
and every commit boundary. Replacing the pathname, segments entry or advisory
lock inode therefore fails closed before that writer can publish.
Control reads are capped. A segment is opened once with `O_NOFOLLOW`, its byte
count is bounded while hashing, and pre/post `fstat` metadata must be stable.
Decompression is capped and requires exactly one complete member with no
trailing data. This rejects growth races, concatenated members, truncation and
corruption without depending on recompression by the current zlib version.

## Qualification performed

The self-test uses `TemporaryDirectory` only. It covers:

- all 33 ordered segment compositions of zero through six operations, proving
  segment boundaries do not change replay state or the exact head;
- batches of one, two, and three operations at each of five segment/anchor crash
  boundaries, plus exact-orphan retry, differing-retry refusal, and old external
  head reconciliation at every boundary;
- first and second free-space checks, total quota, per-segment count, lock
  contention, and deterministic repeated scans;
- compressed corruption, truncation, first- and final-segment deletion, final
  rename to pending, duplicate segment number, reordered names, store-ancestor
  and segment symlinks, bounded decompression, concatenated gzip, a recompressed
  modified operation, pathname replacement, lock-inode replacement with a
  nested writer, and external expected-head rollback detection;
- `True`-versus-`1` regressions for both operation retry and expected heads,
  proving Python structural equality cannot replace exact canonical equality;
- stale temporary-file preservation and quota accounting.

The test command is:

```text
python3 -m py_compile research/erdos1052/erdos1052-a55-bounded-segment-log.py
python3 research/erdos1052/erdos1052-a55-bounded-segment-log.py selftest
```

A read-only, in-memory sizing check used two 256-operation samples from the
unchanged legacy log. The first sample compressed from 984,967 to 34,698 bytes
(3.52%); the last from 1,554,903 to 36,310 bytes (2.34%). These are samples,
not a full-log forecast, but they show that 256-operation segments remove both
most repeated JSON content and the per-file filesystem-block overhead.

## Gate before any production use

This module alone does not authorise a run. A separate versioned production
adapter must still:

1. take the existing production lock and fully replay all 21,273 legacy
   operations with the pinned engine;
2. bind the old manifest digest, final operation digest, exact next sequence,
   old log identity, and source/cache pins into the new manifest predecessor;
3. apply the production-v2 exact-key checks and pinned `derive_at` transition to
   every segment operation (the generic store validates only the envelope and
   digest chain), proving that legacy operations followed by new segments
   produce the same work stack, totals, exact-prune events, and solutions as
   uninterrupted engine execution; semantic application must be side-effect-
   free until the full store is validated, or run under the production lock
   only after full structural validation, so a later anchor/chain failure cannot
   leak partial cache or engine effects;
4. generate a bounded batch without changing authoritative coverage, then
   publish that batch as one segment and replay the combined history;
5. choose explicit values for store quota, free-space reserve, segment sizes,
   and batch size from observed operation sizes and the live filesystem, and
   retain the expected committed head outside the segment-store directory; and
6. pass a fresh independent adversarial review of the adapter and an isolated
   crash-boundary qualification before the first a=55 operation.

Until those steps are complete, the existing production-v2 log remains the only
authoritative history and no search batch should use this new format.
