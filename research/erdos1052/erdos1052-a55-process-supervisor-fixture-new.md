# Fixture qualification of the missing process supervisor

`erdos1052-a55-process-supervisor-fixture.py` is an isolated qualification
artifact for the process-lifecycle layer required by the production-caller
design. It cannot import, provision or advance an Erdős 1052 runner. In
particular, it does not weaken the fail-closed production caller and does not
touch a published branch, suffix authority, cache or checkpoint.

## Qualified lifecycle properties

The fixture starts a small shim in a new session. The shim reports its PID and
PGID and blocks on a private pipe. Before releasing it, the supervisor:

1. checks that PID and PGID identify the new session leader;
2. reads a process start identity and narrowly binds the command to the unique
   request token and this fixture's absolute script path; and
3. atomically replaces and fsyncs a canonical journal containing the exact
   request, PID, PGID, start identity and command binding.

Only then does the supervisor release the shim to `exec`. The exec preserves
the recorded PID and PGID. A hard deadline sends `SIGKILL` to the process
group, waits for the owned leader and proves the group has disappeared. The
fixture worker creates a real descendant which ignores `SIGTERM`; both the
ordinary timeout and supervisor-death cases first prove that this descendant
joined the group. A separate regression makes the leader exit successfully
while that descendant remains; the supervisor authenticates and kills the
residual group before recording completion.

Recovery holds the journal lock while inspecting a running record. It refuses
to signal anything unless the recorded leader, if present, has the same start
identity and every remaining group member contains both the request token and
the absolute fixture path. A leader-gone orphan group is then killed and its
disappearance is verified before the journal changes to `recovered`. This is a
cooperative local identity check, not protection against a hostile process
that can forge command arguments or rewrite the journal.

Interrupted journal temporaries are cleaned only when their complete filename
matches `.supervisor.json.<32 lowercase hex>`, under the authenticated lock.
Near matches are preserved. Journal writes are exclusive, canonical, bounded,
fsynced, atomically replaced and followed by a directory fsync. Every journal
state has an exact field and payload schema. Symlinks in the supplied journal
path are rejected before resolution, including a symlinked root or parent.

## Executed stateful fixtures

The self-test covers:

- a durable prepared request with no child;
- a successful stopped-shim launch and exec;
- a normally exiting leader with a still-live descendant;
- a deadline that kills and reaps a leader plus a live descendant;
- death before shim readiness;
- death after the running record but before release;
- exec failure after release;
- malformed but digest-valid `finished` journal rejection;
- root and parent-directory symlink rejection;
- exact temporary-journal cleanup with near-match preservation;
- external supervisor `SIGKILL`, leaving a released leader and descendant for
  a separate recovery invocation;
- an owned leader killed and reaped while its authenticated descendant remains,
  exercising the leader-gone recovery path; and
- a simulated PID/start-identity reuse mismatch which fails closed without
  signalling the live process.

The following checks passed on 6 December 2026:

```text
python3 -m py_compile research/erdos1052/erdos1052-a55-process-supervisor-fixture.py
python3 research/erdos1052/erdos1052-a55-process-supervisor-fixture.py selftest
a55 process supervisor fixture self-test: ok
```

Optimised Python is rejected and `git diff --check` passes.

## Remaining production integration

This verifies the stated fixture lifecycle for token-propagating descendants;
it does not qualify the production caller. A new caller version must still
integrate this launch contract with the wrapper's suffix-authority state
machine and prove, in one fixture suite, that:

- `already_committed` and `recovered_committed` perform zero launches;
- `pending_exact_retry` retains the exact prepared request;
- a current `complete` record revalidates the prefix, suffix authority, local
  control and full combined replay before reporting success;
- runner/request-directory creation and deletion are bound to authenticated,
  durable identities in the same exception-safe ownership scope;
- calibration runs the exact child preamble twice and pins the resulting
  deadline; and
- a lost response retries the same transition without advancing twice.

Three operating-system boundaries remain explicit blockers rather than fixture
claims:

- an arbitrary descendant does not necessarily retain the request token in its
  command line, so a leader-gone group cannot be authenticated by this scheme
  without constraining the child launcher or using a persistent lifecycle
  service;
- the fixture detects symlinks and an identity change during resolution, but
  journal I/O is still path-based rather than entirely relative to a retained
  directory descriptor, leaving a journal-root replacement race outside this
  cooperative test model; and
- process groups supply lifetime cleanup, not a hard aggregate memory, CPU or
  filesystem quota. Production needs platform resource containment in addition
  to the wrapper's cooperative limits.

The production process should also have a persistent lifecycle owner such as
`launchd`. Without that owner, recovery can kill an orphan after restart, but
there is inevitably an interval between the supervisor's death and recovery.
The current fail-closed caller therefore remains correct: provisioning and
real batches must stay disabled until a separately versioned integration and
independent final-hash audit pass.
