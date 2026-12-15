# Independent v3 suffix runner prototype

`erdos1052-a55-independent-v3-suffix-runner.py` is a fixture-only continuation
runner for the independently identified v3 branch format. It never writes the
immutable branch prefix. Its continuation has its own cache identity,
compressed suffix store, lock, and external prepared/committed head journal.

The immutable suffix-store genesis binds the branch descriptor and origin,
the exact branch semantic-state digest and operation head, the v3 adapter,
the branch module, and the audited journal module. The runner descriptor binds
that genesis, the initial cache maps, store manifest, control identity, limits,
and the explicit `independent-no-merge` / `this-branch-only` policy.

At startup the runner validates and semantically replays the complete branch
prefix, then replays the suffix to the externally retained durable head. It
does not persist a second mutable cursor: the work stack, totals, exact events,
solutions and next sequence are reconstructed from the operation history. A
batch is derived under the pinned four-rule runtime and committed by the
audited prepared -> segment -> committed protocol. The request token binds the
runner, source generation, external-control digest and maximum operation count,
so an uncertain retry cannot silently change the requested batch. Exact retry
is idempotent.

The cache is an accelerator rather than coverage authority. It may safely lead
the operation head after an interruption before prepare; every reload performs
the existing structural, recomposition, primality and negative-classification
checks, while semantic replay remains the coverage proof. Cache growth is
checked before each merge and the store has its own compressed/uncompressed,
operation-count, total-byte and free-space limits.

## Fixture qualification

The self-test creates a 17-operation independent branch and a separate runner.
It derives genuine v3 operations and checks:

* interruption after the segment commit, reconciliation and exact retry;
* interruption before prepare with no cursor movement, including a cache-only
  lead;
* both prepared-control and both committed-control replace/fsync crash points;
* stale/request-token and operation-count bounds;
* full semantic replay after every recovered transition; and
* a byte-for-byte read-only status call.

No real branch, cache, suffix, control record or search operation is created by
the CLI; the only exposed action is `selftest`.

## Limits

This is not yet a production runner. The wall guard terminates PARI and checks
the deadline at operation boundaries, but it is not a hard kill for an
arbitrary Python stall. The expected head is stored locally beside the suffix;
a party able to rewrite both authorities can roll them back together. A real
run therefore still needs the audited full-prefix branch, an independently
retained or append-only expected head, a process-level hard deadline, and an
independent final audit. A future pruning rule must use a new versioned driver,
manifest and semantic bridge; it must not reinterpret this v3 history.
