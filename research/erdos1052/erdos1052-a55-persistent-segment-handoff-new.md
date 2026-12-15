# Persistent segment handoff prototype

[`erdos1052-a55-persistent-segment-handoff.py`](erdos1052-a55-persistent-segment-handoff.py)
is an isolated crash-protocol prototype for a segment mirror already verified
against the saved production-v2 event log. It does not convert the real log,
publish a persistent production mirror, or run the `a=55` search.

## The durable boundary

Initialisation holds the segment-store writer lock while it reconstructs the
exact legacy predecessor and independently replays every mirrored operation
with the hash-pinned production-v2 `validate_operation` and `derive_at`
semantics. Before releasing that lock it fsyncs a separate external control
directory. The record binds the store and segments-directory inodes, store
manifest, predecessor, qualifier hash, semantic-state digest and exact durable
head. Store, legacy, scratch and control paths must be pairwise non-nested.

This is a non-owning boundary. The original v2 runner does not know about the
new control record and therefore is not durably fenced from appending to its
legacy log after qualification. Any production transition needs a fence which
both old and new writers recognise. This isolated prototype cannot provide it.

## Prepared, local, committed

One storage transition has three durable steps:

1. replace and fsync the external record with `prepared`, containing the old
   head, caller transition id and generation, exact operation batch, batch hash
   and deterministic new head;
2. append and anchor that exact segment using the old external head as a
   compare-and-swap value;
3. replace and fsync the external record with `committed` at the new head,
   retaining the last transition identity for an exact idempotent retry.

Recovery accepts only the old or the deterministically computed new local
head. At the old head it retries the exact stored batch, including recovery of
one fsynced orphan segment. At the new head it verifies the last segment's
operations byte-for-byte before advancing the external record. A stale caller
generation, different retry batch, other head, changed inode, changed
manifest, altered predecessor, malformed batch or missing suffix fails closed.

Mutation uses one inode-checked open store handle from lock acquisition through
anchor fsync. It does not re-open the store pathname after validating its
external binding. Control records are canonical and bounded to 64 MiB. The
single locked writer removes an abandoned pre-replace control temporary before
proceeding. Both control and segment writers enforce the configured free-space
reserve; the segment store also enforces compressed, decompressed and total
size limits.

The self-test uses temporary stores only. It covers every segment-publication
and anchor crash point, both external replace/fsync boundaries, exact retry,
stale generation and different-batch rejection, altered prepared operations,
one-sided external rollback, a missing final segment, pending-file cleanup,
control path and lock replacement, store-path replacement before mutation, and
a real 17-operation read-only qualification of the legacy prefix. All output
is removed automatically.

## Deliberate limits

The suffix append API is **storage validation only**. The immutable semantic
boundary is production-v2 with the three-rule registry. Production-v3 has a
different adapter, manifest and four-rule registry. This prototype neither
proves nor implements a v2-to-v3 semantic transition, so it cannot authorise a
production suffix or another search batch.

The external record is independent crash authority on the same host, not a
trusted remote witness. Its unkeyed SHA-256 digests detect accidental changes
and one-sided rollback. A party able to rewrite and rehash both store and
control, or a coordinated filesystem rollback of both, is outside the
guarantee. Production use needs a separately retained expected control digest
or an append-only or remote witness.

There is deliberately no CLI for initialisation, conversion or append. The
only commands are `selftest` and read-only `status`; the latter reports a
previously created handoff's control and local heads without changing either.
