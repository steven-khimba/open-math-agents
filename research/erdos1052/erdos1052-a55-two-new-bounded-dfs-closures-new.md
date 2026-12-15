# Two further a55 frontier states close by bounded exact DFS

Two additional stable states in the immutable 177-item `a=55` derived
frontier have complete finite descendant trees.  They close in 29 and 22
engine operations.  Every accepted leaf is rejected by the strict exact
abundance upper bound, while every other cursor candidate is rejected by an
elementary engine condition.

These are closures of the complete saved source items, not samples of their
children.  They are disjoint from the four previously certified source indices
86, 144, 173 and 176.  Together the six certificates logically reduce the
177-item view to 171 items.  No checkpoint, cache or saved work list has been
rewritten.

| source index | state ID prefix | operations | exact factor inputs | largest input |
| ---: | --- | ---: | ---: | ---: |
| 170 | `63bc9d69ff97` | 29 | 13 | 62 bits |
| 175 | `ad465eac43ce` | 22 | 14 | 63 bits |

## Complete exhaustion at index 170

The source cursor accepts row 29, whose child immediately closes by the exact
upper bound.  It then accepts 31.  In the 31-child cursor, rows 33 and 35 fail
the small-primary sieve and row 37 creates a child.  In that cursor, 39 fails
the sieve, 41 fails the exact gcd condition and 43 creates another child.  Its
row 45 fails the sieve, while row 47 creates a terminal state that closes by
the exact upper bound.  All three nested continuations then return no item.

Back at the source cursor, rows 33 and 35 fail the sieve.  Row 37 creates the
second branch.  There, 39 fails the sieve, 41 fails the gcd condition and 43
creates a terminal state that closes by the upper bound.  The child and source
continuations then return no item.  Thus all three surviving terminal states
have strict positive exact abundance gaps and the entire replacement stack is
empty after 29 operations.

## Complete exhaustion at index 175

The source cursor first accepts row 19.  Its child rejects 21 by the sieve and
accepts 23; the resulting terminal closes by the exact upper bound.  The child
continuation and its complete interval are then exhausted.

At source level, 21 fails the sieve and 23 creates a second child.  That child
rejects 25 because its prime base is already used, rejects 27 because the
required exponent is incompatible, and accepts both 29 and 31.  Each accepted
row creates a terminal state with a strict positive upper-bound gap.  The
child continuation is then exhausted.  Finally, the source cursor rejects 25
and 27 for the same exact reasons, accepts 29 into a fourth upper-bound-closed
terminal, and returns no item.  The full replacement stack is empty after 22
operations.

## Reproducible certificate

[`erdos1052-a55-two-new-bounded-dfs-closures-replay.py`](erdos1052-a55-two-new-bounded-dfs-closures-replay.py)
hash-pins the immutable 177-item frontier, its canonical and ordered-work
digests, the saved-head audit, the generic exact-abundance implementation and
both earlier closure replays.  It also pins both new source indices, complete
state IDs and full work-item digests.

The replay executes the real replacement-stack semantics until each stack is
empty.  It requires the exact operation counts and canonical digests of the
full 29- and 22-operation traces.  It reconstructs all seven terminal
upper-bound records as exact rational residuals, bounds and positive gaps; the
ordered record bundle has canonical SHA-256

```text
aa91e236b61bddd78f85bee529f7ad965e6f135c9454cb5b1cc6afce98299b40
```

The two cases independently use 13 and 14 uncached exact factor inputs.  Every
factorisation is checked by multiplication, the maximum input is 63 bits, and
every resulting prime is certified by PARI/GP `isprime`.  The replay refuses
optimised Python and snapshots the complete branch bundle and pinned inputs
before and after execution.

Recorded command:

```bash
python3 research/erdos1052/erdos1052-a55-two-new-bounded-dfs-closures-replay.py
```

Expected output:

```text
a55 two new bounded DFS closures: PASS (frontier indices 170,175; operations 29,22; logical remainder 171; max factor input 63 bits)
```

The discovery probe
[`erdos1052-a55-new-frontier-short-closure-probe.py`](erdos1052-a55-new-frontier-short-closure-probe.py)
used isolated workers with a 30-operation limit, a five-second post-load search
timer, at most 30 uncached factor inputs of at most 96 bits, a 40-second CPU
limit, a 35-second whole-worker wall limit and a monitored 2 GiB resident-memory
ceiling.  Every cap hit was reported as `unknown`; it was never counted as a
closure.  The probe is discovery evidence only, not part of the final proof.

This closes two further bounded work items.  It does **not** close the other
171 logical items, all of `a=55`, the unrestricted binary exponent, or Erdős
1052.
