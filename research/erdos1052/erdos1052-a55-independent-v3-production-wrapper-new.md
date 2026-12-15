# Hard-deadline wrapper for an independent v3 branch

`erdos1052-a55-independent-v3-production-wrapper.py` is a fixture-only gate
over the pinned full-prefix branch creator and bounded suffix runner. It exposes
no real branch-creation or search command.

Every batch depends on two caller-retained authorities outside the bundle and
runner trees:

1. A canonical copy of the full bundle's immutable `expected-head.json` binds
   the prefix.
2. A writable suffix-authority directory containing `.lock` and
   `authority.json` binds the exact runner descriptor, prefix-anchor hash,
   committed suffix control, durable head and authority ancestry.

The suffix authority is atomically changed from `committed` to `prepared`
before a child starts. The prepared record binds the prior full control,
transition ID, operation quota, memory limit and cooperative wall limit. After
the child exits or is killed, the parent reconciles and semantically replays the
whole prefix-plus-suffix history. It accepts only the exact prior control or one
exact committed successor established by that transition. It then atomically
publishes the successor authority before returning. A kill before local prepare
leaves a prepared external intent and requires an exact retry; kills after
prepare, segment publication or local commit recover the same successor. A
lost-response retry is reported as already committed and cannot advance twice.

The caller must retain the suffix authority on genuinely independent,
rollback-resistant writable storage. A second ordinary directory on the same
rewriteable filesystem is only a trust assumption and does not prevent a
coordinated rollback. The wrapper provides filesystem atomic replace and
locking, not a remote quorum, append-only service or independently administered
CAS. Direct writes to the runner that bypass this protocol are unsupported.

## Deadline and recovery scope

Derivation runs in a fresh process group. While the wrapper parent remains
alive, it enforces the hard deadline with process-group `SIGKILL`; an ordinary
parent exception also kills a still-live group in `finally`. The hard deadline
covers child verification, derivation and commit. Prefix validation before
spawn and parent cleanup, reconciliation and semantic replay after exit are
finite under pinned byte/operation limits, but are not themselves run in a
hard-killed subprocess.

Parent `SIGKILL`, machine failure or power loss can orphan a child. The retained
prepared authority makes the eventual local outcome recoverable on the next
invocation, but cannot kill an already orphaned Python or PARI process. A real
deployment needs an external supervisor or platform parent-death primitive for
that guarantee.

Cleanup authenticates the runner descriptor, exact root-derived store path and
bound store/segments inode identities against the retained suffix authority
before deleting anything. It removes only exact bounded atomic-temp name
shapes, fsyncs affected directories, reconciles the external-head handoff and
then performs genuine combined-history replay. Near-match files fail closed and
are preserved. Cache state remains an independently validated accelerator and
may safely lead a durable cursor after interruption.

The quotas cover this runner, its suffix store/cache and each requested batch;
they do not claim a global filesystem, process-tree-after-parent-death or
unrelated-subtree resource bound. Reported outcomes and pending-work counts are
branch-local execution-integrity evidence only. They are not a subtree
exhaustion, global coverage, merge or proof-completion claim.

## Fixture evidence and remaining production conditions

The self-test creates a 17-operation full bundle and separate prefix and suffix
authorities in a temporary tree. It commits a genuine v3 successor, exercises
exact and near-match pending cleanup, and sends real `SIGKILL` after four
phase markers: before local prepare, after prepared control, after segment
publication and after committed control. It checks prepared exact retry,
committed recovery and lost-response idempotence. It then restores a prior local
suffix in place while preserving bound directory identities, proves that the
rolled-back runner is internally valid, and verifies that the independently
retained later suffix authority rejects it. Concurrent validation regressions
also prove temporary legacy-path module globals are isolated and restored.

A real batch must use the independently audited full bundle, initialise and
retain the genesis suffix authority off-runner, use an external supervisor for
parent-death enforcement, and pass an independent final-hash audit. This
prototype's tests do not create a runner for, or execute a batch against, the
real full branch.
