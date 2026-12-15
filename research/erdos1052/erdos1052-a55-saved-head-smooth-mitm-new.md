# Bounded smooth-space MITM replay at the saved a=55 head

## Result and scope

The new standalone enumerator and replay give an exact, bounded equivalence
check for one finite prefix of the saved parent cursor.  The covered range is
the saved **next unexamined** vector through the already certified simple
escape, with both endpoints included.  It contains exactly 18,956 consumed
mixed-radix transitions and 87 cursor-emitted candidates.

This does **not** cover the remainder of the parent's smooth space, advance the
production search, or establish that any row other than the final certified
escape is fully accepted.  In particular, it is a bounded prefix
feasibility/equivalence prototype rather than evidence that the present
implementation can skip a hypothetical tens-of-millions-vector tail.

## Exact semantics

The smooth-factor exponent vector has 31 coordinates.  Coordinate zero is the
fastest coordinate, so cursor order is colexicographic (ordinary lexicographic
order after reversing the vector).  The saved start is inclusive:

```text
[44,27,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
```

The inclusive stop has exponents 128 at base 3, 55 at base 11, and 1 at base
29, with all other exponents zero.  Its product gives the row

```text
2 * 3^128 * 11^55 * 29 - 1.
```

The enumerator decomposes the inclusive colex interval into disjoint boxes and
splits every box into two disjoint coordinate sets.  Every half-state retains
its complete exponent assignment.  Unique prime factorisation makes the map
from an exponent vector to its product injective; the implementation also
rejects duplicate vectors or products.  Exhaustive small-box tests compare all
returned sequences against direct Cartesian enumeration.

Four stages are kept distinct:

1. `consumed`: every vector consumed by the cursor, including vectors later
   rejected by row bounds or gcd tests;
2. `interval`: products in the exact closed interval
   `ceil((minimum+1)/2) <= P <= floor((maximum+1)/2)` for row `2P-1`;
3. `cursor_candidates`: interval rows with `gcd(row, compulsory)=1`;
4. `acceptance_gcd`: cursor candidates with
   `gcd(row+1, forbidden)=1`.

For this prefix the counts are respectively 18,956, 93, 87 and 87.  The full
transition sequence and cursor-candidate sequence are independently reproduced
by the immutable pinned cursor and compared exactly, including order.  The
known final escape is additionally run through the normal pinned
`process_candidate` path and reproduces child
`a680ba92b6c536baec935b9342ad0f3da831829db3b4d5a2ecb06f8302d7bfdd`.

## Bounds and provenance

The generic module enforces hard ceilings on factor count, exponents, integer
size, disjoint boxes, half states, results, wall time and artifact bytes.  It
checks bounds before constructing prime powers or multiplying integers.  The
actual replay used 10 boxes, at most 252 half states in one side, and a
25,000-result ceiling.  Crossing a quota fails closed; there is no partial
`complete` result.

Both programs refuse optimised Python so proof-critical checks cannot disappear
under `python -O`.  The replay hash-pins its generic module and the independently
audited saved-head replay, proof-certifies the 31 smooth bases with PARI/GP,
binds the exact state/cursor identity, and compares the complete branch bundle
and loaded source hashes before and after execution.  It never writes the live
cache, log, branch bundle, or production state.

The canonical replay artifact is
`erdos1052-a55-saved-head-smooth-mitm-artifact.json`.  It binds the algorithms,
limits, saved head, source hashes, stage digests, exact coverage statement and
certified escape.  The replay reconstructs it and requires byte-for-byte
identity.

## Files and current verification

- `erdos1052-smooth-mitm-interval.py`: reusable bounded enumerator and
  exhaustive small-case tests;
- `erdos1052-a55-saved-head-smooth-mitm-replay.py`: actual saved-prefix replay;
- `erdos1052-a55-saved-head-smooth-mitm-artifact.json`: canonical result.

Current local checks pass for the generic self-test, the 18,956-transition
saved-prefix replay, explicit `python -O` refusal, compilation and whitespace
validation.  Independent adversarial audit is required before using this as
audited coverage evidence.
