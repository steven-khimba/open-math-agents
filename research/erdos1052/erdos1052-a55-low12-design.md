# Precommitted low12 cyclotomic tranche

## Scope and selection

This is a finite experiment on the single saved a=55 parent continuation.  It
does not search the full a=55 problem and cannot by itself prove the unrestricted
Erdos 1052 conjecture.

The audited union certificate leaves 180 unresolved cyclotomic records, 58 with
stripped cofactors at most 512 bits.  After excluding every key in the earlier
five-case representative sample and every key in the earlier twelve-case
tranche, 48 such records have never been attempted.  The frozen plan chooses
the first twelve in the deterministic order

1. stripped cofactor bit length; then
2. `(base, exponent, missing half-order)` key.

This deliberately favours the smallest unseen cofactors, after the earlier
stratified tranche completed six of twelve.  A timeout remains unknown; only a
complete, recomposing, independently prime-certified factor row may eliminate a
record.

## Frozen limits and isolation

- 12 cases, 5 seconds of GP wall time per case: at most 60 seconds of GP work.
- A 65-second runner work deadline and a 70-second hard process alarm.  The
  certified total supervised wall bound is 70 seconds, not 65 seconds.
- `zsh limit datasize 384m`, with a 256 MiB GP stack.
- Refuse to start below a 2 GiB free-space floor plus the 4 MiB output allowance.
- At most 1 MiB per atomic JSON record and 4 MiB in the dedicated output folder.
- Every GP child starts a new session.  Timeout or supervisor interruption kills
  its process group and waits for it before returning.
- As with any userspace supervisor, external `SIGKILL` of the Python parent cannot
  run cleanup handlers.  Do not use `SIGKILL`; the audited cleanup coverage is for
  per-case timeout, `SIGTERM`, `SIGHUP`, `SIGALRM`, and other caught unwinding.
- Canonical JSON is fsync'd to a temporary file, atomically replaced, and the
  directory fsync'd after each case.  A restart validates and reuses completed
  records, and validates or discards stale temporary files.
- The only permitted output location is
  `checkpoints/a55-cyclotomic-low12-v1/`, separate from the saved search branch
  and cache.

`erdos1052-a55-low12-preflight.py` reconstructs the certified 180-record union,
proves exact selection and disjointness, validates source hashes and limits,
exercises refusal, recovery and process-group cleanup paths without factoring,
and confirms byte-for-byte nonmutation of the saved branch and cache.  Actual
factorisation must not start until a second agent has independently qualified
the frozen plan, runner and preflight.
