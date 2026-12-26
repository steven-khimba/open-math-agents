import Mathlib.Tactic
namespace LateSupply1052

theorem transfer {M R z n π β : ℝ}
    (hm : M ≤ R) (hz : z ≤ n + (R - M)) (hb : 0 ≤ β) (hp : β ≤ π) :
    π*(M-R)+β*z ≤ β*n := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr hm),
    mul_le_mul_of_nonneg_left hz hb]

theorem fourth {H b k p : ℝ} (hb : 0 < b) (hh : H+2 ≤ b)
    (hk : H/4 ≤ k) (ht : b-p*b+k ≤ H+1) : 1/4 ≤ p := by
  apply le_of_mul_le_mul_right _ hb
  linarith

theorem fifth {H b k p : ℝ} (hb : 0 < b) (hh : H+2 ≤ b)
    (hk : H/5 ≤ k) (ht : b-p*b+k ≤ H+1) : 1/5 ≤ p := by
  apply le_of_mul_le_mul_right _ hb
  linarith

theorem constants :
    (0.139 : ℚ) < (10/11-0.895)/0.1-0.001 ∧
    (0.0509 : ℚ) < (10/11-0.904)/0.098-0.001 := by norm_num

#print axioms transfer
#print axioms fourth
#print axioms fifth
#print axioms constants
end LateSupply1052
