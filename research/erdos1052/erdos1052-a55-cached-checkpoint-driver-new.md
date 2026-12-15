# Versioned cached continuation of the exponent-55 frontier

[`erdos1052-a55-cached-checkpoint-driver.py`](erdos1052-a55-cached-checkpoint-driver.py)
connects the audited durable PARI cache to the checkpointed simple-5 search.
It is a separate opt-in driver: the hash-pinned generic enumerator, checkpoint
manager, durable-cache module and original frontier are unchanged.

## Migration and coverage

`init` takes an existing audited frontier and creates three distinct artifacts:

* an exact logical clone under the current checkpoint-manager hash;
* a new empty cache with an immutable random identity; and
* an immutable run descriptor binding that checkpoint to that cache.

The source, descriptor, destination and cache paths are resolved and must be
pairwise distinct.  Initialisation locks the source, descriptor, destination
and a cache-initialisation token in canonical path order, then repeats the
nonexistence checks under those locks.  It validates the complete source
ledger, writes and reloads the destination, compares every logical checkpoint
field except the transport digest and compatible manager hash, and checks that
the source bytes are unchanged.  The descriptor is the commit marker and is
published last.  An interrupted initialisation can therefore leave an orphan
clone or cache, but cannot publish a run which silently lacks frontier
coverage.

The descriptor pins the driver, manager, support wrapper, generic enumerator,
durable-cache module and the transitively loaded PARI replay module.  It also
records the cache schema and cache identity.  Resume and status fail closed if
any pin differs, the checkpoint is absent, or that exact cache is absent or
has a different identity.  These canonical SHA-256 digests detect accidental
or incomplete changes; as in the underlying manager, they are integrity
checks rather than authentication against a person deliberately rewriting a
file and its digest.

## Complete cache routing and validation

The manager compiles the recursive enumerator into a scoped globals mapping,
while retained helper functions still reference the generic module's actual
function-globals dictionary.  The driver patches both mappings, plus the
mapping returned by the support wrapper.  It starts large candidate filtering
from the original generic generator rather than wrapping the already
PARI-filtered replay callback, so composite non-powers cannot bypass the
durable classification cache.  The self-test verifies that the retained
`supplier_congruence` helper resolves the installed cached factor callback and
that all candidate routes resolve the same cached callback.

Every cached factor hit is structurally checked, exactly recomposed and given
fresh primality validation: SymPy below `2^64`, and a direct PARI `isprime`
proof above it.  Positive prime-power hits are exactly recomposed and their
root primality is freshly checked.  Negative classification hits rerun a raw
PARI pseudoprime, primality, perfect-power and root-primality classification,
bypassing the replay module's process-local memoisation.

A cache miss is atomically saved before it returns to the recursive search.
The parent frontier remains pending until the entire subtree or refinement
returns and the checkpoint manager performs its later atomic replacement.
Thus an interruption can preserve reusable cache work or repeat work, but it
cannot remove an uncovered branch.  Descriptor and checkpoint locks prevent a
stale concurrent writer from overwriting progress.

## Commands

Inspect the current bound run:

```bash
python3 research/erdos1052/erdos1052-a55-cached-checkpoint-driver.py \
  status research/erdos1052/checkpoints/a55-simple5-cached-v1-run.json
```

Process or refine at most one complete pending task with explicit resource
limits:

```bash
python3 research/erdos1052/erdos1052-a55-cached-checkpoint-driver.py \
  resume research/erdos1052/checkpoints/a55-simple5-cached-v1-run.json \
  --max-tasks 1 --memory-mib 512 --wall-seconds 30
python3 research/erdos1052/erdos1052-a55-cached-checkpoint-driver.py \
  refine research/erdos1052/checkpoints/a55-simple5-cached-v1-run.json \
  --max-tasks 1 --depth 1 --memory-mib 512 --wall-seconds 30
```

A timeout exits through the unchanged checkpoint manager with the active
parent still pending.  Repeating the same bounded attempt is not evidence of
search progress unless either a checkpoint operation commits or the sidecar
gains a newly validated cache entry.

## Verification and current state

The standalone cache and driver self-tests pass.  They cover exact migration,
reload, cache-before-checkpoint interruption, direct and retained-helper
callback routing, missing-cache refusal, path-alias refusal, source-lock
contention, and the cache module's structural, identity and atomic-write
tests.  Separate direct probes passed for PARI prime, prime-power,
composite-non-power and primality validation.  No long search was run.

An independent adversarial audit first found and caused fixes for retained
helper globals, migration locking/path aliasing and the transitive PARI replay
hash.  A follow-up audit passed driver SHA-256
`44cbbcda23e4c93db9bb8c255c8ed676d4216b3934cb031a0e37eda44e274d3c`
with no substantive finding.

The current opt-in run is:

* descriptor: `checkpoints/a55-simple5-cached-v1-run.json`;
* frontier: `checkpoints/a55-simple5-cached-v1-frontier.json`;
* cache: `checkpoints/a55-simple5-pari-cache-v1.json`;
* cache identity: `5ce1a801-b672-4ee8-81c0-182d8b3cc85d`.

Status is twelve pending states, zero completed tasks, fourteen enumerator
visits, zero support prunes and no solution.  The cache is empty immediately
after migration.  The original frontier remains byte-for-byte unchanged at
SHA-256 `e13d07f99780c82c64ce38eae1b77135bd7c55462538327d225b67e01d31225a`;
the pinned generic remains
`c94138a1e66589a1702b4eba68a27902114d5a0cadbb7f2c830ca5c7c9b78bc3`.
This establishes a safe cached continuation path, not completion of simple-5
or exponent 55.
