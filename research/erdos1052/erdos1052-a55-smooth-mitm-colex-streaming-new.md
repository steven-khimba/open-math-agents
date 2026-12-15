# Bounded count-only and colex-streaming MITM

## Scope and result

`erdos1052-smooth-mitm-colex-streaming-new.py` implements the previously
specified count-only and resumable streaming operations without changing the
audited selective-v2 module, the saved a=55 branch or its caches.  Its SHA-256
is

```text
38160ba13749c4808ef11d6ce685d55581483139a7b63774191a97bce35c0e0c
```

The associated replay is
`erdos1052-a55-smooth-mitm-colex-streaming-new-replay.py`, SHA-256
`e757fd651969235083fd1356517352ab396dcd62438c938e82a09fd94abfb4be`.
It hard-pins the implementation and the three prior audited inputs.

The replay passes 253 exhaustive count-only comparisons and 43 complete
small-space streams.  It also reproduces the saved finite a=55 slice exactly:

- 18,956 consumed smooth cursor vectors;
- 93 vectors in the closed product interval;
- 87 rows after `gcd(row, compulsory) = 1`;
- 87 rows after `gcd(row + 1, forbidden) = 1`.

The interval, cursor-filter and acceptance-filter digests equal the prior
audited selective artifact.  This is a finite implementation and replay
result.  The whole remaining a=55 suffix was deliberately **not** counted or
streamed before independent audit, and this work is not a solution of the
uniform-exponent problem.

## Exact count-only operation

For every disjoint initial colex box, the implementation splits the coordinate
indices into two MITM halves.  For each left product `L`, it adds

```text
bisect_right(right_products, product_upper // L)
- bisect_left(right_products, ceil(product_lower / L))
```

to the interval count.  The analogous rank through `smooth_limit // L` gives
the exact consumed cursor count.  It returns no rows and expressly records
both row-dependent gcd counts as unavailable.  The count artifact binds the
inclusive cursor bounds, full specification, limits and caller-supplied source
hashes.  Half-state, integer, count-bit, box, time and artifact limits remain
hard ceilings.

## Ordered streaming and coverage

The initial boxes are the ordered disjoint decomposition of the inclusive
reversed-vector lexicographic interval, which is the cursor's colex order.  An
oversized node is split at the first varying reversed coordinate: equivalently,
the highest varying original coordinate.  Its lower child is processed before
its upper child.  Every earlier reversed coordinate is fixed, so every vector
in the lower child strictly precedes every vector in the upper child.

Both child rank counts are recomputed and must sum exactly to their parent
counts.  A leaf is materialised only when its interval count fits the row cap
and its record fits the byte cap.  A row-count-small but byte-large leaf is
split again.  An exact-vector leaf that cannot fit fails closed with
`irreducible leaf exceeds chunk byte quota`.  Materialised rows are sorted in
colex order, verified against their prime-power products, and passed through
the cursor gcd and acceptance gcd filters separately.

Final completion requires an empty ordered stack and equality between the sums
of all committed leaves and the original root consumed and interval counts.
No digest is claimed for skipped vectors, because they are never materialised.

## Checkpoint and crash semantics

Each split or leaf is an immutable, content-addressed canonical JSON event.  It
binds the algorithm version, root inputs, source hashes and limits; records the
parent and children or bounded rows and filter digests; and links to the prior
event digest.  The event file is flushed and fsynced before the manifest is
atomically replaced and its directory fsynced under a nonblocking advisory
lock.

Resume validates the manifest, provenance, ordered frontier, event sequence,
hash chain, cumulative counts and bytes, and exact row/filter data.  It
recomputes the last committed split or leaf under the same operation deadline.
An event durable before a crashed manifest replacement is an orphan: the old
manifest remains authoritative, and deterministic retry reuses the identical
event without a duplicate or gap.  Bounded temporary files are swept under the
lock.  Referenced records that are missing, malformed, oversized, reordered or
from another input fail closed.

This is crash recovery for a local, non-hostile filesystem.  A process allowed
to rewrite the manifest, all records and all unanchored hashes is outside the
stated threat model.  Total rows, event bytes, event count, stack size,
partition nodes, checkpoint bytes and replay-plus-step wall time are bounded;
streaming bounds peak materialisation but does not make total work free.

## Replay command

```bash
python3 research/erdos1052/erdos1052-a55-smooth-mitm-colex-streaming-new-replay.py
```

Expected terminal line:

```text
colex streaming replay: PASS (253 count cases; 43 streams; saved 18956/93/87/87; whole tail not run)
```
