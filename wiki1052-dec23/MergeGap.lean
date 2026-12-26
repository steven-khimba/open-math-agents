import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace MergeGap1052
theorem triple (A x y z g : ℝ)
    (h : 2*z ≤ A-x-y+g)
    (carry : z ≤ 2*(A-x-2*y+g)+(A-2*x+g)+g) :
    7*(x+y+z) ≤ 6*A+7*g := by
  linarith

theorem path (p b D E T R L M : ℝ)
    (hL : L = T*b+D) (hM : M = T*b*p+E)
    (step : M = L*(p-R)) :
    D*p-E = L*R := by
  rw [hL] at step ⊢
  linarith

theorem separation (x y g t a : ℝ)
    (ht : 0 < t) (ha : 4*t*g < a)
    (hb : 1 ≤ g*(x+y)) (hy : y*a ≤ 2*t) (hn : 0 ≤ y) :
    1 ≤ 2*g*x := by
  have hh : 2*g*y ≤ 1 := by
    apply le_of_mul_le_mul_left _ ht
    nlinarith [mul_le_mul_of_nonneg_right ha.le hn]
  linarith

#print axioms triple
#print axioms path
#print axioms separation
end MergeGap1052
