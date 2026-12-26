import Mathlib.Tactic
namespace FiveBranches1052

theorem curve (u a b c D : ℝ) (hu : 0 ≤ u) (hv : u ≤ 2/3)
    (lo : D ≤ a+c) (hi : D ≤ a/3+b/3+c) :
    D ≤ (1-u)*a + u/2*b+c := by
  nlinarith [mul_le_mul_of_nonneg_left lo (show 0 ≤ 1-3*u/2 by linarith),
    mul_le_mul_of_nonneg_left hi (show 0 ≤ 3*u/2 by linarith)]

theorem range (t x D : ℝ) (ht : 0 ≤ t) (hx : t/2 < x)
    (hd : t+x < D) : t/D < 2/3 := by
  have pos : 0 < D := by linarith
  apply (div_lt_iff₀ pos).mpr
  linarith

theorem residual (a z e : ℝ) (ha : 46/100 ≤ a) (he : e ≤ 1/10)
    (h : 3*z ≤ 1-a ∨ 2*a+z ≤ 1+e) : z ≤ 18/100 := by
  rcases h with h | h <;> linarith

theorem caps : (984/1000 : ℚ)^100 * 5 < 1 ∧ (986/1000 : ℚ)^100 * 4 < 1 := by
  norm_num

#print axioms curve
#print axioms range
#print axioms residual
#print axioms caps
end FiveBranches1052
