import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.NormNum

/-!
# A kernel-checked abundance cap at the `641^2`, `(13,61)` leaf

The Python replay `erdos1052-residual-641-square-thirteen.py` reaches the
occupied rows `3^2`, `13`, and `61`.  Their successors require rows at
`641^2`, `31^2`, `7^2`, and `5^4`.  If the latter has exponent at least four,
the remaining twelve rows have the listed least admissible squares.  This file
checks the exact rational inequality used by that leaf.

It deliberately proves only the arithmetic cap.  The implication from an
arbitrary admissible forest to this list of sixteen lower bounds remains the
separate finite-state coverage argument in the Python replay.
-/

namespace OMA.Erdos1052Cap641_13_61

/-- The abundance contribution of one odd prime-power row. -/
def rowAbundance (q : ℕ) : ℚ := ((q : ℚ) + 1) / q

/-- Mandatory rows after the `(13,61)` leaf forces the exponent of `5` to be at least four. -/
def mandatoryCap : ℚ :=
  (rowAbundance (641 ^ 2)) * rowAbundance (31 ^ 2) *
    rowAbundance (5 ^ 4) * rowAbundance (7 ^ 2)

/-- The twelve smallest optional squared rows permitted by the replay's local constraints. -/
def optionalCap : ℚ :=
  rowAbundance (11 ^ 2) * rowAbundance (17 ^ 2) *
    rowAbundance (19 ^ 2) * rowAbundance (23 ^ 2) *
    rowAbundance (29 ^ 2) * rowAbundance (37 ^ 2) *
    rowAbundance (41 ^ 2) * rowAbundance (43 ^ 2) *
    rowAbundance (47 ^ 2) * rowAbundance (53 ^ 2) *
    rowAbundance (59 ^ 2) * rowAbundance (67 ^ 2)

/-- The exact remaining abundance cap for this finite branch. -/
def residualCap : ℚ := mandatoryCap * optionalCap

set_option maxRecDepth 65536 in
set_option maxHeartbeats 0 in
/-- The `(13,61)` occupied rows, together with the sixteen-row cap, cannot
reach the required abundance at binary input `641^2`. -/
theorem pair_13_61_five_ge_four_excluded :
    rowAbundance (3 ^ 2) * rowAbundance 13 * rowAbundance 61 * residualCap <
      (2 ^ 19 : ℚ) / 641 ^ 2 := by
  norm_num [rowAbundance, mandatoryCap, optionalCap, residualCap]

end OMA.Erdos1052Cap641_13_61

#print axioms OMA.Erdos1052Cap641_13_61.pair_13_61_five_ge_four_excluded
