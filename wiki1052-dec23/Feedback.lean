import Mathlib

/- Algebra for the threshold-component argument in Feedback.md. -/
namespace Feedback1052

theorem peel {B x c : ℝ} (hx : x ≤ B) (hc : 0 ≤ c) :
    B + x - c ≤ 2 * B := by linarith

theorem segment (α B R : ℝ) (hα : 0 ≤ α) (hR : 0 ≤ R)
    (u : ℕ → ℝ) (h0 : u 0 ≤ B)
    (inc : ∀ i, u (i+1) ≤ (1+α) * u i + R) (n : ℕ) :
    u n ≤ (1+α)^n * (B+n*R) := by
  induction n with
  | zero => simpa using h0
  | succ n ih =>
    have h1 : 1 ≤ (1+α)^(n+1) := one_le_pow₀ (by linarith)
    have h2 := mul_le_mul_of_nonneg_left ih (show 0 ≤ 1+α by linarith)
    have h3 := mul_le_mul_of_nonneg_right h1 hR
    rw [pow_succ] at h3 ⊢
    rw [Nat.cast_succ]
    linarith [inc n]

theorem fresh {B R V : ℝ} (hR : 0 ≤ R) (hv : V ≤ 2*B) :
    B + (R+V) ≤ 3 * (B+R) := by linarith

#print axioms peel
#print axioms segment
#print axioms fresh
end Feedback1052
