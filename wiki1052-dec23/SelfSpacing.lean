import Mathlib.Tactic
namespace SelfSpacing1052

theorem separation (x y d : ℕ) (hne : x ≠ y) (hd : x % d = y % d) :
    d ≤ max x y := by
  by_contra! h
  have hx : x < d := lt_of_le_of_lt (le_max_left _ _) h
  have hy : y < d := lt_of_le_of_lt (le_max_right _ _) h
  rw [Nat.mod_eq_of_lt hx, Nat.mod_eq_of_lt hy] at hd
  exact hne hd

theorem collision (H D U : ℝ) (hp : 0 < H) (hu : 0 ≤ U)
    (hd : H ≤ D) (hc : H ≤ H/2 + (D/H+1)*U) :
    H^2 ≤ 4*D*U := by
  have a := mul_le_mul_of_nonneg_left hc hp.le
  rw [mul_add H, ← mul_assoc H (D/H+1), mul_add H, mul_div_cancel₀ _ hp.ne'] at a
  nlinarith [mul_le_mul_of_nonneg_right hd hu]

theorem cost (H T D U : ℝ) (ht : 0 < T) (hh : T ≤ H)
    (hc : H^2 ≤ 4*D*U) : H ≤ 4*D*U/T := by
  apply (le_div_iff₀ ht).mpr
  nlinarith
#print axioms separation
#print axioms collision
#print axioms cost
end SelfSpacing1052
