# Two further complete bounded a=55 DFS closures

## Result

Two additional items in the immutable 177-item derived frontier close under a
complete replacement-stack traversal:

- derived index 171, state
  `46d4ac2f7dd498e9a5575e277c39efe0cc6794a8ca6bba7dff7f88e87c638cb6`,
  in 29 operations;
- derived index 172, state
  `97efad9ddfb1ed4e918d7e7f5b9aeed40c9bd642d0c3b41aec2ad6d58748d10e`,
  in 22 operations.

They are distinct from the six previously certified derived indices 86, 144,
170, 173, 175 and 176. Therefore these certificates reduce the logical
frontier from 171 to 169 items. They do not alter the saved 177-item artifact,
the original branch, any cache or any executable checkpoint.

## Exact replay

`erdos1052-a55-next-two-bounded-dfs-closures-replay.py` pins the frontier,
the saved-head audit and the preceding two-closure replay. It reconstructs the
saved branch head, checks the exact source items and then exhausts every
replacement produced by `prepare_state` and `process_candidate`.

The seven terminal surviving states close by the existing exact abundance
upper bound: four below index 171 and three below index 172. The replay records
the exact residual, rational upper bound, positive gap, minimum next base,
budget and required exponent multiset for each such leaf, and pins their
canonical digest.

All uncached factor inputs have at most 68 bits. Each factorisation is checked
by multiplication, and the union of resulting prime factors is certified by
PARI/GP. The two traversals share four in-memory factor results when run in
sequence, so the pinned per-traversal callback counts are 15 and 12; an
isolated discovery run saw 15 and 16. The replay's prime-certificate union
contains the factors when first computed, so this reuse does not omit a prime
certificate.

The replay refuses optimized Python, verifies the protected source bundle is
unchanged and checks its own pinned trace digests. It currently prints:

```text
a55 next two bounded DFS closures: PASS (frontier indices 171,172; operations 29,22; logical remainder 169; max factor input 68 bits)
```

## Scope

This is a finite exclusion inside the conditional `a = 55` search. It neither
proves that this whole finite frontier is empty nor establishes the unrestricted
uniform bound on the binary exponent of unitary perfect numbers. Items stopped
by the probe's operation or wall limits remain unknown.
