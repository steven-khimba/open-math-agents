# Experiment 2: tangent-lattice block screen

## Result

The tangent-lattice idea is valid as an exact prefilter, but this Python
prototype does not yet outperform the existing GMP loop.  It therefore does
not extend the certified search range by itself.

For
\[
 f(b)=\sqrt{(R-1)/b^3},
\]
convexity puts `f` above its tangent at the left edge of a block and below the
secant joining the two block endpoints.  The width
\[
 \sqrt{(R-1)/b^3}-\sqrt{L/b^3}
 < {R-L\over(\sqrt{R-1}+\sqrt L)b^{3/2}}
\]
then expands the lower edge conservatively.  The program examines the integer
lattice points in this affine strip.  A column whose strip contains no integer
is skipped without an integer square root.  A surviving column is checked by
the original exact integer predicate.

The calculations use 100 decimal digits.  The explicit `1e-60` absolute
outward margin dominates initial square-root rounding and accumulated addition
rounding by more than ten decimal orders on the tested ranges.  The row 9 and
row 10 endpoints in the program are copied exactly from
`dec16-conic-convergents.log`.

## Observed checks

`dec19-geometry-screen.log` records these comparisons with exhaustive brute
force:

- The control interval on `b=4..10000` found the core-42 hit and its duplicate
  representation at `b=168`.  It matched brute force exactly.
- Row 9 on `b=200000000001..200000200000` had no hit.  The tangent-lattice
  enclosure used 68 blocks and sent 19,862 of 200,000 columns to the exact
  predicate.  It matched brute force.
- Row 10 on `b=100000000001..100000200000` had no hit.  It used 22,223 blocks
  and sent 15,833 columns to the exact predicate.  It matched brute force.
- The independent degree-seven envelope also matched brute force on both
  200,000-column target slices and sent zero columns to the exact predicate.
  Its forward-difference updates are in ascending order, so every update uses
  the old higher difference.  It uses 130 digits to cover the `H^7`
  amplification of initial rounding.

Row 10's much larger curve height forces very short affine blocks, making the
Python tangent implementation slow.  A useful next implementation would
enumerate the affine-strip lattice points by continued fractions rather than
visiting every vertical column.  This experiment establishes the safe
enclosure and exact fallback, and shows where that optimisation is needed.

## Reproduction

```bash
python3 erdos938/dec19-geometry-screen.py
```

This is a finite computational experiment.  It proves nothing about cube
factors outside the tested slices and does not resolve Erdős problem 938.
