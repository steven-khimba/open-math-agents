# Complete bounded DFS closure of frozen `a = 55` frontier index 88

## Result

`erdos1052-a55-index88-bounded-dfs-closure-replay.py` exhausts frozen
177-item frontier index 88, corresponding to original 193-item index 94.
It closes the complete replacement stack in 19 operations.

The traversal contains two prepared states and three child transitions. Two
child states close by the exact physical-base-overlap test.  The remaining
candidate continuations close by five sieve tests, five gcd tests, and two
complete candidate exhaustions.  No abundance-bound leaf is used.

The replay independently factors six inputs, each at most 81 bits,
multiplies every factorisation back to its input, and certifies all resulting
primes with PARI/GP.  It pins the immutable 177-item frontier, the saved-head
audit, and the reusable DFS engine.  It also checks the exact source state ID,
canonical work digest, complete trace digest, source preservation, and
optimised-Python refusal.

Together with the fifteen earlier independently audited exclusions, this
would leave 161 logical items after independent review.  It does not update
the non-executable 162-item artefact or any persisted search state.

## Scope

This is a finite certificate for one state in the restricted `a = 55`
search.  It is not a proof of the complete `a = 55` case, an executable
checkpoint, or a proof of the unrestricted Erdős 1052 theorem.
