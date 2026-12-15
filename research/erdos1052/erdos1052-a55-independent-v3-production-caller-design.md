# Production caller and supervisor: fail-closed design boundary

The independently audited v3 suffix runner and hard-deadline wrapper are
fixture-qualified, but they are not by themselves a safe production caller.
`erdos1052-a55-independent-v3-production-caller.py` therefore remains a
read-only gate. Its `provision` and `run-once` actions deliberately fail before
creating a runner, authority or process.

The rejected implementation draft was removed because it had real
launch-to-record windows. For this cooperative local research task, one durable
local journal is sufficient. It is not presented as protection against a
hostile administrator or coordinated filesystem rollback.

## Minimum safe architecture

1. **One contained local journal.** Retain the prefix digest, suffix authority,
   one-batch state and supervision record in one fsynced journal outside the
   legacy source, published bundle and continuation trees. Those trees must be
   mutually non-nested to contain accidental writes. Copy the prior control
   digest and exact transition into the run transcript/worklist as a second,
   human-visible checkpoint. A coordinated rollback of both journal and runner
   is explicitly not detected; its accepted consequence is deterministic work
   being repeated, not a proof or exhaustion claim.

2. **Supervisor-owned launch handshake.** A new audited wrapper interface must
   accept a launcher controlled by a local supervisor. The launcher starts a
   tiny shim in a new process group; the shim blocks on a pipe before `exec`.
   The supervisor fsyncs its PID/PGID and exact request token and only then
   releases it. The shim retains that PID/PGID when it executes the derivation
   child. This removes the child-running-before-recorded window without a remote
   service. The frozen wrapper needs a new versioned launcher interface; its
   audited fixture semantics remain unchanged.

3. **Restart-safe reaping.** Recovery inspects all recorded group members when
   the leader is gone, kills the recorded group and proves no member remains
   before changing `running` to `idle`. A PID/PGID identity mismatch fails
   closed for operator review. The supervisor itself should run under `launchd`
   or an equivalent local lifecycle owner. No hostile-process defence is
   claimed.

4. **Exact calibration after runner creation.** Create the continuation as
   untrusted state first. In the exact supervised child mode, run both pinned
   registry proofs, trusted prefix validation, runner descriptor validation,
   full prefix-plus-empty-suffix replay and suffix-authority validation. Measure
   one run under the 3,600-second emergency ceiling, derive a generous deadline,
   then repeat the same call under that deadline. Derivation keeps a separate
   operation, memory and cooperative wall budget.

5. **One retained transition.** Before launch, atomically replace and fsync the
   local journal from `ready` to `prepared`, binding runner ID, prior generation,
   control digest, durable head, operation quota, resource limits and transition
   ID. Any uncertain outcome can resume only that record. `complete` is
   published only after the suffix authority is committed and a fresh full
   combined-history replay matches it. A later `complete` read repeats those
   checks against the currently retained files. This detects accidental
   divergence, not a coordinated rewrite of all local evidence.

6. **Production-only pins.** The public provision path must unconditionally
   require the published bundle path and raw expected-head hash. Fixture support
   belongs to a private test entry point and cannot weaken production checks.

## Rejected launcher prototype findings

A stopped-shim prototype proved that the basic two-way handshake can work in
fixtures, but independent review found structural gaps. The prototype was
removed rather than left as a callable near-production path:

- idempotent `already_committed` and `recovered_committed` outcomes can return
  without spawning a child, while `pending_exact_retry` must remain prepared;
  the prototype required a child notification and marked every result complete;
- killing a worker group before reaping its owned leader leaves a zombie on
  macOS, so group-disappearance checks can deadlock unless the leader is waited
  first;
- interrupted atomic journal temporaries need exact-name, bounded cleanup under
  the authenticated journal lock before strict entry validation;
- PID/PGID reuse needs a recorded start identity and a narrow command/request
  binding; accepting any process from the research directory is too broad;
- a stored `complete` result is provisional until the current suffix authority,
  control and full combined replay are checked again;
- worker creation, pipe setup, durable `running` publication and gate release
  need one exception-safe ownership scope, including durable cleanup identities
  for request directories;
- missing stateful fixtures included zero-child recovery, pending exact retry,
  outer timeout/zombie handling, pre-start and pre-ack death, released-child
  worker death, exec failure, temp residue and PID reuse.

These are interacting lifecycle/state-machine issues, not isolated syntax bugs.
No further supervisor implementation will be attempted in this pass. The
read-only gate remains the only production-caller artifact.

## Qualification sequence

The next implementation should be a new version, not an edit to the frozen
runner or wrapper. Its tests must cover stopped-shim durability, supervisor
death before each acknowledgement, leader-gone process groups, PID/PGID reuse,
atomic-journal loss and retry, cooperative rollback/repeat, provisioning
crashes, exact full calibration, one committed batch and a lost-response retry
that cannot advance twice. An independent final-hash audit is required after
those tests.

Technical qualification does not itself execute a continuation. No production
runner, external authority or batch may be created until that audit is complete
and the execution step is deliberately authorised. The current published
branch remains read-only.
