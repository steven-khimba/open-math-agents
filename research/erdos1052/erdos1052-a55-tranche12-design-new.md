# Precommitted 12-component cyclotomic tranche

This is a qualified design, not a factor result.  No tranche process has been
started and the dedicated output directory does not yet exist.

## Selection

After the certified representative elimination, 65 unresolved stripped
cyclotomic cofactors have at most 512 bits.  Four were already attempted and
timed out in the representative run.  Excluding them leaves 61 never-attempted
inputs.  The plan fixes indices

```text
0, 5, 11, 16, 22, 27, 33, 38, 44, 49, 55, 60
```

in `(cofactor bit length, key)` order.  The 12 committed inputs span 298--508
bits.  Their integers, keys and GP-program hashes are stored in
`erdos1052-a55-tranche12-plan.json`.

## Resource and process boundaries

The runner enforces:

- 5.0 seconds per factor subprocess;
- at most 60 seconds of requested GP time;
- a 65-second runner deadline and 70-second supervised ceiling;
- a 384 MiB shell data-size limit and 256 MiB GP stack;
- a 2.0 GiB free-space floor, 1 MiB per-file cap and 4 MiB total-output cap; and
- one new process session per GP call, with process-group `SIGKILL` and wait on
  timeout, SIGINT, SIGTERM, SIGHUP or the 70-second supervisor alarm.

An external `SIGKILL` of the Python runner cannot execute cleanup or reap GP;
that uncatchable operating-system case is not claimed as covered.  The bounded
workflow must not use `SIGKILL` on the supervisor itself.

It requires explicit `--run`.  Without that flag it exits before creating the
output directory or starting GP.

## Separate checkpoint state

Results may be written only to

```text
research/erdos1052/checkpoints/a55-cyclotomic-tranche12-v1
```

which is separate from the saved v3 branch, classification cache and production
log.  `run.json`, one canonical `case-NNN.json` per attempted case, and
`checkpoint.json` are written with exclusive temporary creation, file fsync,
atomic replacement and directory fsync.  Every committed case is validated on
resume and is never rerun, including timeouts and errors.  An unfactored or
timed-out case remains unknown.

A fully written, validated case temp is promoted on restart.  A malformed or
truncated uncommitted temp is discarded with directory fsync and reconstructed;
committed case files remain authoritative.

Complete GP output is structurally parsed and must multiply exactly to the
committed cofactor before it is checkpointed as complete.  A later certificate
replay must still proof-certify every reported factor and apply the exact-order,
interval-power and smooth-successor filters before claiming an elimination.

## Qualification

`erdos1052-a55-tranche12-preflight.py` reconstructs the 189-component frontier
from the pinned saved head, independently derives the 65/61 populations and all
12 inputs, checks every program hash and limit, verifies the free-space reserve,
tests the runner's default refusal, snapshots the saved bundle, and confirms
that the output directory remains absent.

The preflight also harmlessly exercises process-group timeout/kill/reap and
stale-temp recovery without invoking GP.  It passes.  Independent technical audit of the frozen plan, runner
and preflight is required before the bounded run begins.  This design does not
authorise or imply a 65-component factor run.
