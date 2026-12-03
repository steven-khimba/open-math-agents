import Mathlib

namespace UnitaryBalance

/-- Each component contributes a leaf. Fork components contribute a second leaf,
and the remaining components require a leaf from the first class. -/
theorem root_count_two_class_budget {N H n₁ n₃ : ℝ}
    (hN : 0 ≤ N)
    (hTotal : N + H ≤ n₁ + n₃) (hFirst : N ≤ n₁ + H) :
    4 * N ^ 2 + (n₁ - 2 * n₃) ^ 2 ≤ 5 * (n₁ ^ 2 + n₃ ^ 2) := by
  have h : 2 * N ≤ 2 * n₁ + n₃ := by linarith
  have hsq : (2 * N) ^ 2 ≤ (2 * n₁ + n₃) ^ 2 :=
    pow_le_pow_left₀ (by linarith) h 2
  calc
    4 * N ^ 2 + (n₁ - 2 * n₃) ^ 2
        = (2 * N) ^ 2 + (n₁ - 2 * n₃) ^ 2 := by ring
    _ ≤ (2 * n₁ + n₃) ^ 2 + (n₁ - 2 * n₃) ^ 2 := by linarith
    _ = 5 * (n₁ ^ 2 + n₃ ^ 2) := by ring

end UnitaryBalance

#print axioms UnitaryBalance.root_count_two_class_budget
