# Interval-selective MITM replay for the saved a=55 parent

## Outcome

The version-2 MITM implementation counts the complete audited cursor slice but
materialises only products in the exact row interval.  On the saved prefix from
the next unexamined cursor through the certified escape, it counts 18,956
consumed vectors and materialises 93 interval vectors.  Thus 18,863 vectors are
not retained; the materialised fraction is `93/18956`, approximately 0.49%.

All 93 interval vectors, all 87 cursor-emitted candidates and all 87 rows which
also pass the acceptance gcd agree in exact colex order with the pinned cursor.
The final row again reproduces the previously certified accepted child.  This
run does not inspect the remaining parent tail, mutate the branch, or extend
production coverage beyond the already audited finite prefix.

## Selective counting and enumeration

The inclusive colex range is decomposed into disjoint boxes after reversing the
coordinate order.  Each box is split into two disjoint coordinate sets.  The
bounded left and right half-state lists retain products and complete exponent
assignments; the right list is sorted by product.

For every left product `L`, three binary-search ranks are used:

1. `bisect_right(right_products, smooth_limit // L)` adds the exact number of
   consumed pairs for that left state;
2. `bisect_left(right_products, ceil(product_lower / L))` locates the first
   interval pair;
3. `bisect_right(right_products, floor(product_upper / L))` locates the end of
   the closed interval.

Only pairs between the latter two ranks become result vectors.  The aggregate
consumed count therefore covers every admissible exponent vector, while skipped
vectors are never placed in a result list.  The artifact deliberately records
`consumed_vectors_sha256: null`: an exact count is not misrepresented as a
digest of vectors the selective algorithm did not materialise.

The exact row/product conversion is

```text
row = 2P - 1
product_lower = ceil((minimum_row + 1) / 2)
product_upper = floor((maximum_row + 1) / 2).
```

Both endpoints are inclusive.  Results are sorted back into colex order after
the disjoint-box joins.  Duplicate exponent vectors fail closed.  For the real
a=55 replay, every one of the 31 coordinate bases is proof-certified prime by
PARI/GP, so unique prime factorisation makes the exponent-vector-to-product and
product-to-row maps injective.

The stages remain distinct:

- consumed count: all valid smooth vectors in the cursor slice;
- interval output: the 93 materialised products satisfying both row bounds;
- cursor output: the 87 rows also satisfying `gcd(row, compulsory)=1`;
- acceptance-gcd output: rows also satisfying
  `gcd(row+1, forbidden)=1`;
- full normal acceptance: claimed only for the certified escape.

## Completeness evidence and bounds

The generic self-test compares both the arithmetic consumed count and every
materialised stage against direct Cartesian enumeration in 253 complete small
cases: fixed whole-range, nonzero-cursor and strict-endpoint cases plus 250
deterministic random intervals.  The saved-head replay separately walks the
18,956-transition pinned cursor without retaining skipped vectors.  It compares
the count and the complete 93/87/87 output sequences to the selective result.

Hard ceilings cover factor count, per-factor exponent, integer size, aggregate
count size, disjoint boxes, half states, materialised interval results, wall
time and artifact size.  Prime powers and products are bounded before
construction or multiplication.  A crossed ceiling raises a quota error and
never returns a partial `complete` artifact.  Both programs refuse `python -O`.

The actual selective decision uses 10 disjoint boxes and at most 252 half
states on either side of a join.  The generic 253-case self-test completes in
about 0.08 seconds on the audit machine.  The full replay takes about 16 seconds,
dominated by the independently replayed branch and proof-grade GP checks; this
timing is a local observation, not a runtime guarantee.

## Versioned files

- `erdos1052-smooth-mitm-interval-selective.py`
- `erdos1052-a55-saved-head-smooth-mitm-selective-replay.py`
- `erdos1052-a55-saved-head-smooth-mitm-selective-artifact.json`

The canonical artifact binds the source hashes, saved state and cursor identity,
limits, exact count method, null skipped-vector digest, output digests,
selectivity and certified escape.  The replay reconstructs it byte for byte and
hashes the complete branch bundle and all pinned sources before and after the
read-only run.
