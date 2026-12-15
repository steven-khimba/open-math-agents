# Whole-parent selective-MITM feasibility and bounded streaming design

## Reproducible dry-run result

The new read-only replay tests the full unconsumed `smooth1` colex suffix of the
saved a=55 parent, beginning at the saved next-unexamined vector and ending at
the exact terminal smooth vector.  It fails closed with:

```text
incomplete-quota: interval-result quota crossed
```

The limits are 10 seconds, 50,000 half states per side, 25,000 materialised
interval results, 256 boxes, 8,192-bit integers/counts and a 64 KiB decision
artifact.  The 10-second algorithm limit is stricter than the proposed 60-second
outer ceiling.  In the observed local run, the output quota was reached in
about 0.36 seconds; that timing is neither replayed nor a runtime guarantee.

This establishes only that the complete interval contains **at least 25,001**
vectors under the exact whole-suffix specification.  It does not compute the
full count, cover any tail candidate, or reveal a mathematical obstruction.
The 25,000 threshold is a conservative local materialisation cap.

## Exact suffix endpoint

The terminal exponent vector is

```text
[0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,0,1,1]
```

It is obtained by greedily maximising coordinates from most significant to
least significant in reversed-coordinate lexicographic order, which is the
cursor's colex order.  Its product is 399 bits and does not exceed the smooth
limit.  The replay additionally passes it through the hash-pinned
`SmoothSpace.validate` implementation and requires `advance(endpoint) is None`.
Thus the dry run uses the actual last cursor vector rather than an estimated
numeric endpoint.

The replay hash-pins the audited selective module, audited finite-prefix replay,
canonical selective artifact, saved-head replay and cursor.  It snapshots every
branch-bundle file and pinned dependency before and after the probe.  It refuses
optimised Python and performs no primality batch, candidate processing, cache
write, log append or branch mutation.

## Count-only feasibility

The complete interval cardinality can be computed without materialising its
vectors.  The current selective join already calculates, for each left
half-state `L`, the two ranks

```text
begin = bisect_left(right_products, ceil(product_lower / L))
end   = bisect_right(right_products, floor(product_upper / L)).
```

Adding `end - begin` over every left state and every disjoint colex box is the
exact interval count.  This is the same bijection used by the audited consumed
count: the two half-state coordinate sets are disjoint and exhaustive, boxes
are disjoint, and every exponent vector belongs to one pair in one box.

A future count-only operation should return only:

- exact consumed and interval counts;
- box and half-state counts;
- the root specification and source digests;
- resource use and a `complete` flag.

It must not claim cursor-gcd or acceptance-gcd counts, because those filters
depend on each actual row.  It must also retain the existing half-state,
integer, box, count-bit and time ceilings.  This mode is mathematically direct
but is not yet implemented or audited for the whole suffix.

## Bounded colex streaming design

Raising the 25,000-result cap would unnecessarily couple completeness to peak
memory.  Exact colex output can instead be streamed through recursively ordered
subboxes:

1. Begin with the existing disjoint boxes, already ordered by reversed-vector
   lexicographic order.
2. Obtain each box's exact interval count from rank differences only.
3. If the count is zero, emit a zero-count proof record and no rows.
4. If the count fits the per-chunk cap, materialise that box, sort its bounded
   output by colex key, apply both gcd filters, and emit one chunk.
5. Otherwise split the box at the first varying reversed coordinate and recurse
   on the lower child followed by the upper child.  Because every earlier
   reversed coordinate is fixed, all vectors in the lower child precede every
   vector in the upper child.

An exact-vector box has at most one exponent vector, so recursive splitting
must eventually reach a chunk-sized leaf unless another resource quota is hit.
The algorithm must nevertheless enforce limits on partition nodes, recursion
depth, half states per count/join, wall time per operation, total wall time,
chunk rows, cumulative rows, chunk bytes, cumulative bytes and checkpoint size.
Streaming bounds peak memory; it does not by itself bound total work or disk.

### Resumable proof records

Each versioned leaf record should bind:

- root specification, source/module hashes and theorem/algorithm version;
- subbox lower/upper vectors and its path in the ordered partition tree;
- exact rank-difference interval count;
- emitted row count, first and last colex vectors and output digest;
- cursor-gcd and acceptance-gcd subset counts/digests;
- previous record digest, sequence number and cumulative exact counts;
- resource limits and observed resource use.

The checkpoint should contain the remaining ordered subbox stack, next sequence,
cumulative counts, last vector and hash-chain head.  Resume must recompute the
last committed record and reject gaps, overlaps, reordering or a changed root
specification.  A final certificate is complete only when the ordered work
stack is empty and the sum of leaf counts equals the root count-only result.

This store must be separate from the production v3/v4 branch and use atomic
append/manifest replacement.  No whole-tail run should begin until the
count-only operation, ordered partition proof, crash recovery and adversarial
fixtures have passed independent audit.

## File

`erdos1052-a55-whole-parent-selective-feasibility-replay.py` reproduces the
bounded incomplete result.  It deliberately expects the quota exception; a
future implementation changing the result must use a new version and artifact
rather than reinterpreting this replay.
