# Rooted atomic cursor ledger: standalone snapshot

Status: **bounded tests only; not connected to an a=55 frontier or run**.

`erdos1052-a55-cursor-ledger.py` has SHA-256
`33f4deb63a91fde1b8df70196686146361761cdfe31a804fb38fc6c8b46010ea`.
It pins the independently audited cursor module at
`1852c784daf69dccdcc719541cb93334251aa49966253a9f650b2d5b42f00cd1`
and the generic enumerator at
`c94138a1e66589a1702b4eba68a27902114d5a0cadbb7f2c830ca5c7c9b78bc3`.
No existing source, checkpoint, cache, descriptor, or exact-prune registry was
edited or cloned.

## Integrity and restart model

The ledger derives its root from a canonical candidate/tail job specification.
It has no API which accepts a caller-supplied current cursor.  Loading a ledger
replays every exact one-position edge from that root and compares the emitted
item and successor with the pinned cursor module.  Thus recomputing the unkeyed
digest of a plausible later position is insufficient to insert or skip it.

Each logical append is a new immutable transaction file.  The file contains,
in one digest-chained document:

- the exact before cursor;
- the item emitted at that one raw position (including a recorded no-yield);
- a transition-derived unique task ID;
- the deterministic child/candidate outcome; and
- the exact successor cursor and replay receipt.

The file is written and `fsync`ed under a sibling exclusive lock, atomically
hard-linked under its final name without overwrite, and followed by a directory
`fsync`.  A failure in the processor,
validation, canonical serialisation, or before publication leaves the same input
cursor pending.  Once the final hard link is visible, outcome and successor are both
present.  A hard kill can leave only a hidden pending temporary file, which is
ignored on restart; committed files must be contiguous, hash chained and
exactly replayable.

The bounded batch API avoids quadratic execution while retaining one atomic,
`fsync`ed file per position.  It performs one full independent ledger replay
before reporting batch success.  A killed batch therefore recovers a valid
committed prefix and never infers completion from the requested batch size.

## Bounded verification

```text
python3 -m py_compile research/erdos1052/erdos1052-a55-cursor-ledger.py
python3 research/erdos1052/erdos1052-a55-cursor-ledger.py selftest
immutable candidate/tail cursor self-test passed
rooted atomic cursor-ledger self-test passed
```

The self-test first runs the cursor module's existing exhaustive/reference
suite.  It then durably exhausts hand-selected jobs covering direct, required,
smooth pass 1, smooth pass 2, repeated-only, singleton-tail and pair-tail
positions and compares every task with the pinned old generator.  It also
checks unique transition-derived task IDs, JSON canonicality, pre/post-publication
crash recovery, processor failure, serialisation failure, terminal recovery,
and rejection of a plausible later cursor whose own digest was recomputed.

An independent read-only adversarial audit found one initial outcome-schema
ambiguity: a yielded task could use the reserved `no_item` label.  Construction
and replay validation now both reject that label for a yielded item, with a
no-advance regression.  The audit then re-ran against the final hash and found
no substantive issue.  Its additional temporary-directory checks covered a
rehashed reserved outcome, exact recovery of a two-step committed batch prefix
after processor failure, cross-process lock exclusion, middle-transaction
deletion, hard-link non-overwrite and source pins.

## Boundary before production use

This snapshot proves cursor-transition coverage and atomic publication only.
It deliberately does not know how an a=55 candidate becomes a validated search
child.  A production adapter must supply a deterministic outcome processor and
independently validate that outcome's search semantics.  It must also bind the
specific frontier, durable PARI cache and exact-prune registry, preserve the
frontier's depth-first child-before-continuation order, keep the existing
resource limits, and pass an independent adversarial audit.  Suffix removal is
fail-safe for coverage (the removed work replays) but, like any local unkeyed
store, cannot prove against malicious deletion without an external trusted
head commitment.

No a=55 search may use this ledger snapshot until those adapter obligations are
implemented and audited.
