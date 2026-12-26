import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace LayerRadicals1052

theorem cancel_seed (d f e : ℝ) (he : e ≠ 0) :
    d*f - d*(f/e)*e = 0 := by
  field_simp
  simp

theorem radical_gap (eta H A b small : ℝ)
    (abc : (1-eta)*H ≤ small + H-b*A)
    (cost : eta*H+small < b*A) : False := by linarith

theorem geometric_step (w w' : ℝ) (h : 3*w' ≤ w) :
    2*w + 3*w' ≤ 3*w := by linarith

theorem retained (good missed mass tau m : ℝ)
    (hm : 0 < mass) (total : missed*mass ≤ 3*tau*m/2)
    (small : 3*tau*m ≤ good*mass) :
    good/2 ≤ good-missed := by
  apply le_of_mul_le_mul_right _ hm
  linarith

theorem stable_rank (n t r tr f : ℝ) (hn : 0 < n) (ht : 0 ≤ t)
    (hr : 0 ≤ r) (diag : n*t ≤ 2*tr) (hs : tr^2 ≤ r*f)
    (norm : f ≤ 9*n) : n*t^2 ≤ 36*r := by
  have hh : (n*t)^2 ≤ (2*tr)^2 := by
    exact pow_le_pow_left₀ (mul_nonneg hn.le ht) diag _
  apply le_of_mul_le_mul_left _ hn
  nlinarith [mul_le_mul_of_nonneg_left norm hr]

#print axioms cancel_seed
#print axioms radical_gap
#print axioms geometric_step
#print axioms retained
#print axioms stable_rank
end LayerRadicals1052
