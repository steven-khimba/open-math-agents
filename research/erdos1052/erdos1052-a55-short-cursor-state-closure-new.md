# A three-row cursor closes one complete a55 frontier state

One further complete stable-state item in the immutable 177-item `a=55`
frontier is impossible. Its entire descendant search has only three candidate
rows and closes in eight exact engine operations. This is a closure of the
saved work item itself, not only of one child.

The item is derived-frontier index 86, with state ID

```text
3e46349de0d249c0e7563689ebe8ddf7b41809172bb5edc30aa59ae502182e04
```

and canonical work-item SHA-256
`8d607e4b447adb15a8a862bd4a5cd4a8ee83e4deb6ec46d5ac93b6be43be31c3`.

## Complete branch exhaustion

Preparing the saved state gives the exact candidate interval `[313,313]`.
The cursor yields the prime row `313` and then terminates. The row has dyadic
cost one, uses a new base and passes every acceptance condition, so it creates
child state `663580a7...93ed51`.

Preparing that child gives the exact interval `[315,317]`. Its cursor yields
exactly two rows and then terminates:

* `315 = 3^2 * 5 * 7` fails the pinned small-primary sieve and creates no child;
* `317` is prime, has dyadic cost one and passes acceptance, creating child
  state `0283ef1e...bc7ca`.

The final child has residual abundance

\[
 R={7507759569250484026867712\over7212183230214884018780793},
\]

remaining budget 28 and least possible future row 319. Its mandatory future
base/exponent conditions are

```text
(3,8), (11,3), (53,1), (157,1), (683,1), (2971,1), (48912491,1).
```

The pinned exact-abundance routine computes a rational upper bound `U(319)`
for every possible remaining completion and proves `U(319) < R`. The replay
stores the exact bound and positive gap in integer `Fraction` form; their full
record has canonical SHA-256

```text
521e2b241e5f53674806f8b7e07ee16b9f2678d537f20e942124e45731404b17
```

Thus the `317` child closes by `upper_bound`. The child continuation after 317
and the original continuation after 313 both then return `candidate_no_item`.
There are no unexamined cursor phases, successors or work items below this
saved state.

The complete operation trace is therefore:

1. prepare the saved state;
2. accept row 313 and create its child;
3. prepare the 313 child;
4. reject row 315 by the exact sieve;
5. accept row 317 and create its child;
6. close the 317 child by the exact abundance bound;
7. exhaust the 313-child cursor; and
8. exhaust the saved-state cursor.

## Bounded replay

[`erdos1052-a55-short-cursor-state-closure-replay.py`](erdos1052-a55-short-cursor-state-closure-replay.py)
hash-pins the read-only 177-item frontier, its canonical digest and ordered work
digest, the saved-head audit and the generic abundance implementation. It runs
the real state and candidate transitions in memory and requires the exact
eight-operation trace above.

All eight factor inputs are reconstructed exactly with SymPy and checked by
multiplication. None depends on the saved factor cache; the largest is only 83
bits. Every resulting prime, including 313 and 317, is batch-certified with
PARI/GP `isprime`. The replay refuses optimised Python and snapshots the full
published branch bundle, 177-item frontier and all pinned sources before and
after execution.

Recorded command:

```bash
python3 research/erdos1052/erdos1052-a55-short-cursor-state-closure-replay.py
```

This reduces the logical bounded frontier from 177 to 176 items. No checkpoint
or work list has been modified. It does **not** close the other 176 items, all
of `a=55`, the unrestricted binary exponent, or Erdős 1052.
