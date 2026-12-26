import Mathlib

/-! Algebraic checks for the log-height argument in Height.md.
The sorted arithmetic cuts and abc input are separate paper steps. -/
namespace Height1052

theorem jump (u c s η : ℝ) (k : ℕ) (hu : 0 ≤ u) (he : 0 ≤ η)
    (hc : c ≤ u) (hs : s ≤ k * u) :
    u + η * c + s ≤ (1 + η) * 2^k * u := by
  have hk : (1:ℝ) + k ≤ 2^k := by
    clear hs
    induction k with
    | zero => simp
    | succ k ih =>
      rw [pow_succ, Nat.cast_succ]
      linarith [Nat.cast_nonneg (α := ℝ) k]
  have h : 1 + η + k ≤ (1+η)*2^k := by
    nlinarith [mul_nonneg he (Nat.cast_nonneg (α := ℝ) k)]
  nlinarith [mul_le_mul_of_nonneg_left hc he, mul_le_mul_of_nonneg_right h hu]

theorem overlap (m t T err L R : ℝ)
    (early : t ≤ L + err) (late : T ≤ t + R + err) :
    m - L - R ≤ m - T + 2 * err := by linarith

theorem area (m T err : ℝ) :
    T * (m - T + 2 * err) ≤ (m + 2 * err)^2 / 4 := by
  nlinarith [sq_nonneg (2*T - m - 2*err)]

#print axioms jump
#print axioms overlap
#print axioms area
end Height1052
