# Durable continuation of the exponent-55 support search

The scoped support-pruning search can now be split into exact recursion
subtrees and resumed without replaying completed subtrees.  The implementation
is [`erdos1052-a55-checkpointed-support-search.py`](erdos1052-a55-checkpointed-support-search.py).
It does not change the hash-pinned generic enumerator.

## Why the checkpoint is complete

At a chosen row depth the scoped enumerator records the full state needed by
its recursive `search` call:

* the reduced abundance numerator and denominator;
* remaining dyadic budget and previous row;
* the complete accepted-base set; and
* the ordered tuple of accepted tail rows.

The initial fixed rows, absent bases and phase minima come from the named
`simple3` or `simple5` case in the checkpoint metadata.  Resuming a state
calls the same scoped recursive function with exactly these values. Candidate
iteration order is unchanged: the lazy divisor object is re-iterable and was
previously checked against the eager sequence, while a frontier is cut only
between complete recursive calls.

The checkpoint is an atomic JSON file. A pending state is removed only after
its entire subtree returns. If Python, GP, or the machine stops during a
factorisation or candidate scan, the old checkpoint remains valid and the
same pending subtree is retried. This may repeat work but cannot skip it.
Completed subtrees, solutions, visit counts and support-prune counts are saved
after every task. An exclusive lock prevents two writers from consuming the
same frontier.

For auditability, the file retains every full state in a permanent catalogue,
the initial root IDs, every parent-to-child refinement edge (including an
empty child set), and a result record for each refinement or completed task.
An ordered operation ledger proves that every processed state is reachable
from a root and processed exactly once; the pending set must be exactly the
reachable states not yet processed. The aggregate visits, prunes and solutions
are checked against the result ledger.
An unkeyed canonical SHA-256 digest detects accidental or incomplete edits to
the whole checkpoint; it is an integrity check, not authentication against a
person deliberately rewriting both the data and its digest.

A large pending task can be replaced transactionally by deeper child states
with `refine`. The parent remains in the on-disk checkpoint until the complete
refinement returns and the atomic replacement succeeds. This provides a safe
way to make tasks smaller before a long continuation.

Refinement is not an interruptible candidate cursor. It must enumerate the
parent's complete next layer before any children are committed. A parent with
an exceptionally large candidate loop can therefore hit the same time or
memory limit during `refine`; in that event the old parent remains pending and
no progress is claimed. The format guarantees safety across interruption, not
that every pending subtree can be subdivided within a chosen resource bound.

## Commands

Create a shallow frontier (depth one is deliberately the default):

```bash
python3 research/erdos1052/erdos1052-a55-checkpointed-support-search.py \
  init /path/to/simple5-frontier.json --case simple5
```

Split the next pending task one row deeper, process one complete subtree, or
inspect progress:

```bash
python3 research/erdos1052/erdos1052-a55-checkpointed-support-search.py \
  refine /path/to/simple5-frontier.json --depth 1
python3 research/erdos1052/erdos1052-a55-checkpointed-support-search.py \
  resume /path/to/simple5-frontier.json --max-tasks 1
python3 research/erdos1052/erdos1052-a55-checkpointed-support-search.py \
  status /path/to/simple5-frontier.json
```

`--memory-mib` first attempts to cap Python's address space. On macOS, where
this host rejects `RLIMIT_AS`, the runner installs a daemon watchdog over
Python's high-water RSS and exits with status 75 once the threshold is
reached. The watchdog is sampled rather than a kernel hard limit, so a rapid
allocation can temporarily overshoot. It terminates the GP child before the
emergency exit and leaves the current task pending. The GP child is otherwise
outside the Python cap and retains its separate PARI stack setting. A resource
failure is never reported as search completion.

`--wall-seconds` applies a separate timer to each resumed or refined subtree.
It is disarmed before any checkpoint mutation. On expiry the runner terminates
and reaps GP, exits with status 124, and leaves the task pending in the old
checkpoint. A forced 0.001-second test reproduced that exit, reloaded the
unchanged twelve-state frontier, and left no GP process. The frontier created
before this guard is accepted by one explicitly pinned compatible manager
hash; its next successful commit migrates it to the current manager hash.

## Verification and limitations

The self-test partitions fully exhausted searches at exponents 6, 10 and 15,
resumes every state, and reproduces both the exact solution set and exact
visited-state count of the unpartitioned scoped enumerator. It also checks a
refinement and an atomic JSON round trip. A simulated worker interruption
leaves the on-disk parent unchanged, and a simulated failure at `os.replace`
also preserves the previous checkpoint before a successful retry. Both the
generic enumerator, support wrapper and checkpoint-manager hashes are stored
and checked on resume, preventing a checkpoint from silently crossing an
implementation change. The manager refuses `python -O`, and durable integrity
checks use explicit exceptions rather than optimisable assertions.

No unbounded exponent-55 continuation has been run with this checkpoint
manager. The saved format and tests establish interruption safety; they do not prove
the `simple3` phase, the `simple5` phase, or all of `a=55` impossible. Search
completion requires an empty pending list and a final independently audited
checkpoint.

## Current durable frontier

The simple-5 frontier is initialised at
[`checkpoints/a55-simple5-frontier.json`](checkpoints/a55-simple5-frontier.json).
One bounded one-row refinement completed under the 512 MiB sampled RSS guard.
It replaced five depth-one roots with twelve pending states and records 14
enumerator visits, no completed task, no solution and no support prune. This is
a safely resumable frontier, not phase completion. No second refinement or
unbounded search was run.

One attempt to complete the first pending subtree used a 30-second wall-clock
limit and the 512 MiB RSS watchdog. It reached several certified PARI
factorisations but timed out during another factorisation and exited with
status 124. The checkpoint retained its exact pre-run SHA-256
`e13d07f99780c82c64ce38eae1b77135bd7c55462538327d225b67e01d31225a` and
the same twelve pending states, 14 visits, zero completions, zero solutions and
zero recorded support prunes. Process inspection found no orphan GP. The same
task was not retried. Further progress requires refining that task or a finer
candidate cursor; repeating the unchanged 30-second completion attempt is not
new evidence.
