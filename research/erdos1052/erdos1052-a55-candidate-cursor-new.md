# Fine-grained a=55 candidate cursor: standalone snapshot

Status: **experimental and not connected to any a=55 checkpoint or run**.

The new, separate module
`erdos1052-a55-candidate-cursor.py` has SHA-256
`1852c784daf69dccdcc719541cb93334251aa49966253a9f650b2d5b42f00cd1`.
It does not edit the hash-pinned generic enumerator or any existing checkpoint.

## What is implemented

The module gives immutable JSON cursors for all loop phases in the generic
`candidate_rows` generator:

1. repeated-only prime powers;
2. direct odd-row enumeration;
3. compulsory bases and powers;
4. the first bounded-smooth-product pass and its dyadic-cost loop; and
5. the second smooth-product / optional-prime-power pass.

It also cursors the direct singleton and every
divisor-product / cost / orientation position in `one_or_two_rows`.
Each call advances at most one raw loop position.  An internally rejected
position returns `(None, successor)` rather than scanning until the next
yield.  Thus a future checkpoint manager can durably record progress even in
a long no-yield interval.

Each cursor binds the exact generator inputs and the pinned generic-enumerator
hash, includes a digest over its position, and can emit a transition receipt
containing the before cursor, yielded item, and after cursor digests.  The
input cursor is never mutated.  Retrying the same cursor returns the same item
and successor.

## Verified evidence

The bounded self-test:

```text
python3 research/erdos1052/erdos1052-a55-candidate-cursor.py
immutable candidate/tail cursor self-test passed
```

It checks:

- exact sequence equality with the hash-pinned generators for hand-selected
  cases covering every phase;
- exact equality for every distinct candidate and tail call captured while
  fully exhausting exponents 1 through 15, 17, 19, and 21;
- JSON round-trip and same-cursor replay stability at every step;
- input-cursor immutability and position-digest tamper detection;
- exact old-order smooth-divisor traversal under nontrivial truncation; and
- Python bytecode compilation.

An independent read-only audit also fuzzed
2,500 bounded candidate contexts and exhaustively checked small smooth-factor
spaces.  It found and prompted fixes for (a) the earlier API scanning multiple
rejected positions in one call and (b) an empty-cost-range edge case when
`spare == 0`.  The latter's concrete counterexample now matches exactly:
the generic and cursor generators both yield only `(125, 5)`.

## Required before any a=55 run

The cursor module alone is not a durable search.  A new versioned checkpoint
driver must:

1. pin the cursor-module SHA-256 as well as every existing search dependency;
2. root an append-only transition ledger at each initial cursor;
3. validate every ledger edge by replaying exactly one cursor step;
4. atomically replace a parent work item with both its continuation and any
   child state, placing the child first to preserve depth-first order;
5. leave the input cursor pending if classification, factorisation, pruning,
   validation, serialisation, `fsync`, or replacement is interrupted;
6. prove by ledger replay that no cursor may be inserted merely by recomputing
   an unkeyed digest (a digest detects corruption, not malicious or buggy
   whole-checkpoint replacement);
7. pin and validate the durable PARI cache and exact-prune registry used by the
   current multi-prune frontier;
8. preserve resource limits and never treat a timeout as completion; and
9. pass exhaustive small-exponent equivalence plus crash injection before it
   is allowed to read or clone an a=55 checkpoint.

No long search should use this snapshot until the revised one-position code
and that future atomic ledger driver have both passed independent adversarial
review.
