# Two lower complete bounded a=55 DFS closures

## Result

Two further states in the immutable 177-item derived frontier close under a
complete replacement-stack traversal:

- derived index 165, state
  `3eb3a16f19f0398ebea5faf7adc275df15284ab48318f26e104f7e790399ae5a`,
  in 14 operations;
- derived index 166, state
  `c2e60856ed19a2d51e9ee13d5c1b45d119932b4d88d0e1f4092598e96526778e`,
  in 6 operations.

They are distinct from the eight previously certified indices 86, 144, 170,
171, 172, 173, 175 and 176. Subject to independent audit of both new replay
pairs, the logical frontier is therefore 167 items. The frozen 177-item
artifact and all executable state remain unchanged.

## Exact replay

`erdos1052-a55-two-lower-bounded-dfs-closures-replay.py` pins and reuses the
complete replay engine from the 171/172 certificate. It checks all ten indices
are distinct, validates the exact source items and exhausts all replacements.
The three surviving terminal states close by the existing exact rational
abundance bound. Their residuals, upper bounds, positive gaps and constraint
data are pinned by a canonical digest.

All uncached inputs have at most 67 bits. Their factorizations are checked by
multiplication and every resulting prime is certified by PARI/GP. The second
case reuses two in-memory factor results from the first during the sequential
replay, so callback counts are 10 and 4; isolated discovery counts were 10 and
6. The union of first-computation prime certificates covers both cases.

The replay refuses optimized Python, checks source hashes and protected bundle
immutability, and currently prints:

```text
a55 two lower bounded DFS closures: PASS (frontier indices 165,166; operations 14,6; logical remainder 167; max factor input 67 bits)
```

## Bounded unknowns

The same probe did not close indices 160–164, 167–169 or 174 within its stated
operation, factor-count or factor-bit caps. These are unknown, not exclusions.
The extended caps were 250 operations, 100 factor inputs, 128 input bits,
20 seconds of search time, 35 CPU seconds and 2 GiB peak RSS per worker.

This remains a finite exclusion inside the conditional `a = 55` search. It is
not a proof of the unrestricted uniform binary-exponent bound.
