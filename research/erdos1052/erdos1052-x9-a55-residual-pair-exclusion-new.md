# Exact exclusion of the threshold-nine residual pair at exponent 55

At binary exponent `a=55`, no unitary perfect number can contain the exact
threshold-nine residual pair

\[
 R=\{3^2,5\}.                                        \tag{1}
\]

This excludes, in particular, both conditional high-core alternatives in
[`erdos1052-x9-a55-high-core-targets-new.md`](erdos1052-x9-a55-high-core-targets-new.md).
The exclusion does not assume that the physical block
`{11^2,61,31}` occurs.  It allows every number of other odd rows permitted
by the exact dyadic budget, with no additional row-count cap, as well as
arbitrarily large row values, arbitrary supplier overlap, and arbitrary
strongly connected components.

The result is computer-assisted.  It is an exact fixed-exponent abundance
search, not an enumeration of a guessed finite list of exponents at 683,
2971, 743, or `48,912,491`.

## The exact search call

The generic enumerator in
[`erdos1052-fixed-exponent-abundance.py`](erdos1052-fixed-exponent-abundance.py)
is called as

```python
enumerate_unitary_perfect_numbers(55, fixed=(9, 5))
```

and returns

```text
((), 353)
```

The first entry is the tuple of complete unitary perfect numbers found and
the second is the number of visited search states.  Thus the relaxation has
no solution.  Reversing the fixed rows to `(5,9)` again gives exactly 353
states and no solution.

The separate [`erdos1052-a55-search-shape-audit.py`](erdos1052-a55-search-shape-audit.py)
pins the inspected source hash and reproduces the audit observation that all
196 candidate-generation calls use contiguous odd-row scans, with maximum
ceiling 457, and the two-row shortcut is never called. It checks the search
shape; correctness still rests on the bounds described below.

For reproducibility, the current exact enumerator source has SHA-256
`c94138a1e66589a1702b4eba68a27902114d5a0cadbb7f2c830ca5c7c9b78bc3`.
This identifies the replayed source; the hash is not itself evidence of
mathematical correctness.

## Why this covers every completion

For `a=55`, the total abundance and odd-row dyadic cost are exactly

\[
 \prod_{x\text{ odd row}}\left(1+\frac1x\right)
   =\frac{2^{56}}{2^{55}+1},
 \qquad
 \sum_{x\text{ odd row}}v_2(x+1)=56.                \tag{2}
\]

Fixing the rows 9 and 5 divides their exact abundance factors from (2) and
charges their actual costs, one each.  The search then chooses every other
odd prime-power row in increasing order.  After a prefix, let `rho` be the
remaining rational abundance and `b` the remaining dyadic cost.  The
reduced denominator of `rho` must divide the product of the remaining row
values.  Hence every prime in that denominator forces a remaining row at
the same base and at least the displayed denominator exponent.

For a proposed lower endpoint, the enumerator gives every compulsory base
its largest possible abundance at each affordable cost.  It bounds optional
rows by the smallest still-available odd integers in the cost-one and
cost-at-least-two residue classes.  This deliberately permits composite
rows, repeated use of a base, and other configurations which are not
physical, so it is an upper bound for every genuine continuation.  The
bound decreases to one with the lower endpoint, giving a finite exact
ceiling for the next row.  Every eligible candidate under that ceiling is
then tested with exact rational arithmetic.  When at most two rows remain,
the enumerator instead solves the resulting one- or two-factor abundance
equation exactly; this is an exhaustive tail replacement, not a cutoff.

The full invariant and endpoint proof are recorded in
[`erdos1052-fixed-exponent-abundance.md`](erdos1052-fixed-exponent-abundance.md#search-invariant).
The fixed rows need not form an initial segment by size.  No row-count bound
beyond the exact dyadic budget, no largest-component bound, and no payment-
graph restriction is used.
Since the search is already a relaxation of the physical successor graph,
its empty output excludes every genuine completion containing (1).

All candidate factorizations are checked by recomposition and primality.
The run finishes without the enumerator's factor-certification exception.

## The conditional high-core branches

For comparison, the dedicated replay also makes the two stronger calls
suggested by the seed-funded terminal block.

If 2971 is repeated, the saturated 3- and 5-columns require

\[
 e_{683}\ge4,\qquad e_{2971}\ge2,\qquad
 e_{48{,}912{,}491}\ge2,
\]

and the call with fixed rows `{9,5,11^2,61,31}` visits eight states and
finds no solution.  If 2971 is simple, then `2971+1=4*743`, and

\[
 e_{683}\ge4,\qquad e_{743}\ge4,\qquad
 e_{48{,}912{,}491}\ge2.
\]

Fixing 2971 as well visits seven states and again finds no solution.  These
two calls are useful cross-checks, but they are logically unnecessary:
the 353-state search with only 9 and 5 fixed has already excluded both.

## Scope

This closes the conditional `a=55` branch, and in fact the entire
odd-simple-five residual-pair phase at that one binary exponent.  It does
not exclude exponents `55m` with `m>1`; both the abundance target and the
dyadic budget then move, and new cyclotomic seed layers occur.  No uniform
bound on the binary exponent is claimed.

[`erdos1052-x9-a55-residual-pair-exclusion-replay.py`](erdos1052-x9-a55-residual-pair-exclusion-replay.py)
runs the general exact enumerator on the pair, its reversed ordering, and
both conditional high-core branches.
