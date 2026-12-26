import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AggregateSpacing1052

theorem errorBudget (a C J L S W : ℝ)
    (hL : 0 < L) (lo : C*a ≤ 2*L*S) (hi : L*J ≤ S)
    (hw : L*W ≤ C*a + L^2*J) : W ≤ 3*S := by
  apply le_of_mul_le_mul_left _ hL
  nlinarith [mul_le_mul_of_nonneg_left hi hL.le]

theorem obstruction (a S W B : ℝ)
    (hs : 16*S < a) (ha : 0 < S)
    (hw : W ≤ 3*S) (hb : 2*B ≤ a) :
    W+B < a ∧ B < a := by
  constructor <;> linarith

theorem sumBound (T a C J r : ℝ) (hr : 0 < r)
    (ht : T^2 ≤ 256*a*C*J) (hc : 0 ≤ C)
    (hj : 0 ≤ J) (hx : a ≤ r^2) :
    T ≤ 8*r*(C+J) := by
  have b := mul_le_mul_of_nonneg_right hx (mul_nonneg hc hj)
  have d := sq_nonneg (r*(C-J))
  by_contra! h
  have z : 0 ≤ 8*r*(C+J) := by positivity
  nlinarith [mul_pos (sub_pos.mpr h) (show 0 < T+8*r*(C+J) by linarith)]

#print axioms errorBudget
#print axioms obstruction
#print axioms sumBound
end AggregateSpacing1052
