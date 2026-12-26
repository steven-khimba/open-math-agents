import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

namespace WholeGap1052

theorem chain_step (x y : ℝ) (hx : 1 < x) (hy : 2*x-1 ≤ y) :
    1/x + 2/(y-1) ≤ 2/(x-1) := by
  have h : 0 < y-1 := by linarith
  have a : 2/(y-1) ≤ 1/(x-1) := by
    rw [div_le_div_iff₀ h (by linarith : 0 < x-1)]
    linarith
  have b : 1/x ≤ 1/(x-1) := by
    rw [div_le_div_iff₀ (by linarith : 0 < x) (by linarith : 0 < x-1)]
    linarith
  simpa only [← add_div, one_add_one_eq_two] using add_le_add b a

theorem marked (x : ℝ) (h : 5 ≤ x) : 2/(x-1) ≤ 3/(x+1) := by
  rw [div_le_div_iff₀ (by linarith : 0 < x-1) (by linarith : 0 < x+1)]
  linarith

theorem budget (S : ℝ) (h : S ≤ 3/10^12) :
    6*S/(1-S) < 2/10^11 := by
  rw [div_lt_iff₀ (by linarith : 0 < 1-S)]
  linarith

theorem gap : (2:ℝ)-2/(2^38+1) - (2-1/20000000000) > 4/10^11 := by norm_num

#print axioms chain_step
#print axioms marked
#print axioms budget
#print axioms gap
end WholeGap1052
