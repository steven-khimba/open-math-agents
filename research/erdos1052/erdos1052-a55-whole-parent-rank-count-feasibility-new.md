# Whole-parent rank-count feasibility probe

## One completed attempt

The recorded one-shot probe is
`erdos1052-a55-whole-parent-rank-count-feasibility-new-probe.py`, SHA-256
`e5e06feec05c49383cb9e2a9d28a3435ad7840fad880bd7c5936eb0e321a01f3`.
Its exact output is preserved in
`erdos1052-a55-whole-parent-rank-count-feasibility-new-artifact.json`, digest
`910b74ea76ea487b129a00e12cccb28c28e1e6917e9d133a443034529442ff59`.

The count-only attempt covered the specification from saved next-unexamined
vector `[44,27,1,0,...]` through the certified terminal colex vector.  It
stopped with:

```text
incomplete-quota: half-state quota crossed
```

This is not a count of the suffix and not a mathematical obstruction.  The
worker materialised zero rows, started no streaming, and was not retried.  It
used 0.684 seconds inside the worker and 0.737 seconds parent wall time.  The
sampled peak resident set of the count worker and all recursive descendants was
38,420,480 bytes, below the explicit 512 MiB monitored threshold.  The internal
algorithm limit was 10 seconds, the outer limit 60 seconds, and each MITM half
was limited to 50,000 states.  The before/after pinned saved branch and cache
bundle snapshots were identical.

An earlier launcher invocation failed in macOS `preexec_fn` before `exec` while
trying to install an unsupported address-space rlimit.  It did not start the
count worker and is not a count attempt.  The recorded probe replaced that
unsupported mechanism with the stated fail-closed RSS monitor.

## Exact quota diagnosis

The initial inclusive colex decomposition has 53 root boxes.  The first quota
failure is zero-based box 11, path `r011`.  Its varying prefix is:

```text
coordinate 0: 0..400   (base 3)
coordinate 1: 0..400   (base 11)
coordinate 2: 0..1     (base 23)
coordinate 3: 0..400   (base 29)
coordinate 4: 0..1     (base 37)
coordinate 5: 0..1     (base 43)
coordinate 6: 0..1     (base 47)
coordinate 7: 0..1     (base 53)
coordinate 8: 1..399   (base 59)
coordinates 9..30: fixed at zero
```

The existing balanced split selects left indices

```text
(0,2,3,5,7,11,13,15,17,19,21,23,25,27,29)
```

and right indices

```text
(1,4,6,8,9,10,12,14,16,18,20,22,24,26,28,30).
```

A separate count-without-storage diagnostic found exact half-state
cardinalities 80,820 and 15,143.  Thus the left half, specifically, crosses the
50,000 limit.

## Memory-bounded next algorithm

Without tightening, an ordered split at the first varying reversed coordinate divides the base-59
exponent at 200.  Rebalancing each child gives:

- lower child, exponent 1..200: 40,912 and 29,893 half states;
- upper child, exponent 201..399: 40,912 and 0 half states.

This single split resolves the observed failure without increasing the state
cap.  The children are disjoint, their union is the parent, and every lower
child vector precedes every upper child vector in colex order.

An even cheaper exact preprocessing step tightens this coordinate from 1..399
to 1..67: with every other coordinate at its box low, `59^68` already exceeds
the 400-bit smooth limit.  More generally, coordinate `i` can be tightened to
the largest `e` satisfying
`base_i^e * product(base_j^low_j, j != i) <= smooth_limit`.  All removed
vectors are invalid because other exponents cannot fall below their lows.

The principled next version is therefore adaptive count-only prepartitioning:

1. tighten every coordinate by the exact other-lows product bound, recording
   an empty box if its low vector already exceeds the smooth limit;
2. attempt the exact rank-count join under the 50,000-state ceiling;
3. on a half-state quota, split the box at its highest varying original
   coordinate and recurse lower then upper;
4. sum exact consumed and interval counts only from successful leaf boxes;
5. retain partition-node, depth, time, integer, count-bit and memory ceilings;
6. fail closed if an exact-vector box or another resource ceiling prevents a
   leaf count.

This must be audited before another whole-suffix attempt.  Raising the state
cap to 80,820 is not recommended: the measured 38.4 MiB at the failure suggests
this particular box might fit, but later root boxes were not measured and the
RSS monitor is sampled rather than a kernel allocation limit.  Recursive colex
partitioning gives a structural memory bound and eventually reaches
single-vector boxes.

A broad diagnostic intended to size every adaptive leaf was stopped after 60
seconds without a result.  It was not a count attempt and supports no whole-tail
cardinality claim.  The targeted `r011` diagnostic completed in 0.43 seconds
and materialised no rows.

## Audited adaptive attempts

The tightened adaptive module
`erdos1052-smooth-mitm-adaptive-rank-count-new.py` (SHA-256
`57de133da61aecf0d0bbcda8c38d03147e1f13e9068f05c2dba287180694c798`)
and replay (SHA-256
`74be88f10edd2c5b0591a90aabb16df2500fbd3383e30a55c2aa4a4fe0694799`)
passed author and independent audits.  Tests included 253 author exhaustive
counts, 108 exhaustive tightening boxes, 158 forced small-quota splits, 472
independent brute cases, deterministic chains, quota termination, saved-slice
18,956/93 equivalence, and the exact `r011` base-59 boundary 67 with maximum
post-tightening half size 37,198.

A single 10-second whole-parent attempt then stopped at its wall-clock quota.
Its exact artifact is
`erdos1052-a55-whole-parent-adaptive-rank-count-new-artifact.json`, internal
digest `3b1fa39c8bcbc4ec0d4fb78c0af45a94a04406dca2670698a8009c55944bbee8`.
It produced no rows or resumable frontier and was not retried.

The separately audited 50-second wrapper
`erdos1052-smooth-mitm-adaptive-rank-count-extended-new.py` (SHA-256
`ca23de8e364c815ab5e1cb3d871411cbbf66312ff4844c7b2eb2e96c90414cb2`)
is differential-tested against the audited ten-second loop, including identical
partition chains, forced splits, empty boxes and transactional quota heads.  A
single 50-second whole-parent attempt is recorded in
`erdos1052-a55-whole-parent-extended-rank-count-new-artifact.json`, file
SHA-256 `d73c1007fc094148a2f6a76c71267b2ca235e3cfcd4e61d17033d883936808b9`
and internal digest
`12349c9b6ff45852dfd3044ea15827a045e22879e979eb3017f429e34b47c323`.

That attempt also stopped at the wall-clock quota.  The audited program reports
the following exact completed-disjoint-leaf lower bounds:

- 6,768,536,505 consumed smooth cursor vectors;
- 80,822,042 product-interval vectors;
- 153 partition events: 78 leaves, 71 splits and 4 empty boxes;
- maximum half size 49,639 and maximum completed depth 9.

The next head is `r015/0/1/0/0/0/1/1`; 42 frontier nodes remain.  The
partition-chain head is
`0c1780b7d88263b04caf4f9bba97faec15ddefdc5d599f2d7bc3f007f3af29c9`
and the undisclosed, non-resumable frontier digest is
`a89b8ca102a2c9899a73c7620075b14aa80042bc7f0ff0265f6f982e5f250690`.
The worker used 50.0004 seconds, parent wall time was 50.0595 seconds, and peak
sampled worker-plus-descendant RSS was 59,162,624 bytes.  It materialised zero
rows, started no streaming, and all pinned source, branch/cache and prior
artifact hashes were unchanged.

A bounded independent post-run audit reconstructed the 42-box frontier,
confirmed its next head and digest, checked pairwise disjointness and the
conservation identities `53 + 71 - 78 - 4 = 42` and
`71 + 78 + 4 = 153`, and independently recomputed completed roots r000..r004
as 8,362 consumed and 57 interval vectors.  Those checks found no overlap or
double counting.  However, the attempt emitted no 153-event ledger, so the
full 6,768,536,505 / 80,822,042 totals and partition-chain digest cannot be
independently replayed from the artifact without repeating the 50-second
calculation.  They must therefore be described as program-reported and
structurally sanity-checked, not fully independently verified.

The frontier record is evidence of progress but is deliberately marked
non-resumable because it discloses only its head and a digest of the remaining
ordered stack.  Another monolithic retry is not justified.  The next engineering
step is a durable count-only checkpoint that stores and validates the complete
frontier and committed partition ledger before any row streaming begins.
