import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SeedExpansion1052

theorem child_step (q : ℝ) (hq : 0 < q) :
    (1 / (q+1)) / (1 - 1 / (q+1)) = 1/q := by
  have hp : q+1 ≠ 0 := by linarith
  have h : 1 - 1/(q+1) = q/(q+1) := by field_simp; ring
  rw [h]
  field_simp

theorem loss (x y u v : ℝ) (hx1 : x ≤ 1) (hy : y ≤ 1)
    (hu : 1-x ≤ u) (hv : 1-y ≤ v) :
    1-x*y ≤ u+v := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hx1) (show 0 ≤ 1-y by
    by_contra! h
    linarith)]

theorem integer_gap (k n : ℤ) (f : ℝ) (hf : 0 ≤ f) (hu : f ≤ 1/4)
    (h : (k : ℝ) + f < n) :
    3/4 ≤ (n : ℝ) - (k+f) := by
  have lt : (k : ℝ) < n := by linarith
  have hi : k+1 ≤ n := by exact Int.add_one_le_of_lt (by exact_mod_cast lt)
  have hc : (k:ℝ)+1 ≤ n := by exact_mod_cast hi
  linarith

#print axioms child_step
#print axioms loss
#print axioms integer_gap
end SeedExpansion1052
