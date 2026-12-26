import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace AdaptiveForest1052

theorem distribute (x a b : ℝ) (hx : 0 ≤ x) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    min x (a+b) ≤ min x a + min x b := by
  rcases le_total a x with h|h
  · rw [min_eq_right h]
    rcases le_total b x with k|k
    · rw [min_eq_right k]
      exact min_le_right _ _
    · rw [min_eq_left k]
      exact (min_le_left _ _).trans (by linarith)
  · rw [min_eq_left h]
    exact (min_le_left _ _).trans (le_add_of_nonneg_right (le_min hx hb))

theorem dyadic (j : ℕ) :
    ((j:ℝ)+5)/2^j =
      (2*(j:ℝ)+12)/2^j - (2*((j:ℝ)+1)+12)/2^(j+1) := by
  rw [pow_succ]
  field_simp
  ring

theorem cutoff (n c L u v : ℝ) (hL : 0 < L)
    (bound : c*n*L ≤ u+v) (small : 2*v ≤ c*n*L) :
    c*n/2 ≤ u/L := by
  apply (le_div_iff₀ hL).mpr
  linarith

#print axioms distribute
#print axioms dyadic
#print axioms cutoff
end AdaptiveForest1052
