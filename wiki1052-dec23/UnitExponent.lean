import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace UnitExponent1052

theorem upper (L D H T : ℝ) (hh : 4 ≤ H) (ht : 0 < T)
    (hl : 0 < L) (hd : 2*H-1 ≤ D) (he : 2*L*D = T*H-2) :
    7*L < 2*T := by
  have a := mul_le_mul_of_nonneg_left hd hl.le
  have b := mul_le_mul_of_nonneg_right hh ht.le
  by_contra! h
  have c := mul_le_mul_of_nonneg_left h (show 0 ≤ 2*H-1 by linarith)
  nlinarith

theorem loss (L x T : ℝ) (hl : 0 < L) (ht : 0 < T)
    (hu : 7*L < 2*T) (hx : x*T ≤ 3/2) : 1/2 < 1-L*x := by
  have a := mul_le_mul_of_nonneg_left hx hl.le
  apply lt_of_mul_lt_mul_right _ ht.le
  nlinarith

theorem small :
    (1:ℝ)-1/8-1/96-1/2048 > 6/7 ∧
    (6/7:ℝ)^5 > (7/8)/2 ∧
    (1:ℝ)-1/4-1/24-1/256 > 7/10 ∧
    (7/10:ℝ)^3 > 3/4*(7/8)/2 := by norm_num

theorem split (x r : ℤ) :
    (x^2-1)*(r-1)*(r+1) = (r^2-1)*(x-1)*(x+1) := by ring

#print axioms upper
#print axioms loss
#print axioms small
#print axioms split
end UnitExponent1052
