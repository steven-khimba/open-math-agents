# The closest saved `a=55` parent is not a compact linear scan

## Scope

This is a bounded, read-only feasibility audit of the saved
`candidate_continuation` whose parent state ID is

```text
b721430ba19a0990c80f2a4fa610047dea66254ea2b1df7327f02ac49a9aea53
```

It does **not** close that continuation, change the published branch, or prove
anything about odd perfect numbers.  The companion replay pins and reconstructs
the independently audited saved head, works with a local cursor value, and
checks that every pinned source and the full branch bundle are unchanged.

## Exact remaining-transition lower bound

The saved `smooth1` exponent vector is

```text
[44, 27, 1, 0, ..., 0]
```

in the cursor's increasing-prime, mixed-radix order.  The first four smooth
factors are `3, 11, 23, 29`; the smooth-product ceiling has 400 bits.  This
continuation has one cost transition per smooth vector.

Two explicitly counted families lie strictly after the saved vector:

1. **Family A.**  The exponent of 29 is positive, every index at least 4 is
   zero, and the exponents of 3, 11 and 23 are arbitrary within the ceiling.
   Its exact size is **782,167**.
2. **Family B.**  The exponent of 29 is zero, a nonempty subset of the twelve
   exponent-one factors at indices at least 4 is selected, all other high
   indices are zero, and the exponents of 3, 11 and 23 are arbitrary within
   the remaining ceiling.  Of the `2^12-1 = 4,095` nonempty subsets, exactly
   **3,750** fit.  Summing the admissible low-prefix counts over those subsets
   gives **32,559,849** transitions.

For a quotient ceiling `X`, the low-prefix count is

```text
C(X) = #{3^a 11^b 23^c <= X : a,b >= 0 and c in {0,1}}.
```

The replay evaluates `C` by finite integer loops.  Family A sums
`C(L/29^k)` for `k >= 1`; Family B sums `C(L/product(S))` over the 3,750 valid
subsets.  The families are disjoint because their 29-exponents are respectively
positive and zero.  They are after the checkpoint because A first differs at
index 3 and B at an index at least 4, which is exactly the cursor's colexicographic
carry order.

Therefore the saved cursor has at least

```text
782,167 + 32,559,849 = 33,342,016
```

remaining transitions.  This is deliberately only a lower bound: it omits
many valid smooth vectors and all later cursor phases.

## Bounded measured sample

Starting from a local copy of the saved cursor, exactly 100,000 calls to
`next_candidate`:

- produced 513 candidate rows;
- found all 513 in the pinned classification cache;
- read 507 `not_prime_power` labels and 6 `prime` labels, with no unknown;
- ended at vector `[97, 44, 0, 4, 0, ..., 0]`; and
- took 12.25 seconds in the recorded exploratory run, about 8,163 cursor
  transitions per second.

At that observed rate, merely traversing the exact 33,342,016-transition lower
bound would take about 4,084 seconds, or **68.1 minutes**.  That figure is an
extrapolation from one machine and one bounded sample.  It is **not** a proved
runtime lower bound: timing varies, later phases may have different costs, and
the true remaining transition count is larger.  The replay prints its own
local elapsed time but pins only the deterministic counts and ending cursor.

The cache labels are also not newly generated proof-grade classifications, and
the sample is not a statistical basis for extrapolating the number of eligible
prime or prime-power rows.  No claim is made that the cache covers the whole
continuation.  A separate exploratory exact-count dynamic programme was stopped
at its fixed two-million-state memoisation ceiling; this is evidence of the
naive state-space shape, not a mathematical lower bound and not part of the
certificate.

## Recommended next target: meet in the middle

Do not resume a blind cursor walk.  Build a bounded meet-in-the-middle (MITM)
certificate for the smooth products `P` in

```text
[ceil((minimum+1)/2), floor((maximum+1)/2)]
```

so that the relevant row is `2P-1`.  Split the 31 capped factors into two
balanced product lists, enumerate each list once, and use sorted interval joins
to recover every admissible product while retaining its exponent vector.  The
join must then retain only exponent vectors in the unconsumed colexicographic
suffix starting at the saved vector `[44, 27, 1, 0, ..., 0]`; enumerating the
numeric interval alone would incorrectly reprocess earlier cursor vectors.
Then reproduce the cursor and acceptance semantics exactly:

1. require the cursor filter `gcd(row, product(required_bases)) = 1`, followed
   by the acceptance filter `gcd(row+1, forbidden) = 1`;
2. batch-classify the survivors with proof-grade primality or prime-power
   certificates;
3. reject a classified base already used by the parent, enforce every required
   exponent and the remaining required-capacity check, then construct each
   eligible saturated child and exhaust its much smaller child cursor; and
4. precompute compatibility with every fixed used/support base.  Where the new
   base `q` is the only possible primitive recipient for a fixed source base
   `r` of exponent `e`, first sieve by the necessary conditions
   `q = 1 (mod 2e)` and `r^(2e) = 1 (mod q)`, then verify that the exact
   multiplicative order of `r` modulo recipient `q` is `2e`.

The MITM run should have explicit limits on products, memory, wall time and
certificate size, hash every input/output bundle, and operate only on temporary
copies until independently audited.

## Replay

```bash
python3 research/erdos1052/erdos1052-a55-parent-continuation-feasibility-replay.py
```

The replay refuses `python -O`, pins the hardened saved-head audit, checks the
two exact family counts and the 100,000-transition sample, and verifies strict
source nonmutation.
