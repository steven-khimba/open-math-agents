import Mathlib

namespace UnitaryBalance

/-- A scaled reciprocal bound for the rest of a path can be propagated through
one vertex. Here a factor k is a lower bound for the growth of p - 1. -/
theorem reciprocalPathCap_step {p r c d k : ℝ} (hp : 1 < p) (hk : 0 < k)
    (hr : k * (p - 1) ≤ r - 1) (hc1 : 1 ≤ c) (hc2 : c ≤ 2)
    (hd : d ≤ k * (c - 1)) :
    (1 + 1 / p) * (1 + d / (r - 1)) ≤ 1 + c / (p - 1) := by
  have hp0 : 0 < p := by linarith
  have hp1 : 0 < p - 1 := by linarith
  have hr1 : 0 < r - 1 := (mul_pos hk hp1).trans_le hr
  have hcmp : d / (r - 1) ≤ (c - 1) / (p - 1) := by
    apply (div_le_div_iff₀ hr1 hp1).mpr
    calc
      d * (p - 1) ≤ (k * (c - 1)) * (p - 1) := by
        exact mul_le_mul_of_nonneg_right hd hp1.le
      _ = (c - 1) * (k * (p - 1)) := by ring
      _ ≤ (c - 1) * (r - 1) := by
        exact mul_le_mul_of_nonneg_left hr (by linarith)
  calc
    (1 + 1 / p) * (1 + d / (r - 1)) ≤
        (1 + 1 / p) * (1 + (c - 1) / (p - 1)) :=
      mul_le_mul_of_nonneg_left (by linarith only [hcmp]) (by positivity)
    _ ≤ 1 + c / (p - 1) := by
      have hden : 0 < p * (p - 1) := mul_pos hp0 hp1
      apply le_of_mul_le_mul_right ?_ hden
      have hleft :
          ((1 + 1 / p) * (1 + (c - 1) / (p - 1))) * (p * (p - 1)) =
            (p + 1) * (p + c - 2) := by
        field_simp [hp0.ne', hp1.ne']
        ring
      have hright : (1 + c / (p - 1)) * (p * (p - 1)) = p * (p - 1 + c) := by
        field_simp [hp1.ne']
      rw [hleft, hright]
      nlinarith only [hc2]

end UnitaryBalance

#print axioms UnitaryBalance.reciprocalPathCap_step
