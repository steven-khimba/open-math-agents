# Cursor/frontier production adapter: required single-log design

Status: **design only; production integration is intentionally blocked**.

The independently audited cursor ledger cannot safely be attached to the
current frontier checkpoint as a thin wrapper.  The frontier is one atomically
replaced JSON file, while the cursor ledger is a directory of independently
committed transaction files.  No ordering of those two commits can atomically
replace a parent with both its accepted child and cursor continuation:

- ledger first can publish a successor which the frontier does not reference;
- frontier first can publish a child while the cursor remains at its input;
- recovery cannot distinguish a crash from an operation which never began
  without trusting a second mutable head or repeating an externally visible
  child outcome.

The existing recursive Python `search` call stack is also not serialisable.
Consequently, a safe adapter must be a new, explicit-state, event-sourced DFS
engine with one authoritative append-only operation log.  It may reuse the
audited cursor transition functions and transaction validation, but it must not
commit cursor and frontier state in separate authorities.

## Verified source snapshot

The read-only snapshot checked while preparing this design was:

- multi-prune driver SHA-256
  `de9fe677ac1e51af79d4a3f5acaf50c1b19c6da90faa25968d04a42eaf65b4b4`;
- cursor-ledger SHA-256
  `33f4deb63a91fde1b8df70196686146361761cdfe31a804fb38fc6c8b46010ea`;
- outer descriptor SHA-256
  `6dd3a351baea38fd50a99e495353f0e2e46207592a63804b740248490369d9a2`;
- inner descriptor SHA-256
  `d7a0dddd721eeeb36672f5a9ea2d7a0ebc55603fe2707d7732848273e942b8ba`;
- frontier SHA-256
  `eaa689bd83e30d32ad2832489428f44bf35c4fcef8a4551f3d1e0d8ad44642f4`;
- cache SHA-256
  `f2c6dd28d447880095a6448cc59623ff905fefce6820ddbb3a83e2088d89517b`;
- exact-prune registry SHA-256
  `17af4d3821d8671ae815403eeeafa0dd242210689e9146e23220690cc12aaa9e`;
- cache identity `e6932d1c-a302-4670-9e2d-d36bff08096a`.

The frontier still has 186 pending states, 10 prior operations, zero completed
tasks, 197 visits, zero committed support/exact-prune events and no solutions.
The cache has 25 factorisations and 1,270 classifications.  The checks were
read-only; no search, clone or a=55 candidate transition was run.

## One authoritative work list

The new run starts from an exact logical clone of the current frontier and a
fresh cache identity containing an exact validated clone of the current cache.
Its manifest pins every source hash above, the generic/support/manager/cache
module hashes, the cursor and cursor-ledger hashes, and the complete public
exact-prune registry.

The operation log derives a work list from the 186 source roots in their
existing order.  A work item is one of:

1. `state`: an unentered search state;
2. `candidate_continuation`: a prepared state plus its exact next candidate
   cursor and all values needed to revalidate preparation;
3. `tail_continuation`: the corresponding one/two-row cursor; or
4. no item, when the branch is closed.

The work list is never stored as a trusted mutable snapshot.  It is rebuilt by
replaying every operation from the source roots.  Each operation file is
sequence-numbered, digest-chained, fsynced and published without overwrite.

## Atomic DFS transitions

Exactly one operation replaces `work[0]`:

- accepted candidate: `[child_state, successor_continuation]`;
- rejected or internally non-yielding position: `[successor_continuation]`;
- exhausted cursor: `[]`;
- entered state which prepares a cursor: `[initial_continuation]`;
- terminal/pruned/failed-bound state: `[]` plus its validated outcome.

Null successors are omitted.  The child is always before the continuation, so
prepending this replacement to `work[1:]` exactly reproduces recursive DFS.
No operation may carry a cursor supplied by the caller: its before cursor is
the replay-derived work head and its after cursor is recomputed with the pinned
cursor module.

Initial source frontier states were already counted when that frontier was
created, so entering them has `visit_delta = 0`.  Newly emitted child states
have `visit_delta = 1` when entered.  Replayed totals must equal the original
manager's visit convention; they are not inferred from operation counts.

## Exact state-entry order

Entering a state must reproduce the generic enumerator in this order:

1. account for the visit under the rule above;
2. handle `residual == 1` and its exact solution conditions;
3. reject zero budget or a denominator overlapping a known base;
4. invoke the installed `MultiPruner` on the denominator, budget and complete
   accepted-row prefix **before factorisation**;
5. factor the denominator through the descriptor-bound durable cache;
6. apply minima/repeated-only exponents, required-count, abundance upper bound,
   compulsory cost, parity and row-limit calculations unchanged;
7. create a tail cursor when `row_limit <= 2`, otherwise a candidate cursor.

Every preparation value is recomputed during replay.  Exact-prune events are
embedded in the same operation as the branch closure and must identify that
operation, certificate, target, budget and row-prefix digest.  A registered
denominator reaching factorisation is a hard failure.

## Candidate and tail outcomes

For each yielded candidate, replay the original predicates in their original
order: forbidden gcd, dyadic cost, budget/single-required restriction,
prime-power classification, base reuse, required exponent and remaining
required-row capacity.  An accepted result contains the complete encoded child
state; replay recomputes it byte-for-byte.

There is one cache-specific ordering requirement.  For `base is None` and
`row >= 2**64`, call the cloned cache's `classify_prime_power` exactly as the
existing cached candidate wrapper does.  A negative classification closes the
candidate; a positive result supplies `base` before the generic sieve/factor
path.  Smaller `base is None` rows follow the original small-primary sieve and
cached factorisation route.

Tail items repeat every original factor, uniqueness, known-base,
repeated-exponent and required-exponent check.  A solution outcome carries the
exact recomposed integer.  No opaque caller-provided outcome is accepted.

## Cache and interruption semantics

The cache remains a separately durable, content-validated optimisation, never
the authority for coverage.  A cache write may survive before an operation
commit because factor/classification results are deterministic, independently
revalidated and idempotent.  A failure or timeout at any point before operation
publication leaves the same work head pending.  A visible operation contains
the complete child/continuation replacement.

The runner retains the manager's address-space/RSS guard and a wall-clock guard
which terminates and reaps PARI before exiting 124.  Requested batch size is
never evidence of completion.  A killed batch recovers the exact committed
operation prefix and replays its work list before doing more work.

## Required bounded qualification

Before a production clone may be created:

1. exhaust explicit-state runs for exponents 1–15, 17, 19 and 21 and compare
   exact solutions and visits with the hash-pinned recursive enumerator;
2. compare accepted/rejected candidate order and child states at exponents 6,
   10 and 15 with the existing frontier split/rejoin implementation;
3. cover direct, required, smooth pass 1, smooth pass 2, repeated-only,
   singleton-tail and pair-tail cursor phases;
4. test the exact-prune registry with bounded synthetic target states, including
   proof-event linkage and the factorisation guard;
5. inject failure before/after cache persistence and every operation publication
   boundary, plus processor, validation, serialisation and PARI failure;
6. verify cross-process lock exclusion, middle-operation deletion, suffix
   replay, duplicate operation/task rejection and non-overwriting publication;
7. initialise only temporary clones and prove source descriptor, frontier and
   cache bytes remain identical; and
8. obtain an independent adversarial audit of the final source hash.

Only after all eight gates pass should a separately named production clone be
initialised.  Initialisation is not a search run; its immutable descriptor is
published last.  The first a=55 operation still requires a fresh status/pin
check and must be explicitly distinguished from successful subtree completion.

Until this single-log engine exists and passes those gates, the audited
standalone cursor ledger remains useful verification infrastructure but is not
authorised to read, clone or advance the a=55 frontier.
