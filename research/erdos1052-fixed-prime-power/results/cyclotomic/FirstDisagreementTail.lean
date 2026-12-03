import Mathlib

/-- The neutral path and fresh-leaf caps are strictly below the singleton target. -/
theorem singleton_exclusive_tail_cap (v : ℝ) (hv : 16 ≤ v) :
    3 / (4 * v + 1) + 8 / (3 * (16 * v - 2)) < 1 / (v + 1) := by
  have v0 : 0 < v := by linarith
  have h₁ : v * (3 / (4 * v + 1)) ≤ 3 / 4 := by
    rw [← mul_div_assoc]
    exact (div_le_iff₀ (by linarith : 0 < 4 * v + 1)).2 (by linarith)
  have h₂ : v * (8 / (3 * (16 * v - 2))) ≤ 17 / 100 := by
    rw [← mul_div_assoc]
    exact (div_le_iff₀ (by linarith : 0 < 3 * (16 * v - 2))).2 (by linarith)
  have h₃ : 16 / 17 ≤ v * (1 / (v + 1)) := by
    rw [← mul_div_assoc, mul_one]
    exact (le_div_iff₀ (by linarith : 0 < v + 1)).2 (by linarith)
  have hm : v * (3 / (4 * v + 1) + 8 / (3 * (16 * v - 2))) <
      v * (1 / (v + 1)) := by linarith
  exact lt_of_mul_lt_mul_left hm v0.le

/-- The two-label complement also cannot be completed by one all-root supplier. -/
theorem two_exclusive_tail_cap (v : ℝ) (hv : 256 ≤ v) :
    11 / (7 * (8 * ((v + 1) / 3) - 2)) + 11 / (7 * (4 * v - 2)) +
      8 / (3 * (256 * v - 2)) < 1 / (v + 1) := by
  have v0 : 0 < v := by linarith
  have h₁ : v * (11 / (7 * (8 * ((v + 1) / 3) - 2))) ≤ 59 / 100 := by
    rw [← mul_div_assoc]
    exact (div_le_iff₀ (by linarith : 0 < 7 * (8 * ((v + 1) / 3) - 2))).2 (by linarith)
  have h₂ : v * (11 / (7 * (4 * v - 2))) ≤ 197 / 500 := by
    rw [← mul_div_assoc]
    exact (div_le_iff₀ (by linarith : 0 < 7 * (4 * v - 2))).2 (by linarith)
  have h₃ : v * (8 / (3 * (256 * v - 2))) ≤ 21 / 2000 := by
    rw [← mul_div_assoc]
    exact (div_le_iff₀ (by linarith : 0 < 3 * (256 * v - 2))).2 (by linarith)
  have h₄ : 256 / 257 ≤ v * (1 / (v + 1)) := by
    rw [← mul_div_assoc, mul_one]
    exact (le_div_iff₀ (by linarith : 0 < v + 1)).2 (by linarith)
  have hm : v * (11 / (7 * (8 * ((v + 1) / 3) - 2)) + 11 / (7 * (4 * v - 2)) +
      8 / (3 * (256 * v - 2))) < v * (1 / (v + 1)) := by linarith
  exact lt_of_mul_lt_mul_left hm v0.le

#print axioms singleton_exclusive_tail_cap
#print axioms two_exclusive_tail_cap
